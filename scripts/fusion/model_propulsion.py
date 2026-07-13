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
    # Delete all features in the timeline of this component to prevent duplicate bodies
    for i in range(comp.features.count - 1, -1, -1):
        try:
            comp.features.item(i).deleteMe()
        except:
            pass
            
    # Delete bodies directly if any remain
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

def create_cylinder_in_component(comp, x_center, y_start, z_center, radius, length_y, name):
    """
    Creates a cylinder body in the specified component.
    XZ-parallel sketch plane at y_start.
    Local u = global X, local v = negative global Z.
    """
    planes = comp.constructionPlanes
    plane_input = planes.createInput()
    offset = adsk.core.ValueInput.createByReal(y_start)
    plane_input.setByOffset(comp.xZConstructionPlane, offset)
    offset_plane = planes.add(plane_input)
    offset_plane.name = f"Plane_Cyl_{name}"
    
    sketch = comp.sketches.add(offset_plane)
    sketch.name = f"Sketch_Cyl_{name}"
    
    center = adsk.core.Point3D.create(x_center, -z_center, 0.0)
    sketch.sketchCurves.sketchCircles.addByCenterRadius(center, radius)
    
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
        if "Propulsion" not in components:
            print("Error: Propulsion component not found.")
            return False
            
        print("Modeling Propulsion Components (Full Scale)...")
        prop_comp = components["Propulsion"]
        clean_component(prop_comp)
        
        # Full scale coordinates (in cm)
        
        # 1. Custom Relocated Turbocharger (forward of engine block)
        create_box_in_component(
            prop_comp,
            x_center=0.0,
            y_start=398.0,
            z_bottom=45.0,
            length_y=22.0,
            width_x=20.0,
            height_z=20.0,
            name="Turbocharger"
        )
        adsk.doEvents()
        
        # 2. OM654 M Engine Block (Stripped)
        create_box_in_component(
            prop_comp,
            x_center=0.0,
            y_start=420.0,
            z_bottom=30.0,
            length_y=50.0,
            width_x=25.0,
            height_z=50.0,
            name="OM654_Engine_Block"
        )
        adsk.doEvents()
        
        # 3. EMRAX 228 e-Motor (Axial Flux)
        create_cylinder_in_component(
            prop_comp,
            x_center=0.0,
            y_start=480.0,
            z_center=55.0,
            radius=11.4,
            length_y=8.6,
            name="EMRAX_228_Motor"
        )
        adsk.doEvents()
        
        # 4. PSRU Gearbox (enclosing crankshaft and prop centerline at Z=55)
        create_box_in_component(
            prop_comp,
            x_center=0.0,
            y_start=490.0,
            z_bottom=45.0,
            length_y=20.0,
            width_x=24.0,
            height_z=20.0,
            name="PSRU_Gearbox"
        )
        adsk.doEvents()
        
        # 5. Propshaft Extender (centered at Z = 55 cm, length 50 cm)
        create_cylinder_in_component(
            prop_comp,
            x_center=0.0,
            y_start=510.0,
            z_center=55.0,
            radius=3.0,
            length_y=50.0,
            name="Propshaft_Extender"
        )
        adsk.doEvents()
        
        # 6. Pusher Propeller Hub (Spinner) (centered at Z = 55 cm, spinner radius 15 cm)
        create_cylinder_in_component(
            prop_comp,
            x_center=0.0,
            y_start=560.0,
            z_center=55.0,
            radius=15.0,
            length_y=6.0,
            name="Propeller_Hub"
        )
        adsk.doEvents()
        
        print("Propulsion components successfully modeled!")
        return True
        
    except Exception as e:
        print("Propulsion script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
