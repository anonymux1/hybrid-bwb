import sys
import os
import adsk.core
import adsk.fusion
import traceback

# Ensure the workspace directory is in Python's search path for imports
workspace_dir = r"F:\3D\Analyses\Hybrid BWB\scripts\fusion"
if workspace_dir not in sys.path:
    sys.path.append(workspace_dir)

if '__file__' in globals():
    script_dir = os.path.dirname(os.path.realpath(__file__))
    if script_dir not in sys.path:
        sys.path.append(script_dir)

# Import individual component modelers
import model_fuselage
import model_wings
import model_duck_tail
import model_propulsion
import model_systems

import importlib
importlib.reload(model_fuselage)
importlib.reload(model_wings)
importlib.reload(model_duck_tail)
importlib.reload(model_propulsion)
importlib.reload(model_systems)

def run(context=None):
    try:
        app = adsk.core.Application.get()
        doc = model_fuselage.get_target_document("BWB-C")
        if not doc:
            print("Error: Target document BWB-C not open.")
            return False
            
        print("==================================================")
        print("Lauching Modular CAD Generation for Hybrid BWB-C")
        print("==================================================")
        
        # 1/5 Fuselage
        print("\n[Step 1/5] Modeling Fuselage OML...")
        success = model_fuselage.run(context)
        if not success:
            print("Failed at Fuselage modeling.")
            return False
        adsk.doEvents()
        
        # 2/5 Symmetrical Wings (Left and Right)
        print("\n[Step 2/5] Modeling Symmetrical Wings (Left/Right) OML...")
        success = model_wings.run(context)
        if not success:
            print("Failed at Wings modeling.")
            return False
        adsk.doEvents()
        
        # 3/5 Duck Tail
        print("\n[Step 3/5] Modeling Duck Tail OML...")
        success = model_duck_tail.run(context)
        if not success:
            print("Failed at Duck Tail modeling.")
            return False
        adsk.doEvents()
        
        # 4/5 Propulsion
        print("\n[Step 4/5] Modeling Propulsion Systems...")
        success = model_propulsion.run(context)
        if not success:
            print("Failed at Propulsion modeling.")
            return False
        adsk.doEvents()
        
        # 5/5 Systems
        print("\n[Step 5/5] Modeling Internal Systems...")
        success = model_systems.run(context)
        if not success:
            print("Failed at Systems modeling.")
            return False
        adsk.doEvents()
        
        print("\n==================================================")
        print("SUCCESS: All BWB-C components generated modularly!")
        print("==================================================")
        return True
        
    except Exception as e:
        print("Orchestrator script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
