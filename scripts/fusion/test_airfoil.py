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
        # Thickness
        yt = 5.0 * t * (
            0.2969 * math.sqrt(x) - 
            0.1260 * x - 
            0.3516 * x**2 + 
            0.2843 * x**3 - 
            0.1015 * x**4
        )
        
        # Camber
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
        
        # Upper/Lower surfaces (normalized)
        x_u = x - yt * math.sin(theta_c)
        y_u = yc + yt * math.cos(theta_c)
        
        x_l = x + yt * math.sin(theta_c)
        y_l = yc - yt * math.cos(theta_c)
        
        # Scale and shift
        Y_u_raw = y_le + x_u * chord
        Z_u_raw = z_le + y_u * chord
        
        Y_l_raw = y_le + x_l * chord
        Z_l_raw = z_le + y_l * chord
        
        # Rotate by twist about AC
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
        
        # Locate Left Wing component
        wing_occ = None
        for occ in rootComp.occurrences:
            if occ.component.name == "Left Wing":
                wing_occ = occ
                break
                
        if not wing_occ:
            print("Error: Left Wing component not found.")
            return False
            
        comp = wing_occ.component
        
        # Clean previous sketches/planes
        for s in comp.sketches:
            s.deleteMe()
        for p in comp.constructionPlanes:
            p.deleteMe()
            
        # Create YZ offset plane at X = -7.134 cm (Kink Station)
        planes = comp.constructionPlanes
        plane_input = planes.createInput()
        offset = adsk.core.ValueInput.createByReal(-7.134)
        plane_input.setByOffset(comp.yZConstructionPlane, offset)
        kink_plane = planes.add(plane_input)
        kink_plane.name = "Kink Plane"
        
        sketch = comp.sketches.add(kink_plane)
        sketch.name = "Kink Airfoil"
        
        # Generate NACA 0012 profile points at Y_le = 18.728 cm, Z_le = 0.0 cm, chord = 8.026 cm
        pts_upper, pts_lower = generate_naca_points(0.0, 0.0, 0.12, 8.026, 18.728, 0.0, twist_deg=0.0)
        
        # Draw upper spline
        upper_coll = adsk.core.ObjectCollection.create()
        for pt in pts_upper:
            upper_coll.add(adsk.core.Point3D.create(pt[0], pt[1], 0.0))
        sketch.sketchCurves.sketchFittedSplines.add(upper_coll)
        
        # Draw lower spline
        lower_coll = adsk.core.ObjectCollection.create()
        for pt in pts_lower:
            lower_coll.add(adsk.core.Point3D.create(pt[0], pt[1], 0.0))
        sketch.sketchCurves.sketchFittedSplines.add(lower_coll)
        
        # Connect trailing edge
        sketch.sketchCurves.sketchLines.addByTwoPoints(
            adsk.core.Point3D.create(pts_upper[-1][0], pts_upper[-1][1], 0.0),
            adsk.core.Point3D.create(pts_lower[-1][0], pts_lower[-1][1], 0.0)
        )
        
        print("Test airfoil drawn successfully in Left Wing component!")
        return True
        
    except Exception as e:
        print("Script failed: " + str(e))
        print(traceback.format_exc())
        return False

if __name__ == '__main__':
    run()
