import adsk.core
import adsk.fusion
import traceback

# FUSION 360 COORDINATE SYSTEM MAPPING FOR BWB-C:
# +Z = Vertical Top (upward)
# -Z = Vertical Bottom (downward)
# -X = Lateral Left (left wing spanwise)
# +X = Lateral Right (right wing spanwise)
# -Y = Longitudinal Front (towards nose, Y_nose is minimum)
# +Y = Longitudinal Back (towards tail, Y_tail/Y_tip is maximum, so Y_nose < Y_tip/Y_tail)

def get_target_document(prefix="BWB-C"):
    """
    Finds and returns an open document in Fusion 360 whose name starts with or contains the prefix.
    If found, activates it so that subsequent commands operate on it.
    """
    app = adsk.core.Application.get()
    ui = app.userInterface
    
    target_doc = None
    # Iterate through all open documents
    for doc in app.documents:
        if doc.name.startswith(prefix) or prefix in doc.name:
            target_doc = doc
            break
            
    if target_doc:
        # Activate the document to bring it to focus and make it the activeProduct
        if app.activeDocument != target_doc:
            target_doc.activate()
        return target_doc
    else:
        return None

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui  = app.userInterface
        
        # Target the document "BWB-C"
        doc = get_target_document("BWB-C")
        
        if doc:
            design = adsk.fusion.Design.cast(app.activeProduct)
            ui.messageBox(f"Successfully targeted and activated document: {doc.name}\nDesign Type: {'Parametric' if design.designType == adsk.fusion.DesignTypes.ParametricDesignType else 'Direct'}")
        else:
            ui.messageBox("Error: Could not find any open document matching 'BWB-C' in Fusion 360.")
            
    except:
        if ui:
            ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))
