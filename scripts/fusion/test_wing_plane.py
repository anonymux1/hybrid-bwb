import adsk.core
import adsk.fusion
import traceback

def get_target_document(prefix="BWB-C"):
    app = adsk.core.Application.get()
    target_doc = None
    for doc in app.documents:
        if doc.name.startswith(prefix) or prefix in doc.name:
            target_doc = doc
            break
            
    if target_doc:
        if app.activeDocument != target_doc:
            target_doc.activate()
            adsk.doEvents()
        return target_doc
    return None

def run(context=None):
    try:
        app = adsk.core.Application.get()
        doc = get_target_document("BWB-C")
        if not doc:
            print("Error: Target document BWB-C not open.")
            return False
            
        design = adsk.fusion.Design.cast(app.activeProduct)
        rootComp = design.rootComponent
        
        wing_occ = next((occ for occ in rootComp.occurrences if occ.component.name == "Left Wing"), None)
        if not wing_occ:
            print("Left Wing component not found.")
            return False
            
        comp = wing_occ.component
        
        # Clean sketches
        for s in comp.sketches:
            s.deleteMe()
        for p in comp.constructionPlanes:
            p.deleteMe()
            
        # Create YZ offset plane at X = -3.010
        planes = comp.constructionPlanes
        plane_input = planes.createInput()
        offset = adsk.core.ValueInput.createByReal(-3.010)
        plane_input.setByOffset(comp.yZConstructionPlane, offset)
        test_plane = planes.add(plane_input)
        
        sketch = comp.sketches.add(test_plane)
        sketch.name = "Plane_Mapping_Test"
        
        lines = sketch.sketchCurves.sketchLines
        # Line 1: along local U axis (0,0) to (10,0)
        line_u = lines.addByTwoPoints(
            adsk.core.Point3D.create(0.0, 0.0, 0.0),
            adsk.core.Point3D.create(10.0, 0.0, 0.0)
        )
        # Line 2: along local V axis (0,0) to (0,5)
        line_v = lines.addByTwoPoints(
            adsk.core.Point3D.create(0.0, 0.0, 0.0),
            adsk.core.Point3D.create(0.0, 5.0, 0.0)
        )
        
        # Get start/end in global coordinates
        # We can find the points in the sketch
        pt_u_end = line_u.endSketchPoint.geometry
        pt_u_end_world = sketch.modelToSheetSpace(pt_u_end) # wait, modelToSheetSpace is sheet space.
        # Actually, let's use the sketchPoint.worldGeometry which gives global 3D coordinates!
        w_u_start = line_u.startSketchPoint.worldGeometry
        w_u_end = line_u.endSketchPoint.worldGeometry
        w_v_end = line_v.endSketchPoint.worldGeometry
        
        print(f"U-axis end: local (10,0) -> global ({w_u_end.x:.3f}, {w_u_end.y:.3f}, {w_u_end.z:.3f})")
        print(f"V-axis end: local (0,5) -> global ({w_v_end.x:.3f}, {w_v_end.y:.3f}, {w_v_end.z:.3f})")
        
        return True
        
    except Exception as e:
        print("Script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
