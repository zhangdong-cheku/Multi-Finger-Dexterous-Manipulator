// ============================================================================
// Multi-Finger-Dexterous-Manipulator — 10 舵机五指非阻塞优化固件 (v1.2.0)
// 硬件：ESP32-S3 + PCA9685 (I2C 0x40, SDA=GPIO14, SCL=GPIO15, 50Hz) + 10× MG90S
// 通道映射（每指 2 路舵机）：
//   指0 拇指: CH0, CH1 | 指1 食指: CH2, CH3 | 指2 中指: CH4, CH5
//   指3 无名指: CH6, CH7 | 指4 小指: CH8, CH9
// 串口协议（115200 bps，换行符结尾）：
//   OPEN / FIST / PINCH / POINT / OK / HOME   预设五指手势
//   F<0~4>:<0~180>                            单指双舵机联动（反向差动）
//   S<0~9>:<0~180>                            单通道舵机独立控制
//   ALL:<a0>,<a1>,...,<a9>                    10 通道同步批量帧
//   STATUS                                    回传全部 10 路当前目标角
//   兼容旧指令：MODE1 / MODE2 / THUMB:<90~180> / LR:<0~180>
// ============================================================================

#include <Wire.h>
#include <Adafruit_PWMServoDriver.h>

#define I2C_SDA_PIN     14
#define I2C_SCL_PIN     15
#define PCA9685_ADDR    0x40
#define PWM_FREQ        50
#define SERVO_MIN_PULSE 150
#define SERVO_MAX_PULSE 600
#define NUM_SERVOS      10

Adafruit_PWMServoDriver pwm = Adafruit_PWMServoDriver(PCA9685_ADDR);

const uint8_t SERVO_MIN_DEG[NUM_SERVOS] = {10, 10, 10, 10, 10, 10, 10, 10, 10, 10};
const uint8_t SERVO_MAX_DEG[NUM_SERVOS] = {170, 170, 170, 170, 170, 170, 170, 170, 170, 170};

float currentDeg[NUM_SERVOS];
float targetDeg[NUM_SERVOS];
unsigned long lastStepMs = 0;
const unsigned long STEP_INTERVAL_MS = 10;   // 100 Hz 非阻塞平滑插补
const float MAX_STEP_PER_TICK = 2.0f;        // 每次插补最大 2°（降低电流峰值）
uint8_t legacyMode = 1;

static uint16_t degToPulse(float deg) {
  deg = constrain(deg, 0.0f, 180.0f);
  return (uint16_t)(SERVO_MIN_PULSE + (deg / 180.0f) * (SERVO_MAX_PULSE - SERVO_MIN_PULSE));
}

static void writeChannel(uint8_t ch, float deg) {
  if (ch >= NUM_SERVOS) return;
  float clamped = constrain(deg, (float)SERVO_MIN_DEG[ch], (float)SERVO_MAX_DEG[ch]);
  pwm.setPWM(ch, 0, degToPulse(clamped));
}

static void setTarget(uint8_t ch, float deg) {
  if (ch >= NUM_SERVOS) return;
  targetDeg[ch] = constrain(deg, (float)SERVO_MIN_DEG[ch], (float)SERVO_MAX_DEG[ch]);
}

// 单指双舵机差动控制：flexDeg=0 完全伸展，flexDeg=180 完全弯曲
static void setFingerFlex(uint8_t fingerIdx, float flexDeg) {
  if (fingerIdx >= 5) return;
  float clamped = constrain(flexDeg, 0.0f, 180.0f);
  uint8_t chA = fingerIdx * 2;
  uint8_t chB = fingerIdx * 2 + 1;
  setTarget(chA, clamped);
  setTarget(chB, 180.0f - clamped);
}

static void applyGesture(const String& name) {
  if (name == "OPEN" || name == "HOME") {
    for (uint8_t f = 0; f < 5; ++f) setFingerFlex(f, 90.0f);
  } else if (name == "FIST") {
    for (uint8_t f = 0; f < 5; ++f) setFingerFlex(f, 165.0f);
  } else if (name == "PINCH") {
    setFingerFlex(0, 145.0f);
    setFingerFlex(1, 145.0f);
    for (uint8_t f = 2; f < 5; ++f) setFingerFlex(f, 80.0f);
  } else if (name == "POINT") {
    setFingerFlex(0, 150.0f);
    setFingerFlex(1, 75.0f);
    for (uint8_t f = 2; f < 5; ++f) setFingerFlex(f, 165.0f);
  } else if (name == "OK") {
    setFingerFlex(0, 140.0f);
    setFingerFlex(1, 140.0f);
    for (uint8_t f = 2; f < 5; ++f) setFingerFlex(f, 75.0f);
  }
}

