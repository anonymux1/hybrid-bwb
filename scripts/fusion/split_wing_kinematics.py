import adsk.core
import adsk.fusion
import traceback
import math

def get_target_document(prefix="BWB-C"):
    """
    Locates and activates the open document matching the prefix.
    """
    app = adsk.core.Application.get()
    target_doc = None
    for doc in app.documents:
        if doc.name.startswith(prefix) or prefix in doc.name:
            target_doc = doc
            break
            
    if target_doc:
        if app.activeDocument != target_doc:
            print(f"Activating document tab: {target_doc.name}")
            target_doc.activate()
            adsk.doEvents()
        return target_doc
    return None

def clean_component(comp):
    """
    Deletes all features, sketches, bodies and planes in the component to allow clean re-runs.
    """
    print(f"Cleaning component: {comp.name}...")
    mirrors = comp.features.mirrorFeatures
    for i in range(mirrors.count - 1, -1, -1):
        try: mirrors.item(i).deleteMe()
        except: pass

    lofts = comp.features.loftFeatures
    for i in range(lofts.count - 1, -1, -1):
        try: lofts.item(i).deleteMe()
        except: pass
            
    extrudes = comp.features.extrudeFeatures
    for i in range(extrudes.count - 1, -1, -1):
        try: extrudes.item(i).deleteMe()
        except: pass
            
    for i in range(comp.bRepBodies.count - 1, -1, -1):
        try: comp.bRepBodies.item(i).deleteMe()
        except: pass
            
    for i in range(comp.sketches.count - 1, -1, -1):
        try: comp.sketches.item(i).deleteMe()
        except: pass
            
    for i in range(comp.constructionPlanes.count - 1, -1, -1):
        try: comp.constructionPlanes.item(i).deleteMe()
        except: pass

