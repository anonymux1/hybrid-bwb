def scale_geometry():
    # Full scale planform parameters
    b_total_full = 16.2 # m (16200 mm)
    c_root_full = 4.2 # m (4200 mm)
    c_kink_full = 2.2 # m (2200 mm)
    c_tip_full = 0.8 # m (800 mm)
    y_kink_full = 2.3 # m (2300 mm)
    b_winglet_full = 1.0 # m (1000 mm) along canted surface
    cant_angle_deg = 30.0
    cant_angle_rad = math.radians(cant_angle_deg)
    
    # Milestone A target fuselage length: 230 mm
    c_root_A = 230.0 # mm
    
    # Scaling Factor
    SF = c_root_A / (c_root_full * 1000.0) # 230.0 / 4200.0 = 0.0547619
    
    # Scaled main wing tip position (excluding winglet)
    # Full scale main wing tip Y position:
    # y_main_tip_full = b_total_full/2 - b_winglet_full * cos(cant_angle)
    # y_main_tip_full = 8.1 - 1.0 * cos(30) = 8.1 - 0.866 = 7.234 m
    y_main_tip_full = (b_total_full / 2.0) - b_winglet_full * math.cos(cant_angle_rad)
    b_main_full = 2.0 * y_main_tip_full
    
    # Scaled dimensions for Milestone A (in mm)
    b_total_A = b_total_full * 1000.0 * SF
    b_main_A = b_main_full * 1000.0 * SF
    b_winglet_A = b_winglet_full * 1000.0 * SF
    
    y_kink_A = y_kink_full * 1000.0 * SF
    c_kink_A = c_kink_full * 1000.0 * SF
    c_tip_A = c_tip_full * 1000.0 * SF
    
    # Sweep and Dihedral
    # Inboard LE sweep: 45 deg
    # Outboard LE sweep: 28 deg
    # Inboard dihedral: 0 deg
    # Outboard dihedral: 2.0 deg
    # Winglet cant: 30 deg from horizontal
    
    # Print results
    print("=== Milestone A Scaled Geometry (Ender 3 Target) ===")
    print(f"  Scaling Factor: {SF:.6f} ({SF*100:.3f}% scale)")
    print(f"  Fuselage Length (Root Chord): {c_root_A:.1f} mm")
    print(f"  Main Wing Span (excluding winglets): {b_main_A:.1f} mm")
    print(f"  Winglet Span (along canted surface): {b_winglet_A:.1f} mm")
    print(f"  Total Projected Wingspan (outer tip to tip): {b_total_A:.1f} mm")
    print(f"  Kink Spanwise Station (from centerline): {y_kink_A:.1f} mm")
    print(f"  Chords:")
    print(f"    Root Chord: {c_root_A:.1f} mm")
    print(f"    Kink Chord: {c_kink_A:.1f} mm")
    print(f"    Tip Chord (winglet root): {c_tip_A:.1f} mm")
    print(f"    Winglet Tip Chord: {c_tip_A * 0.5:.1f} mm (assuming 0.5 taper ratio for winglet)")
    print(f"  Sweep Angles:")
    print(f"    Inboard LE Sweep: 45.0°")
    print(f"    Outboard LE Sweep: 28.0°")
    print(f"  Dihedral & Cant:")
    print(f"    Inboard Wing Dihedral: 0.0°")
    print(f"    Outboard Wing Dihedral: 2.0°")
    print(f"    Winglet Cant Angle: 30.0° from horizontal (60.0° from vertical)")

if __name__ == "__main__":
    import math
    scale_geometry()
