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
            target_doc.activate()
            adsk.doEvents()  # Allow UI to process activation
        return target_doc
    return None

def run(context=None):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        
        # 1. Enforce document targeting
        doc = get_target_document("BWB-C")
        if not doc:
            print("Error: Target document BWB-C not open.")
            return False
            
        design = adsk.fusion.Design.cast(app.activeProduct)
        if not design:
            print("Error: Active product is not a Design.")
            return False
            
        rootComp = design.rootComponent
        occurrences = rootComp.occurrences
        
        # List of components to create for the BWB-230 Milestone C
        component_names = [
            "Fuselage",
            "Left Wing",
            "Right Wing",
            "Duck Tail",
            "Propulsion",
            "Systems"
        ]
        
        created_components = []
        
        # 2. Iterate and create components if they do not already exist
        for comp_name in component_names:
            # Check if component already exists
            existing = None
            for occ in occurrences:
                if occ.component.name == comp_name:
                    existing = occ.component
                    break
            
            if not existing:
                # Create new component
                new_occ = occurrences.addNewComponent(adsk.core.Matrix3D.create())
                new_comp = new_occ.component
                new_comp.name = comp_name
                created_components.append(comp_name)
            else:
                created_components.append(f"{comp_name} (Existing)")
                
        msg = f"Targeted document: {doc.name}\nComponents created/verified: {', '.join(created_components)}"
        print(msg)
        return True
        
    except Exception as e:
        print("Script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
