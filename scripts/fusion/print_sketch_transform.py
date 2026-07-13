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
        
        wing_occ = next((occ for occ in rootComp.occurrences if occ.component.name == "Right Wing"), None)
        if not wing_occ:
            print("Right Wing component not found.")
            return False
            
        comp = wing_occ.component
        
        # Clean sketches
        for s in comp.sketches:
            s.deleteMe()
        for p in comp.constructionPlanes:
            p.deleteMe()
            
        # Create YZ offset plane
        planes = comp.constructionPlanes
        plane_input = planes.createInput()
        offset = adsk.core.ValueInput.createByReal(3.010)
        plane_input.setByOffset(comp.yZConstructionPlane, offset)
        test_plane = planes.add(plane_input)
        
        sketch = comp.sketches.add(test_plane)
        
        # Print transform matrix
        mat = sketch.transform
        print("Left Wing YZ plane transform matrix:")
        # Elements of the matrix
        # Row 0: R00 R01 R02 Tx
        # Row 1: R10 R11 R12 Ty
        # Row 2: R20 R21 R22 Tz
        # Row 3: 0   0   0   1
        # In Fusion API, Matrix3D.translation, Matrix3D.asArray() etc.
        arr = mat.asArray()
        print(f"Row 0: {arr[0]:.3f}, {arr[1]:.3f}, {arr[2]:.3f}, {arr[3]:.3f}")
        print(f"Row 1: {arr[4]:.3f}, {arr[5]:.3f}, {arr[6]:.3f}, {arr[7]:.3f}")
        print(f"Row 2: {arr[8]:.3f}, {arr[9]:.3f}, {arr[10]:.3f}, {arr[11]:.3f}")
        print(f"Row 3: {arr[12]:.3f}, {arr[13]:.3f}, {arr[14]:.3f}, {arr[15]:.3f}")
        
        return True
        
    except Exception as e:
        print("Script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
