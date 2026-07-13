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
    # Delete lofts
    lofts = comp.features.loftFeatures
    for i in range(lofts.count - 1, -1, -1):
        try:
            lofts.item(i).deleteMe()
        except:
            pass
            
    # Delete extrudes
    extrudes = comp.features.extrudeFeatures
    for i in range(extrudes.count - 1, -1, -1):
        try:
            extrudes.item(i).deleteMe()
        except:
            pass
            
    # Delete bodies
    for i in range(comp.bRepBodies.count - 1, -1, -1):
        try:
            comp.bRepBodies.item(i).deleteMe()
        except:
            pass
            
    # Delete sketches
    for i in range(comp.sketches.count - 1, -1, -1):
        try:
            comp.sketches.item(i).deleteMe()
        except:
            pass
            
    # Delete construction planes
    for i in range(comp.constructionPlanes.count - 1, -1, -1):
        try:
            p = comp.constructionPlanes.item(i)
            p.deleteMe()
        except:
            pass

def draw_aerodynamic_profile(sketch, y_coord, width, height, z_offset=0.0, is_symmetric=False):
    """
    Draws a smooth profile using two half-ellipses sharing width.
    Points are calculated in world coordinates and converted to sketch space via modelToSheetSpace.
    """
    pts = adsk.core.ObjectCollection.create()
    num_steps = 40
    if is_symmetric:
        h_upper = height * 0.5
        h_lower = height * 0.5
    else:
        h_upper = height * 0.75
        h_lower = height * 0.25
    w_half = width / 2.0
    
    for i in range(num_steps):
        theta = i * 2.0 * math.pi / num_steps
        x_w = w_half * math.cos(theta)
        y_w = y_coord
        if 0 <= theta <= math.pi:
            z_w = z_offset + h_upper * math.sin(theta)
        else:
            z_w = z_offset + h_lower * math.sin(theta)
            
        world_pt = adsk.core.Point3D.create(x_w, y_w, z_w)
        pts.add(sketch.modelToSketchSpace(world_pt))
        
    # Append starting point to close the spline profile
    world_start = adsk.core.Point3D.create(w_half, y_coord, z_offset)
    pts.add(sketch.modelToSketchSpace(world_start))
    sketch.sketchCurves.sketchFittedSplines.add(pts)