static void printStatus() {
  Serial.print("STATUS:");
  for (uint8_t i = 0; i < NUM_SERVOS; ++i) {
    Serial.print((int)roundf(currentDeg[i]));
    if (i + 1 < NUM_SERVOS) Serial.print(",");
  }
  Serial.println();
}

static void handleLine(String line) {
  line.trim();
  if (line.length() == 0) return;

  if (line == "OPEN" || line == "FIST" || line == "PINCH" || line == "POINT" || line == "OK" || line == "HOME") {
    applyGesture(line);
    Serial.println("OK:" + line);
    return;
  }
  if (line == "STATUS") {
    printStatus();
    return;
  }
  if (line == "MODE1") {
    legacyMode = 1;
    Serial.println("OK:MODE1");
    return;
  }
  if (line == "MODE2") {
    legacyMode = 2;
    setTarget(0, 90.0f);
    setTarget(1, 90.0f);
    Serial.println("OK:MODE2");
    return;
  }
  if (line.startsWith("THUMB:") && legacyMode == 1) {
    float a = constrain(line.substring(6).toFloat(), 90.0f, 180.0f);
    setFingerFlex(0, a);
    Serial.println("OK:THUMB");
    return;
  }
  if (line.startsWith("LR:") && legacyMode == 2) {
    float a = constrain(line.substring(3).toFloat(), 0.0f, 180.0f);
    setTarget(0, a);
    setTarget(1, a);
    Serial.println("OK:LR");
    return;
  }
  if (line.startsWith("F")) {
    int sep = line.indexOf(':');
    if (sep > 1) {
      int f = line.substring(1, sep).toInt();
      float deg = line.substring(sep + 1).toFloat();
      setFingerFlex((uint8_t)f, deg);
      Serial.println("OK:F" + String(f));
      return;
    }
  }
  if (line.startsWith("S")) {
    int sep = line.indexOf(':');
    if (sep > 1) {
      int ch = line.substring(1, sep).toInt();
      float deg = line.substring(sep + 1).toFloat();
      setTarget((uint8_t)ch, deg);
      Serial.println("OK:S" + String(ch));
      return;
    }
  }
  if (line.startsWith("ALL:")) {
    String rest = line.substring(4);
    int ch = 0;
    while (rest.length() > 0 && ch < NUM_SERVOS) {
      int comma = rest.indexOf(',');
      String tok = (comma >= 0) ? rest.substring(0, comma) : rest;
      setTarget((uint8_t)ch, tok.toFloat());
      ch++;
      if (comma < 0) break;
      rest = rest.substring(comma + 1);
    }
    Serial.println("OK:ALL");
    return;
  }
  Serial.println("ERR:UNKNOWN_CMD");
}

void setup() {
  Serial.begin(115200);
  Wire.begin(I2C_SDA_PIN, I2C_SCL_PIN);
  pwm.begin();
  pwm.setPWMFreq(PWM_FREQ);
  delay(20);

  for (uint8_t i = 0; i < NUM_SERVOS; ++i) {
    currentDeg[i] = 90.0f;
    targetDeg[i] = 90.0f;
    writeChannel(i, 90.0f);
    delay(25);  // 错峰上电归中，降低 10 路舵机启动浪涌电流
  }
  Serial.println("READY:DEXTEROUS_HAND_10CH_V2");
}

void loop() {
  static String rxBuf = "";
  while (Serial.available() > 0) {
    char c = (char)Serial.read();
    if (c == '\n' || c == '\r') {
      if (rxBuf.length() > 0) {
        handleLine(rxBuf);
        rxBuf = "";
      }
    } else if (rxBuf.length() < 128) {
      rxBuf += c;
    }
  }

  unsigned long now = millis();
  if (now - lastStepMs >= STEP_INTERVAL_MS) {
    lastStepMs = now;
    for (uint8_t i = 0; i < NUM_SERVOS; ++i) {
      float diff = targetDeg[i] - currentDeg[i];
      if (fabsf(diff) > 0.25f) {
        float step = constrain(diff, -MAX_STEP_PER_TICK, MAX_STEP_PER_TICK);
        currentDeg[i] += step;
        writeChannel(i, currentDeg[i]);
      }
    }
  }
}