def generate_naca_points(m, p, t, chord, y_le, z_le, twist_deg=0.0, f_blend=0.0, reflex=False):
    num_points = 20
    pts_upper = []
    pts_lower = []
    alpha = math.radians(twist_deg)
    y_ac = y_le + 0.25 * chord
    z_ac = z_le
    x_vals = [0.5 * (1.0 - math.cos(i * math.pi / num_points)) for i in range(num_points + 1)]
    
    x_ref = 0.75
    yt_ref = 5.0 * t * (0.2969 * math.sqrt(x_ref) - 0.1260 * x_ref - 0.3516 * x_ref**2 + 0.2843 * x_ref**3 - 0.1036 * x_ref**4)
    if reflex:
        r, k1, k2_k1 = 0.2170, 15.793, 0.00677
        factor_ref = 1.0 if x_ref <= r else k2_k1
        yc_ref = (k1 / 6.0) * (factor_ref * (x_ref - r)**3 - k2_k1 * (1.0 - r)**3 * x_ref - r**3 * x_ref + r**3) * (m / 0.02 if m > 0.0 else 0.0)
    elif p == 0.0 or m == 0.0:
        yc_ref = 0.0
    else:
        yc_ref = (m / p**2) * (2.0 * p * x_ref - x_ref**2) if x_ref <= p else (m / (1.0 - p)**2) * ((1.0 - 2.0 * p) + 2.0 * p * x_ref - x_ref**2)
    y_u_ref = yc_ref + yt_ref
    y_l_ref = yc_ref - yt_ref
        
    for x in x_vals:
        yt = 5.0 * t * (0.2969 * math.sqrt(x) - 0.1260 * x - 0.3516 * x**2 + 0.2843 * x**3 - 0.1036 * x**4)
        if reflex:
            r, k1, k2_k1 = 0.2170, 15.793, 0.00677
            factor = 1.0 if x <= r else k2_k1
            yc = (k1 / 6.0) * (factor * (x - r)**3 - k2_k1 * (1.0 - r)**3 * x - r**3 * x + r**3) * (m / 0.02 if m > 0.0 else 0.0)
            dyc_dx = (k1 / 6.0) * ((3.0 if x <= r else 3.0 * k2_k1) * (x - r)**2 - k2_k1 * (1.0 - r)**3 - r**3) * (m / 0.02 if m > 0.0 else 0.0)
        elif p == 0.0 or m == 0.0:
            yc, dyc_dx = 0.0, 0.0
        else:
            if x <= p:
                yc = (m / p**2) * (2.0 * p * x - x**2)
                dyc_dx = (2.0 * m / p**2) * (p - x)
            else:
                yc = (m / (1.0 - p)**2) * ((1.0 - 2.0 * p) + 2.0 * p * x - x**2)
                dyc_dx = (2.0 * m / (1.0 - p)**2) * (p - x)
        theta_c = math.atan(dyc_dx)
        x_u, y_u = x - yt * math.sin(theta_c), yc + yt * math.cos(theta_c)
        x_l, y_l = x + yt * math.sin(theta_c), yc - yt * math.cos(theta_c)
        if x >= 0.75 and f_blend > 0.0:
            factor_blend = (1.0 - x) / 0.25
            y_u = (1.0 - f_blend) * y_u + f_blend * (y_u_ref * factor_blend)
            y_l = (1.0 - f_blend) * y_l + f_blend * (y_l_ref * factor_blend)
        Y_u_raw, Z_u_raw = y_le + x_u * chord, z_le + y_u * chord
        Y_l_raw, Z_l_raw = y_le + x_l * chord, z_le + y_l * chord
        Y_u = y_ac + (Y_u_raw - y_ac) * math.cos(alpha) - (Z_u_raw - z_ac) * math.sin(alpha)
        Z_u = z_ac + (Y_u_raw - y_ac) * math.sin(alpha) + (Z_u_raw - z_ac) * math.cos(alpha)
        Y_l = y_ac + (Y_l_raw - y_ac) * math.cos(alpha) - (Z_l_raw - z_ac) * math.sin(alpha)
        Z_l = z_ac + (Y_l_raw - y_ac) * math.sin(alpha) + (Z_l_raw - z_ac) * math.cos(alpha)
        pts_upper.append((Y_u, Z_u))
        pts_lower.append((Y_l, Z_l))
    return pts_upper, pts_lower

def draw_airfoil_profile(sketch, m, p, t, chord, y_le, z_le, twist_deg=0.0, f_blend=0.0, reflex=False):
    pts_upper, pts_lower = generate_naca_points(m, p, t, chord, y_le, z_le, twist_deg, f_blend, reflex)
    combined_pts = pts_lower[::-1] + pts_upper[1:]
    points_coll = adsk.core.ObjectCollection.create()
    for pt in combined_pts:
        points_coll.add(adsk.core.Point3D.create(-pt[1], pt[0], 0.0))
    sketch.sketchCurves.sketchFittedSplines.add(points_coll)