def draw_construction_reference(sketch, st_name):
    """
    Draws construction lines representing the propulsion components to assist in fitment visualization.
    Local u = global X, local v = negative global Z.
    """
    lines = sketch.sketchCurves.sketchLines
    circles = sketch.sketchCurves.sketchCircles
    
    if st_name == "Engine_Block_End":
        # Draw Mercedes OM654 Engine Block: Width 25 cm, Height 50 cm, Z = [30.0, 80.0] cm (local v = [-30.0, -80.0])
        p1 = adsk.core.Point3D.create(-12.5, -30.0, 0.0)
        p2 = adsk.core.Point3D.create(12.5, -80.0, 0.0)
        rect_lines = lines.addTwoPointRectangle(p1, p2)
        for i in range(rect_lines.count):
            rect_lines.item(i).isConstruction = True
            
        # Draw crankshaft center reference at Z = 55.0 cm (local v = -55.0)
        c_pt = adsk.core.Point3D.create(0.0, -55.0, 0.0)
        c = circles.addByCenterRadius(c_pt, 2.0)
        c.isConstruction = True
        
    elif st_name == "Gearbox_End":
        # Draw PSRU Gearbox: Width 24 cm, Height 30 cm, Z = [45.0, 75.0] cm (local v = [-45.0, -75.0])
        p1 = adsk.core.Point3D.create(-12.0, -45.0, 0.0)
        p2 = adsk.core.Point3D.create(12.0, -75.0, 0.0)
        rect_lines = lines.addTwoPointRectangle(p1, p2)
        for i in range(rect_lines.count):
            rect_lines.item(i).isConstruction = True
            
        # Draw e-motor outer envelope (EMRAX 228, radius 11.4 cm) at crankshaft center Z = 55.0 cm
        c1_pt = adsk.core.Point3D.create(0.0, -55.0, 0.0)
        c1 = circles.addByCenterRadius(c1_pt, 11.4)
        c1.isConstruction = True
        
        # Draw propeller shaft output center reference at Z = 70.0 cm (local v = -70.0)
        c2_pt = adsk.core.Point3D.create(0.0, -70.0, 0.0)
        c2 = circles.addByCenterRadius(c2_pt, 3.0)
        c2.isConstruction = True
        
    elif st_name == "Prop_Hub_Cut":
        # Draw propshaft extender tube outer diameter (radius 3.0 cm) at Z = 70.0 cm
        c_pt = adsk.core.Point3D.create(0.0, -70.0, 0.0)
        c = circles.addByCenterRadius(c_pt, 3.0)
        c.isConstruction = True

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
        
        # Locate component
        components = {occ.component.name: occ.component for occ in rootComp.occurrences}
        if "Fuselage" not in components:
            print("Error: Fuselage component not found.")
            return False
            
        print("Modeling Fuselage OML (Full Scale)...")
        fuse_comp = components["Fuselage"]
        clean_component(fuse_comp)
        
        # Refined Full scale Fuselage Stations with strict downward roofline taper:
        # 1. Increased Row 2 and 3 height to 140.0 cm to establish a cambered teardrop roofline taper
        #    and provide extra seating headroom (Zmax = 105.0 cm).
        # 2. Increased Row 1 height to 130.0 cm to blend cockpit snout smoothly.
        # 3. Gearbox end station height increased to 58.0 cm and width to 40.0 cm, centered at Z = 61.0 cm.
        #    This places Zmax at 90.0 cm (eliminates the valley under 560.0 cm Zmax = 85.0 cm) and bottom Zmin at 32.0 cm (enclosing gearbox).
        fuse_stations = [
            {"Y": 0.0,    "w": 5.0,   "h": 5.0,   "z_offset": 0.0,    "is_sym": False, "name": "Nose_Tip"},
            {"Y": 120.0,  "w": 85.0,  "h": 132.0, "z_offset": 0.0,    "is_sym": False, "name": "Row_1_Cockpit"},
            {"Y": 205.0,  "w": 135.0, "h": 144.0, "z_offset": 0.0,    "is_sym": False, "name": "Row_2_Cabin"},
            {"Y": 290.0,  "w": 135.0, "h": 144.0, "z_offset": 0.0,    "is_sym": False, "name": "Row_3_Cabin"},
            {"Y": 420.0,  "w": 85.0,  "h": 128.0, "z_offset": 2.0,    "is_sym": False, "name": "Firewall"},
            {"Y": 470.0,  "w": 50.0,  "h": 111.5, "z_offset": 36.25,  "is_sym": True,  "name": "Engine_Block_End"},
            {"Y": 510.0,  "w": 40.0,  "h": 83.5,  "z_offset": 42.25,  "is_sym": True,  "name": "Gearbox_End"},
            {"Y": 560.0,  "w": 30.0,  "h": 30.0,  "z_offset": 55.0,   "is_sym": True,  "name": "Prop_Hub_Cut"}
        ]
        
        fuse_profiles = []
        planes = fuse_comp.constructionPlanes
        
        for st in fuse_stations:
            sketch = None
            if st["Y"] == 0.0:
                sketch = fuse_comp.sketches.add(fuse_comp.xZConstructionPlane)
            else:
                plane_input = planes.createInput()
                offset = adsk.core.ValueInput.createByReal(st["Y"])
                plane_input.setByOffset(fuse_comp.xZConstructionPlane, offset)
                offset_plane = planes.add(plane_input)
                offset_plane.name = f"Plane_{st['name']}"
                sketch = fuse_comp.sketches.add(offset_plane)
                
            sketch.name = f"Sketch_{st['name']}"
            draw_aerodynamic_profile(sketch, st["Y"], st["w"], st["h"], st["z_offset"], st["is_sym"])
            draw_construction_reference(sketch, st["name"])
            fuse_profiles.append(sketch.profiles.item(0))
            adsk.doEvents()
            
        # Create keel and spine guide rails in a 3D sketch on YZ plane.
        rail_sketch = fuse_comp.sketches.add(fuse_comp.yZConstructionPlane)
        rail_sketch.name = "Sketch_Fuselage_Rails"
        rail_sketch.is3DEnabled = True
        
        # Keel (bottom rail) in world space converted to YZ sketch space
        keel_pts = adsk.core.ObjectCollection.create()
        keel_pts.add(get_sketch_point(rail_sketch, 0.0, 0.0, -1.25))
        keel_pts.add(get_sketch_point(rail_sketch, 0.0, 120.0, -33.0))
        keel_pts.add(get_sketch_point(rail_sketch, 0.0, 205.0, -36.0))
        keel_pts.add(get_sketch_point(rail_sketch, 0.0, 290.0, -36.0))
        keel_pts.add(get_sketch_point(rail_sketch, 0.0, 420.0, -30.0))
        keel_pts.add(get_sketch_point(rail_sketch, 0.0, 470.0, -19.5))
        keel_pts.add(get_sketch_point(rail_sketch, 0.0, 510.0, 0.5))
        keel_pts.add(get_sketch_point(rail_sketch, 0.0, 560.0, 40.0))
        keel_rail = rail_sketch.sketchCurves.sketchFittedSplines.add(keel_pts)
        
        # Spine (top rail) in world space converted to YZ sketch space
        spine_pts = adsk.core.ObjectCollection.create()
        spine_pts.add(get_sketch_point(rail_sketch, 0.0, 0.0, 3.75))
        spine_pts.add(get_sketch_point(rail_sketch, 0.0, 120.0, 99.0))
        spine_pts.add(get_sketch_point(rail_sketch, 0.0, 205.0, 108.0))
        spine_pts.add(get_sketch_point(rail_sketch, 0.0, 290.0, 108.0))
        spine_pts.add(get_sketch_point(rail_sketch, 0.0, 420.0, 98.0))
        spine_pts.add(get_sketch_point(rail_sketch, 0.0, 470.0, 92.0))
        spine_pts.add(get_sketch_point(rail_sketch, 0.0, 510.0, 84.0))
        spine_pts.add(get_sketch_point(rail_sketch, 0.0, 560.0, 70.0))
        spine_rail = rail_sketch.sketchCurves.sketchFittedSplines.add(spine_pts)
        
        # Create Fuselage Loft with keel and spine guide rails
        lofts = fuse_comp.features.loftFeatures
        fuse_input = lofts.createInput(adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        for prof in fuse_profiles:
            fuse_input.loftSections.add(prof)
            
        keel_path = fuse_comp.features.createPath(keel_rail)
        spine_path = fuse_comp.features.createPath(spine_rail)
        fuse_input.centerLineOrRails.addRail(keel_path)
        fuse_input.centerLineOrRails.addRail(spine_path)
        
        fuse_loft = lofts.add(fuse_input)
        fuse_loft.bodies.item(0).name = "Fuselage_OML"
        print("Fuselage OML body successfully lofted with keel and spine guide rails!")
        return True
        
    except Exception as e:
        print("Fuselage script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
