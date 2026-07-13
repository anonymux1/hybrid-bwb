import sys
import os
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
            print(f"Activating document tab: {target_doc.name}")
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
            
        design = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
        if not design:
            print("Error: Could not retrieve Design product.")
            return False
            
        rootComp = design.rootComponent
        
        # Find components
        components = {occ.component.name: occ.component for occ in rootComp.occurrences}
        if "Fuselage" not in components or "Left Wing" not in components:
            print("Error: Fuselage or Left Wing component not found.")
            return False
            
        fuse_comp = components["Fuselage"]
        l_wing_comp = components["Left Wing"]
        
        # Find bodies
        fuse_body = None
        for body in fuse_comp.bRepBodies:
            if body.name == "Fuselage_OML":
                fuse_body = body
                break
                
        wing_body = None
        for body in l_wing_comp.bRepBodies:
            if body.name == "Unified_Wing_Half":
                wing_body = body
                break
                
        if not fuse_body:
            print("Error: Fuselage_OML body not found.")
            return False
        if not wing_body:
            print("Error: Unified_Wing_Half body not found.")
            return False
            
        # Create temporary occurrence/component
        print("Creating temporary component for combined OML export...")
        occurrences = rootComp.occurrences
        newOcc = occurrences.addNewComponent(adsk.core.Matrix3D.create())
        tempComp = newOcc.component
        tempComp.name = "Temp_OML_Export"
        
        # Copy bodies to temporary component
        print("Copying OML bodies to temporary component...")
        fuse_body.copyToComponent(newOcc)
        wing_body.copyToComponent(newOcc)
        
        # Define export path
        export_path = r"F:\3D\Analyses\Hybrid BWB\Openfoam\constant\triSurface\aircraft.stl"
        # Ensure directory exists
        os.makedirs(os.path.dirname(export_path), exist_ok=True)
        
        # Export as STL
        print(f"Exporting combined OML STL to {export_path}...")
        exportMgr = design.exportManager
        stlOptions = exportMgr.createSTLExportOptions(tempComp, export_path)
        stlOptions.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
        stlOptions.isBinaryFormat = True
        
        success = exportMgr.execute(stlOptions)
        if success:
            print("Combined OML STL exported successfully!")
        else:
            print("Failed to export STL.")
            
        # Delete temporary occurrence
        print("Cleaning up temporary component...")
        newOcc.deleteMe()
        adsk.doEvents()
        
        print("Export process finished successfully!")
        return True
        
    except Exception as e:
        print("Export script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