def rebuild_wing(l_wing_comp):
    """
    Rebuilds the Unified_Wing_Half OML body inside the Left Wing component from scratch.
    """
    print("Rebuilding Unified Wing OML body...")
    clean_component(l_wing_comp)
    adsk.doEvents()
    
    # Define Gull-Wing height schedule function
    def get_gull_wing_z(x_cm):
        s = abs(x_cm)
        if s <= 160.0:
            return -26.0 + 0.08749 * s - 6.34e-5 * s**2
        else:
            u = s - 160.0
            A = 9.78029e-8
            B = -1.65848e-4
            C = 0.06720
            D = -13.62
            return A * u**3 + B * u**2 + C * u + D

    # Unified Wing Stations (incorporating Gull-Wing schedule & 45 deg canted winglet):
    # 1. Centerline: s=0.0 -> Z = -26.00
    # 2. Int_A: s=50.0 -> Z = -21.78
    # 3. Int_B: s=100.0 -> Z = -17.89
    # 4. Kink: s=160.0 -> Z = -13.62
    # 5. Wing Tip: s=690.0 -> Z = -10.03
    # 6. Winglet Blend End: X = -696.0 -> Z = -4.03
    # 7. Winglet Tip: X = -746.57 -> Z = 46.54
    l_wing_stations = [
        {"X": 0.0,     "m": 0.06, "p": 0.4, "t": 0.12, "chord": 410.0, "y_le": 130.0, "z_le": get_gull_wing_z(0.0),     "twist": 0.0,  "f_blend": 1.0,    "name": "Centerline", "reflex": True},
        {"X": -50.0,   "m": 0.05, "p": 0.4, "t": 0.14, "chord": 297.0, "y_le": 214.56, "z_le": get_gull_wing_z(-50.0),   "twist": 0.0,  "f_blend": 0.6875, "name": "Int_A", "reflex": True},
        {"X": -100.0,  "m": 0.04, "p": 0.4, "t": 0.16, "chord": 180.0, "y_le": 290.0, "z_le": get_gull_wing_z(-100.0),  "twist": 0.0,  "f_blend": 0.375,  "name": "Int_B", "reflex": True},
        {"X": -160.0,  "m": 0.00, "p": 0.0, "t": 0.12, "chord": 134.5, "y_le": 314.5, "z_le": get_gull_wing_z(-160.0),  "twist": 0.0,  "f_blend": 0.0,    "name": "Kink", "reflex": False},
        {"X": -690.0,  "m": 0.00, "p": 0.0, "t": 0.10, "chord": 60.0,  "y_le": 470.0, "z_le": get_gull_wing_z(-690.0),  "twist": -3.0, "f_blend": 0.0,    "name": "Tip", "reflex": False},
        {"X": -696.0,  "m": 0.00, "p": 0.0, "t": 0.10, "chord": 57.52, "y_le": 470.83, "z_le": -4.03,                   "twist": -3.0, "f_blend": 0.0,    "name": "WingletBlend", "reflex": False},
        {"X": -746.57, "m": 0.00, "p": 0.0, "t": 0.10, "chord": 30.0,  "y_le": 480.0,  "z_le": 46.54,                   "twist": -3.0, "f_blend": 0.0,    "name": "WingletTip", "reflex": False}
    ]
    
    l_wing_profiles = []
    planes_lw = l_wing_comp.constructionPlanes
    le_world_pts = []
    te_world_pts = []
    
    for st in l_wing_stations:
        sketch = None
        if st["X"] == 0.0:
            sketch = l_wing_comp.sketches.add(l_wing_comp.yZConstructionPlane)
        else:
            # Create offset plane
            plane_input = planes_lw.createInput()
            offset = adsk.core.ValueInput.createByReal(st["X"])
            plane_input.setByOffset(l_wing_comp.yZConstructionPlane, offset)
            offset_plane = planes_lw.add(plane_input)
            
            # For winglet stations, apply a 2.0 degree toe-out angle (rotation about vertical Z-axis)
            # For winglet stations, apply a 2.0 degree toe-out angle (rotation about vertical Z-axis) using local construction axis
            if "winglet" in st["name"].lower():
                temp_sketch = l_wing_comp.sketches.add(offset_plane)
                temp_sketch.name = f"Sketch_Temp_Axis_{st['name']}"
                p_local1 = adsk.core.Point3D.create(-st["z_le"], st["y_le"], 0.0)
                p_local2 = adsk.core.Point3D.create(-st["z_le"] + 10.0, st["y_le"], 0.0)
                axis_line = temp_sketch.sketchCurves.sketchLines.addByTwoPoints(p_local1, p_local2)
                
                axes = l_wing_comp.constructionAxes
                axis_input = axes.createInput()
                axis_input.setByEdge(axis_line)
                const_axis = axes.add(axis_input)
                const_axis.name = f"Axis_{st['name']}"
                
                angled_input = planes_lw.createInput()
                angled_input.setByAngle(const_axis, adsk.core.ValueInput.createByReal(math.radians(2.0)), offset_plane)
                sketch_plane = planes_lw.add(angled_input)
                sketch_plane.name = f"Plane_{st['name']}"
            else:
                sketch_plane = offset_plane
                sketch_plane.name = f"Plane_{st['name']}"
                
            sketch = l_wing_comp.sketches.add(sketch_plane)
            
        sketch.name = f"Sketch_{st['name']}"
        draw_airfoil_profile(sketch, st["m"], st["p"], st["t"], st["chord"], st["y_le"], st["z_le"], st["twist"], st["f_blend"], st.get("reflex", False))
        l_wing_profiles.append(sketch.profiles.item(0))
        spline = sketch.sketchCurves.sketchFittedSplines.item(0)
        te_point = spline.fitPoints.item(0)
        le_point = spline.fitPoints.item(20)
        le_world_pts.append(le_point.worldGeometry)
        te_world_pts.append(te_point.worldGeometry)
        adsk.doEvents()
        
    rail_sketch_lw = l_wing_comp.sketches.add(l_wing_comp.xYConstructionPlane)
    rail_sketch_lw.name = "Sketch_Left_Wing_Rails"
    rail_sketch_lw.is3DEnabled = True
    le_pts, te_pts = adsk.core.ObjectCollection.create(), adsk.core.ObjectCollection.create()
    for pt in le_world_pts: le_pts.add(rail_sketch_lw.modelToSketchSpace(pt))
    for pt in te_world_pts: te_pts.add(rail_sketch_lw.modelToSketchSpace(pt))
    le_rail = rail_sketch_lw.sketchCurves.sketchFittedSplines.add(le_pts)
    le_path = l_wing_comp.features.createPath(le_rail)
    te_rail = rail_sketch_lw.sketchCurves.sketchFittedSplines.add(te_pts)
    te_path = l_wing_comp.features.createPath(te_rail)
    
    lofts_lw = l_wing_comp.features.loftFeatures
    
    # Loft in sequential pairs to avoid self-intersection near winglet transition
    print("Lofting Wing in sequential pairs...")
    wing_body = None
    for i in range(6):
        op = adsk.fusion.FeatureOperations.NewBodyFeatureOperation if i == 0 else adsk.fusion.FeatureOperations.JoinFeatureOperation
        lw_input = lofts_lw.createInput(op)
        lw_input.loftSections.add(l_wing_profiles[i])
        lw_input.loftSections.add(l_wing_profiles[i+1])
        
        # Apply rails to main wing segments (0 to 4) to ensure OML shape, but NOT to winglets (4 to 6)
        if i < 4:
            lw_input.centerLineOrRails.addRail(le_path)
            lw_input.centerLineOrRails.addRail(te_path)
            
        lw_loft = lofts_lw.add(lw_input)
        if i == 0:
            wing_body = lw_loft.bodies.item(0)
            wing_body.name = "Unified_Wing_Half"
    adsk.doEvents()
    return wing_body

