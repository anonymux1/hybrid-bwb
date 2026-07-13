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
    # Delete mirror features
    mirrors = comp.features.mirrorFeatures
    for i in range(mirrors.count - 1, -1, -1):
        try:
            mirrors.item(i).deleteMe()
        except Exception as e:
            print(f"  Failed to delete mirror: {str(e)}")

    # Delete lofts
    lofts = comp.features.loftFeatures
    for i in range(lofts.count - 1, -1, -1):
        try:
            lofts.item(i).deleteMe()
        except Exception as e:
            print(f"  Failed to delete loft: {str(e)}")
            
    # Delete extrudes
    extrudes = comp.features.extrudeFeatures
    for i in range(extrudes.count - 1, -1, -1):
        try:
            extrudes.item(i).deleteMe()
        except Exception as e:
            print(f"  Failed to delete extrude: {str(e)}")
            
    # Delete bodies
    for i in range(comp.bRepBodies.count - 1, -1, -1):
        try:
            comp.bRepBodies.item(i).deleteMe()
        except Exception as e:
            print(f"  Failed to delete body: {str(e)}")
            
    # Delete sketches
    for i in range(comp.sketches.count - 1, -1, -1):
        try:
            sketch = comp.sketches.item(i)
            sketch_name = sketch.name
            sketch.deleteMe()
        except Exception as e:
            print(f"  Failed to delete sketch '{sketch_name}': {str(e)}")
            
    # Delete construction planes
    for i in range(comp.constructionPlanes.count - 1, -1, -1):
        try:
            p = comp.constructionPlanes.item(i)
            plane_name = p.name
            p.deleteMe()
        except Exception as e:
            print(f"  Failed to delete plane '{plane_name}': {str(e)}")

def generate_naca_points(m, p, t, chord, y_le, z_le, twist_deg=0.0, f_blend=0.0, reflex=False):
    """
    Generates list of Point3D for a NACA 4-digit airfoil.
    Uses corrected coefficient (-0.1036) to close the trailing edge with exactly zero thickness.
    If f_blend > 0, blends the last 25% of the chord into a flat trailing edge wedge.
    If reflex is True, uses the NACA 231xx reflexed mean line scaled by camber factor.
    """
    num_points = 20
    pts_upper = []
    pts_lower = []
    
    alpha = math.radians(twist_deg)
    y_ac = y_le + 0.25 * chord
    z_ac = z_le
    
    x_vals = []
    for i in range(num_points + 1):
        theta = i * math.pi / num_points
        x_vals.append(0.5 * (1.0 - math.cos(theta)))
        
    # First pass to find upper and lower limits at x = 0.75
    x_ref = 0.75
    yt_ref = 5.0 * t * (
        0.2969 * math.sqrt(x_ref) - 
        0.1260 * x_ref - 
        0.3516 * x_ref**2 + 
        0.2843 * x_ref**3 - 
        0.1036 * x_ref**4
    )
    if reflex:
        r = 0.2170
        k1 = 15.793
        k2_k1 = 0.00677
        factor_ref = 1.0 if x_ref <= r else k2_k1
        yc_ref = (k1 / 6.0) * (factor_ref * (x_ref - r)**3 - k2_k1 * (1.0 - r)**3 * x_ref - r**3 * x_ref + r**3)
        camber_scale = m / 0.02 if m > 0.0 else 0.0
        yc_ref *= camber_scale
    elif p == 0.0 or m == 0.0:
        yc_ref = 0.0
    else:
        if x_ref <= p:
            yc_ref = (m / p**2) * (2.0 * p * x_ref - x_ref**2)
        else:
            yc_ref = (m / (1.0 - p)**2) * ((1.0 - 2.0 * p) + 2.0 * p * x_ref - x_ref**2)
            
    y_u_ref = yc_ref + yt_ref
    y_l_ref = yc_ref - yt_ref
        
    for x in x_vals:
        # Corrected coefficient closes trailing edge at x = 1.0
        yt = 5.0 * t * (
            0.2969 * math.sqrt(x) - 
            0.1260 * x - 
            0.3516 * x**2 + 
            0.2843 * x**3 - 
            0.1036 * x**4
        )
        
        if reflex:
            r = 0.2170
            k1 = 15.793
            k2_k1 = 0.00677
            factor = 1.0 if x <= r else k2_k1
            yc = (k1 / 6.0) * (factor * (x - r)**3 - k2_k1 * (1.0 - r)**3 * x - r**3 * x + r**3)
            
            factor_slope = 3.0 if x <= r else 3.0 * k2_k1
            dyc_dx = (k1 / 6.0) * (factor_slope * (x - r)**2 - k2_k1 * (1.0 - r)**3 - r**3)
            
            camber_scale = m / 0.02 if m > 0.0 else 0.0
            yc *= camber_scale
            dyc_dx *= camber_scale
        elif p == 0.0 or m == 0.0:
            yc = 0.0
            dyc_dx = 0.0
        else:
            if x <= p:
                yc = (m / p**2) * (2.0 * p * x - x**2)
                dyc_dx = (2.0 * m / p**2) * (p - x)
            else:
                yc = (m / (1.0 - p)**2) * ((1.0 - 2.0 * p) + 2.0 * p * x - x**2)
                dyc_dx = (2.0 * m / (1.0 - p)**2) * (p - x)
                
        theta_c = math.atan(dyc_dx)
        
        x_u = x - yt * math.sin(theta_c)
        y_u = yc + yt * math.cos(theta_c)
        
        x_l = x + yt * math.sin(theta_c)
        y_l = yc - yt * math.cos(theta_c)
        
        # Apply flat upper/lower skin blending for x >= 0.75 to thin the duck tail
        if x >= 0.75 and f_blend > 0.0:
            factor_blend = (1.0 - x) / 0.25
            y_u_flat = y_u_ref * factor_blend
            y_l_flat = y_l_ref * factor_blend
            
            y_u = (1.0 - f_blend) * y_u + f_blend * y_u_flat
            y_l = (1.0 - f_blend) * y_l + f_blend * y_l_flat
        
        Y_u_raw = y_le + x_u * chord
        Z_u_raw = z_le + y_u * chord
        
        Y_l_raw = y_le + x_l * chord
        Z_l_raw = z_le + y_l * chord
        
        # Rotate by twist about AC
        Y_u = y_ac + (Y_u_raw - y_ac) * math.cos(alpha) - (Z_u_raw - z_ac) * math.sin(alpha)
        Z_u = z_ac + (Y_u_raw - y_ac) * math.sin(alpha) + (Z_u_raw - z_ac) * math.cos(alpha)
        
        Y_l = y_ac + (Y_l_raw - y_ac) * math.cos(alpha) - (Z_l_raw - z_ac) * math.sin(alpha)
        Z_l = z_ac + (Y_l_raw - y_ac) * math.sin(alpha) + (Z_l_raw - z_ac) * math.cos(alpha)
        
        pts_upper.append((Y_u, Z_u))
        pts_lower.append((Y_l, Z_l))
        
    return pts_upper, pts_lower

