// ============================================================================
// Multi-Finger-Dexterous-Manipulator — MG90S 90-Degree Centering & Wrist Adapter
// Holds 5x MG90S servos cleanly during zero-calibration before horn installation
// ============================================================================

$fn = 48;

servo_w = 12.6;     // MG90S width + 0.4 mm FDM clearance
servo_l = 23.2;     // MG90S body length + 0.4 mm clearance
wall    = 3.0;
slot_h  = 14.0;
slots   = 5;
pitch   = servo_w + wall;

module calibration_rack() {
    total_w = slots * pitch + wall;
    total_l = servo_l + 2 * wall;
    difference() {
        cube([total_w, total_l, slot_h]);
        for (i = [0 : slots - 1]) {
            translate([wall + i * pitch, wall, 2.5])
                cube([servo_w, servo_l, slot_h]);
            // Bottom wire exit slot
            translate([wall + i * pitch + 2.5, -1, 2.5])
                cube([servo_w - 5.0, wall + 3, 5.0]);
        }
    }
}

calibration_rack();
