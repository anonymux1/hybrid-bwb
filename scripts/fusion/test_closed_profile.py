import adsk.core
import adsk.fusion
import traceback
import math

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

def generate_naca_points(m, p, t, chord, y_le, z_le, twist_deg=0.0):
    num_points = 20
    pts_upper = []
    pts_lower = []
    
    alpha = math.radians(twist_deg)
    y_ac = y_le + 0.25 * chord
    z_ac = z_le
    
    x_vals = []
    for i in range(num_points + 1):
        theta = i * math.pi / num_points
        x_vals.append(0.5 * (1.0 - math.cos(theta)))
        
    for x in x_vals:
        yt = 5.0 * t * (
            0.2969 * math.sqrt(x) - 
            0.1260 * x - 
            0.3516 * x**2 + 
            0.2843 * x**3 - 
            0.1015 * x**4
        )
        
        if p == 0.0 or m == 0.0:
            yc = 0.0
            dyc_dx = 0.0
        else:
            if x <= p:
                yc = (m / p**2) * (2.0 * p * x - x**2)
                dyc_dx = (2.0 * m / p**2) * (p - x)
            else:
                yc = (m / (1.0 - p)**2) * ((1.0 - 2.0 * p) + 2.0 * p * x - x**2)
                dyc_dx = (2.0 * m / (1.0 - p)**2) * (p - x)
                
        theta_c = math.atan(dyc_dx)
        
        x_u = x - yt * math.sin(theta_c)
        y_u = yc + yt * math.cos(theta_c)
        
        x_l = x + yt * math.sin(theta_c)
        y_l = yc - yt * math.cos(theta_c)
        
        Y_u_raw = y_le + x_u * chord
        Z_u_raw = z_le + y_u * chord
        
        Y_l_raw = y_le + x_l * chord
        Z_l_raw = z_le + y_l * chord
        
        Y_u = y_ac + (Y_u_raw - y_ac) * math.cos(alpha) - (Z_u_raw - z_ac) * math.sin(alpha)
        Z_u = z_ac + (Y_u_raw - y_ac) * math.sin(alpha) + (Z_u_raw - z_ac) * math.cos(alpha)
        
        Y_l = y_ac + (Y_l_raw - y_ac) * math.cos(alpha) - (Z_l_raw - z_ac) * math.sin(alpha)
        Z_l = z_ac + (Y_l_raw - y_ac) * math.sin(alpha) + (Z_l_raw - z_ac) * math.cos(alpha)
        
        pts_upper.append((Y_u, Z_u))
        pts_lower.append((Y_l, Z_l))
        
    return pts_upper, pts_lower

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
        clean_component(comp)
        
        # Create plane
        planes = comp.constructionPlanes
        plane_input = planes.createInput()
        offset = adsk.core.ValueInput.createByReal(-7.134)
        plane_input.setByOffset(comp.yZConstructionPlane, offset)
        kink_plane = planes.add(plane_input)
        
        sketch = comp.sketches.add(kink_plane)
        sketch.name = "Test_Airfoil_Closed"
        
        pts_upper, pts_lower = generate_naca_points(0.0, 0.0, 0.12, 8.026, 18.728, 0.0, twist_deg=0.0)
        
        # Combine points to form a single continuous loop (lower trailing edge -> LE -> upper trailing edge)
        # Reversed lower points from TE to LE, then upper points from LE+1 to TE
        combined_pts = pts_lower[::-1] + pts_upper[1:]
        
        # Add single fitted spline
        points_coll = adsk.core.ObjectCollection.create()
        for pt in combined_pts:
            points_coll.add(adsk.core.Point3D.create(pt[0], pt[1], 0.0))
            
        sketch.sketchCurves.sketchFittedSplines.add(points_coll)
        
        # Close trailing edge
        sketch.sketchCurves.sketchLines.addByTwoPoints(
            adsk.core.Point3D.create(pts_upper[-1][0], pts_upper[-1][1], 0.0),
            adsk.core.Point3D.create(pts_lower[-1][0], pts_lower[-1][1], 0.0)
        )
        
        # Check profiles
        profile_count = sketch.profiles.count
        print(f"Airfoil drawn. Closed profile count: {profile_count}")
        return profile_count > 0
        
    except Exception as e:
        print("Script failed: " + str(e))
        print(traceback.format_exc())
        return False

def clean_component(comp):
    for i in range(comp.bRepBodies.count - 1, -1, -1):
        comp.bRepBodies.item(i).deleteMe()
    for i in range(comp.sketches.count - 1, -1, -1):
        comp.sketches.item(i).deleteMe()
    for i in range(comp.constructionPlanes.count - 1, -1, -1):
        comp.constructionPlanes.item(i).deleteMe()

if __name__ == '__main__':
    run()