def draw_airfoil_profile(sketch, m, p, t, chord, y_le, z_le, twist_deg=0.0, f_blend=0.0, reflex=False):
    """
    Draws a closed airfoil spline profile in a sketch parallel to YZ plane.
    Maps local u to -pt[1] (-Z) and local v to pt[0] (Y) for correct world orientation.
    """
    pts_upper, pts_lower = generate_naca_points(m, p, t, chord, y_le, z_le, twist_deg, f_blend, reflex)
    combined_pts = pts_lower[::-1] + pts_upper[1:]
    
    points_coll = adsk.core.ObjectCollection.create()
    for pt in combined_pts:
        points_coll.add(adsk.core.Point3D.create(-pt[1], pt[0], 0.0))
        
    sketch.sketchCurves.sketchFittedSplines.add(points_coll)

def get_sketch_point(sketch, x, y, z):
    """
    Translates world coordinates to local sketch plane coordinates.
    """
    world_pt = adsk.core.Point3D.create(x, y, z)
    return sketch.modelToSketchSpace(world_pt)

def run(context=None):
    try:
        app = adsk.core.Application.get()
        doc = get_target_document("BWB-C")
        if not doc:
            print("Error: Target document BWB-C not open.")
            return False
            
        design = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if not design:
            print("Error: Could not retrieve Design product from BWB-C document.")
            return False
            
        rootComp = design.rootComponent
        
        components = {occ.component.name: occ.component for occ in rootComp.occurrences}
        if "Left Wing" not in components or "Duck Tail" not in components:
            print("Error: Required components not found.")
            return False
            
        # Clean obsolete components to prevent duplicate OML geometry
        print("Cleaning obsolete components...")
        if "Right Wing" in components:
            clean_component(components["Right Wing"])
        clean_component(components["Duck Tail"])
        
        # Model unified wings in the Left Wing component
        print("Modeling Unified Wing OML with Canted Winglets...")
        l_wing_comp = components["Left Wing"]
        clean_component(l_wing_comp)
        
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
            
            # Retrieve exact world coordinates of the profile LE and TE vertices
            spline = sketch.sketchCurves.sketchFittedSplines.item(0)
            te_point = spline.fitPoints.item(0)
            le_point = spline.fitPoints.item(20)
            le_world_pts.append(le_point.worldGeometry)
            te_world_pts.append(te_point.worldGeometry)
            adsk.doEvents()
            
        # Create LE and TE guide rails in a single 3D sketch on XY plane (stations 0 to 6)
        rail_sketch_lw = l_wing_comp.sketches.add(l_wing_comp.xYConstructionPlane)
        rail_sketch_lw.name = "Sketch_Left_Wing_Rails"
        rail_sketch_lw.is3DEnabled = True
        
        le_pts = adsk.core.ObjectCollection.create()
        te_pts = adsk.core.ObjectCollection.create()
        
        for pt in le_world_pts: # All 7 stations
            le_pts.add(rail_sketch_lw.modelToSketchSpace(pt))
        for pt in te_world_pts: # All 7 stations
            te_pts.add(rail_sketch_lw.modelToSketchSpace(pt))
            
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
        
        # Mirror the unified wing body to create the symmetric right panel
        print("Mirroring Unified Wing to create right side...")
        mirrorFeatures = l_wing_comp.features.mirrorFeatures
        inputEntities = adsk.core.ObjectCollection.create()
        inputEntities.add(wing_body)
        
        mirrorPlane = l_wing_comp.yZConstructionPlane
        mirrorInput = mirrorFeatures.createInput(inputEntities, mirrorPlane)
        mirrorFeatures.add(mirrorInput)
        print("Unified Wing and Winglets successfully generated and mirrored!")
        
        return True
        
    except Exception as e:
        print("Wings script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