def run(context=None):
    try:
        app = adsk.core.Application.get()
        doc = get_target_document("BWB-C")
        if not doc:
            print("Error: Target document BWB-C not open.")
            return False
            
        design = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if not design:
            print("Error: Could not retrieve Design product.")
            return False
            
        rootComp = design.rootComponent
        
        # Locate "Left Wing" occurrence
        left_wing_occ = None
        for occ in rootComp.occurrences:
            if "Left Wing" in occ.component.name:
                left_wing_occ = occ
                break
                
        if not left_wing_occ:
            print("Error: Left Wing component occurrence not found.")
            return False
            
        l_wing_comp = left_wing_occ.component
        
        # Clean up any existing lock joints in root to allow re-runs
        print("Cleaning up previous rigid locking joints...")
        for i in range(rootComp.joints.count - 1, -1, -1):
            j = rootComp.joints.item(i)
            if j.name == "Inboard_Wing_Rigid_Lock":
                try: j.deleteMe()
                except: pass
        for i in range(rootComp.asBuiltJoints.count - 1, -1, -1):
            j = rootComp.asBuiltJoints.item(i)
            if j.name == "Inboard_Wing_Rigid_Lock":
                try: j.deleteMe()
                except: pass
                
        # Clean up any existing split sub-components or joint features under Left Wing
        print("Cleaning up previous joint and split components...")
        for i in range(l_wing_comp.joints.count - 1, -1, -1):
            try: l_wing_comp.joints.item(i).deleteMe()
            except: pass
        for i in range(l_wing_comp.asBuiltJoints.count - 1, -1, -1):
            try: l_wing_comp.asBuiltJoints.item(i).deleteMe()
            except: pass
        for i in range(l_wing_comp.occurrences.count - 1, -1, -1):
            occ = l_wing_comp.occurrences.item(i)
            if "Left Wing Inboard" in occ.name or "Left Wing Mid" in occ.name or "Left Wing Outboard" in occ.name:
                try: occ.deleteMe()
                except: pass
        for i in range(l_wing_comp.sketches.count - 1, -1, -1):
            s = l_wing_comp.sketches.item(i)
            if "Sketch_Hinge" in s.name:
                try: s.deleteMe()
                except: pass
        for i in range(l_wing_comp.constructionPlanes.count - 1, -1, -1):
            p = l_wing_comp.constructionPlanes.item(i)
            if "Plane_Hinge" in p.name:
                try: p.deleteMe()
                except: pass
        adsk.doEvents()
        
        # Ground parent Left Wing occurrence
        left_wing_occ.isGrounded = True
        
        # Rebuild the Unified_Wing_Half body from scratch to ensure a clean split
        wing_body = rebuild_wing(l_wing_comp)
            
        if not wing_body:
            print("Error: Unified_Wing_Half body could not be located or rebuilt.")
            return False
            
        # Create splitting tools: Plane_Hinge2 (-375 cm) and cylindrical surface for Hinge 1 Split
        print("Creating splitting tools for double-hinge stations...")
        planes_lw = l_wing_comp.constructionPlanes
        
        plane_input2 = planes_lw.createInput()
        plane_input2.setByOffset(l_wing_comp.yZConstructionPlane, adsk.core.ValueInput.createByReal(-375.0))
        hinge2_plane = planes_lw.add(plane_input2)
        hinge2_plane.name = "Plane_Hinge2"
        adsk.doEvents()
        
        # Create cylindrical surface for Hinge 1 Split (Center = (80, 285.2), Radius = 210)
        print("Creating cylindrical surface for Hinge 1 Split...")
        cyl_sketch = l_wing_comp.sketches.add(l_wing_comp.xYConstructionPlane)
        cyl_sketch.name = "Sketch_Hinge1_Cylinder"
        center_pt = adsk.core.Point3D.create(80.0, 285.2, 0.0)
        circle = cyl_sketch.sketchCurves.sketchCircles.addByCenterRadius(center_pt, 210.0)
        
        # Extrude circle as a surface body
        path_cyl = l_wing_comp.features.createPath(circle)
        extrude_feats = l_wing_comp.features.extrudeFeatures
        extrude_input = extrude_feats.createInput(path_cyl, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        extrude_input.isSolid = False # Surface body
        extrude_input.setSymmetricExtent(adsk.core.ValueInput.createByReal(100.0), True)
        
        cyl_feature = extrude_feats.add(extrude_input)
        cyl_body = cyl_feature.bodies.item(0)
        cyl_body.name = "Hinge1_Split_Cylinder"
        
        # Split 1: Split at Hinge 1 (cylindrical face)
        print("Splitting Wing at Hinge 1 using cylindrical face...")
        split_feats = l_wing_comp.features.splitBodyFeatures
        split_input1 = split_feats.createInput(wing_body, cyl_body, True)
        split_feats.add(split_input1)
        adsk.doEvents()
        
        # Clean up temporary cylindrical surface feature and sketch
        cyl_feature.deleteMe()
        cyl_sketch.deleteMe()
        
        # Locate the outboard wing section to split at Hinge 2
        outboard_temp_body = None
        for b in l_wing_comp.bRepBodies:
            bbox = b.boundingBox
            x_center = (bbox.minPoint.x + bbox.maxPoint.x) / 2.0
            if x_center < -160.0:
                outboard_temp_body = b
                break
                
        if not outboard_temp_body:
            print("Error: Outboard body not found after Split 1.")
            return False
            
        # Split 2: Split at Hinge 2 (-375.0)
        print("Splitting Wing at Hinge 2 (X = -375.0 cm)...")
        split_input2 = split_feats.createInput(outboard_temp_body, hinge2_plane, True)
        split_feats.add(split_input2)
        adsk.doEvents()
        
        # Sort bodies into Inboard, Mid, and Outboard lists
        inboard_bodies = []
        mid_bodies = []
        outboard_bodies = []
        for b in l_wing_comp.bRepBodies:
            bbox = b.boundingBox
            x_center = (bbox.minPoint.x + bbox.maxPoint.x) / 2.0
            if x_center > -130.0:
                inboard_bodies.append(b)
            elif x_center > -375.0:
                mid_bodies.append(b)
            else:
                outboard_bodies.append(b)
                
        if not inboard_bodies or not mid_bodies or not outboard_bodies:
            print("Error: Splitting failed to separate inboard, mid, and outboard bodies.")
            # Print body center details for debugging
            for idx, b in enumerate(l_wing_comp.bRepBodies):
                bbox = b.boundingBox
                x_c = (bbox.minPoint.x + bbox.maxPoint.x) / 2.0
                print(f"  Body {idx}: X center = {x_c:.2f} cm")
            return False
            
        # Create sub-components under Left Wing
        print("Creating Left Wing Inboard, Mid, and Outboard sub-components...")
        sub_occs = l_wing_comp.occurrences
        
        inboard_occ = sub_occs.addNewComponent(adsk.core.Matrix3D.create())
        inboard_occ.component.name = "Left Wing Inboard"
        
        mid_occ = sub_occs.addNewComponent(adsk.core.Matrix3D.create())
        mid_occ.component.name = "Left Wing Mid"
        
        outboard_occ = sub_occs.addNewComponent(adsk.core.Matrix3D.create())
        outboard_occ.component.name = "Left Wing Outboard"
        adsk.doEvents()
        
        # Move bodies to new components
        print("Moving bodies to their respective sub-components...")
        for b in inboard_bodies:
            b.moveToComponent(inboard_occ)
        for b in mid_bodies:
            b.moveToComponent(mid_occ)
        for b in outboard_bodies:
            b.moveToComponent(outboard_occ)
        adsk.doEvents()
        
        # Create Hinge 1 and Hinge 2 Axis Lines
        print("Creating Hinge 1 and Hinge 2 Axis sketches...")
        sketch_axis1 = l_wing_comp.sketches.add(l_wing_comp.xYConstructionPlane)
        sketch_axis1.name = "Sketch_Hinge1_Axis"
        sketch_axis1.is3DEnabled = True
        
        p1 = adsk.core.Point3D.create(-130.0, 285.2, -15.33)
        p2 = adsk.core.Point3D.create(-130.0 + 4.735, 285.2 + 6.219, -15.33 + 6.237)
        lines1 = sketch_axis1.sketchCurves.sketchLines
        hinge_line1 = lines1.addByTwoPoints(p1, p2)
        
        sketch_axis2 = l_wing_comp.sketches.add(l_wing_comp.xYConstructionPlane)
        sketch_axis2.name = "Sketch_Hinge2_Axis"
        sketch_axis2.is3DEnabled = True
        
        # Helper to compute Gull-Wing Z height at Hinge 2
        def get_gull_wing_z(x_cm):
            s = abs(x_cm)
            if s <= 160.0:
                return -26.0 + 0.08749 * s - 6.34e-5 * s**2
            else:
                u = s - 160.0
                A = 9.78029e-8
                B = -1.65848e-4
                C = 0.06720
                D = -13.62
                return A * u**3 + B * u**2 + C * u + D

        p3 = adsk.core.Point3D.create(-375.0, 425.0, get_gull_wing_z(-375.0))
        p4 = adsk.core.Point3D.create(-375.0, 435.0, get_gull_wing_z(-375.0))
        lines2 = sketch_axis2.sketchCurves.sketchLines
        hinge_line2 = lines2.addByTwoPoints(p3, p4)
        adsk.doEvents()
        
        # Create Revolute Joints
        asBuiltJoints = l_wing_comp.asBuiltJoints
        
        # Joint 1: Revolute Joint between Mid and Inboard (Hinge 1)
        print("Creating Revolute Joint 1 (Hinge 1 along skewed axis)...")
        joint_geom1 = adsk.fusion.JointGeometry.createByCurve(hinge_line1, adsk.fusion.JointKeyPointTypes.StartKeyPoint)
        jointInput1 = asBuiltJoints.createInput(mid_occ, inboard_occ, joint_geom1)
        jointInput1.setAsRevoluteJointMotion(adsk.fusion.JointDirections.CustomJointDirection, hinge_line1)
        joint1 = asBuiltJoints.add(jointInput1)
        joint1.name = "Left_Sto_Wing_Folding_Joint1"
        
        # Apply limits for Joint 1: 0 to 134 degrees
        rev_motion1 = adsk.fusion.RevoluteJointMotion.cast(joint1.jointMotion)
        if rev_motion1:
            limits = rev_motion1.rotationLimits
            limits.isMinimumValueEnabled = True
            limits.minimumValue = 0.0
            limits.isMaximumValueEnabled = True
            limits.maximumValue = math.radians(134.0)
            
        # Joint 2: Revolute Joint between Outboard and Mid (Hinge 2)
        print("Creating Revolute Joint 2 (Hinge 2 along chordwise axis)...")
        joint_geom2 = adsk.fusion.JointGeometry.createByCurve(hinge_line2, adsk.fusion.JointKeyPointTypes.StartKeyPoint)
        jointInput2 = asBuiltJoints.createInput(outboard_occ, mid_occ, joint_geom2)
        jointInput2.setAsRevoluteJointMotion(adsk.fusion.JointDirections.CustomJointDirection, hinge_line2)
        joint2 = asBuiltJoints.add(jointInput2)
        joint2.name = "Left_Sto_Wing_Folding_Joint2"
        
        # Apply limits for Joint 2: 0 to 128 degrees
        rev_motion2 = adsk.fusion.RevoluteJointMotion.cast(joint2.jointMotion)
        if rev_motion2:
            limits = rev_motion2.rotationLimits
            limits.isMinimumValueEnabled = True
            limits.minimumValue = 0.0
            limits.isMaximumValueEnabled = True
            limits.maximumValue = math.radians(128.0)
        adsk.doEvents()
            
        # Lock Inboard component to the parent Left Wing occurrence
        print("Resolving assembly path context for inboard component lock...")
        resolved_inboard_occ = None
        for occ in left_wing_occ.childOccurrences:
            if "Left Wing Inboard" in occ.name:
                resolved_inboard_occ = occ
                break
                
        if resolved_inboard_occ:
            print("Locking Inboard wing component to the parent Left Wing occurrence...")
            root_asbuilt = rootComp.asBuiltJoints
            rigidInput = root_asbuilt.createInput(left_wing_occ, resolved_inboard_occ, None)
            rigidInput.setAsRigidJointMotion()
            rigid_lock = root_asbuilt.add(rigidInput)
            rigid_lock.name = "Inboard_Wing_Rigid_Lock"
        else:
            print("Error: Could not resolve Left Wing Inboard assembly context.")
            return False
        
        print("Success! Double-hinged assembly generated with joints and limits.")
        return True
        
    except Exception as e:
        print("Split and joint script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
