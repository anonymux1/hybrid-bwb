import adsk.core
import adsk.fusion
import traceback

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

def create_box_in_component(comp, x_center, y_start, z_bottom, length_y, width_x, height_z, name):
    """
    Creates a cuboid body in the specified component.
    XZ-parallel sketch plane at y_start.
    Local u = global X, local v = negative global Z.
    """
    planes = comp.constructionPlanes
    plane_input = planes.createInput()
    offset = adsk.core.ValueInput.createByReal(y_start)
    plane_input.setByOffset(comp.xZConstructionPlane, offset)
    offset_plane = planes.add(plane_input)
    offset_plane.name = f"Plane_Box_{name}"
    
    sketch = comp.sketches.add(offset_plane)
    sketch.name = f"Sketch_Box_{name}"
    
    w_half = width_x / 2.0
    p1 = adsk.core.Point3D.create(x_center - w_half, -z_bottom, 0.0)
    p2 = adsk.core.Point3D.create(x_center + w_half, -(z_bottom + height_z), 0.0)
    sketch.sketchCurves.sketchLines.addTwoPointRectangle(p1, p2)
    
    profile = sketch.profiles.item(0)
    extrudes = comp.features.extrudeFeatures
    extrudeInput = extrudes.createInput(profile, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    distance = adsk.core.ValueInput.createByReal(length_y)
    extrudeInput.setDistanceExtent(False, distance)
    extrudeFeature = extrudes.add(extrudeInput)
    extrudeFeature.bodies.item(0).name = name
    return extrudeFeature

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
        if "Systems" not in components:
            print("Error: Systems component not found.")
            return False
            
        print("Modeling Systems Components (Full Scale)...")
        sys_comp = components["Systems"]
        clean_component(sys_comp)
        
        # Battery packs deleted per user request. Component kept clean.
        print("Systems components successfully modeled!")
        return True
        
    except Exception as e:
        print("Systems script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
