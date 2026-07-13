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

def clean_component(comp):
    # Delete lofts
    lofts = comp.features.loftFeatures
    for i in range(lofts.count - 1, -1, -1):
        try:
            lofts.item(i).deleteMe()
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
            comp.constructionPlanes.item(i).deleteMe()
        except:
            pass

def run(context=None):
    try:
        doc = get_target_document("BWB-C")
        if not doc:
            return False
        design = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        rootComp = design.rootComponent
        components = {occ.component.name: occ.component for occ in rootComp.occurrences}
        if "Duck Tail" in components:
            print("Cleaning separate Duck Tail component (now unified inside Wing component)...")
            clean_component(components["Duck Tail"])
        return True
    except Exception as e:
        print("Duck Tail clean script failed: " + str(e))
        return False

if __name__ == '__main__':
    run()
