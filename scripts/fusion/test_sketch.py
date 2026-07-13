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
        
        # Locate Fuselage component
        fuselage_occ = None
        for occ in rootComp.occurrences:
            if occ.component.name == "Fuselage":
                fuselage_occ = occ
                break
                
        if not fuselage_occ:
            print("Error: Fuselage component not found.")
            return False
            
        comp = fuselage_occ.component
        sketches = comp.sketches
        
        # Test creating offset construction plane parallel to XZ plane (at Y = 5.0 cm)
        planes = comp.constructionPlanes
        plane_input = planes.createInput()
        offset = adsk.core.ValueInput.createByReal(5.0) # 5.0 cm offset
        plane_input.setByOffset(comp.xZConstructionPlane, offset)
        offset_plane = planes.add(plane_input)
        offset_plane.name = "Test Offset Plane"
        
        # Create a test sketch on this plane
        sketch = sketches.add(offset_plane)
        sketch.name = "Test Sketch"
        
        lines = sketch.sketchCurves.sketchLines
        p1 = adsk.core.Point3D.create(0.0, 0.0, 0.0)
        p2 = adsk.core.Point3D.create(5.0, 5.0, 0.0)
        lines.addByTwoPoints(p1, p2)
        
        print("Test sketch created successfully in Fuselage component!")
        return True
        
    except Exception as e:
        print("Script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
