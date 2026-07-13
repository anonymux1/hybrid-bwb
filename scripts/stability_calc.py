import math

def calculate_planform_properties():
    # Planform definition: 2 panels (inboard and outboard)
    # y ranges:
    # Inboard panel: y = 0 to y = 2.3
    # Outboard panel: y = 2.3 to y = 8.1
    
    # Chord at root: c_root = 4.2
    # Chord at kink: c_kink = 2.2
    # Chord at tip: c_tip = 0.8
    
    # LE coordinates:
    # x_LE_root = 0
    # x_LE_kink = 2.3 * tan(45 deg) = 2.3
    # x_LE_tip = 2.3 + (8.1 - 2.3) * tan(28 deg) = 2.3 + 5.8 * tan(28 deg)
    tan_45 = math.tan(math.radians(45))
    tan_28 = math.tan(math.radians(28))
    
    y0 = 0.0
    y1 = 2.3
    y2 = 8.1
    
    c0 = 4.2
    c1 = 2.2
    c2 = 0.8
    
    x_le0 = 0.0
    x_le1 = x_le0 + (y1 - y0) * tan_45
    x_le2 = x_le1 + (y2 - y1) * tan_28
    
    # We integrate along the span to find Area (S), MAC (c_bar), and x_le_bar
    dy = 0.001
    y_steps = int(y2 / dy)
    
    S_half = 0.0
    c_bar_integral = 0.0
    x_le_bar_integral = 0.0
    
    for i in range(y_steps):
        y = i * dy + dy/2
        # Interpolate chord c(y) and x_le(y)
        if y <= y1:
            t = (y - y0) / (y1 - y0)
            c = c0 + t * (c1 - c0)
            x_le = x_le0 + t * (x_le1 - x_le0)
        else:
            t = (y - y1) / (y2 - y1)
            c = c1 + t * (c2 - c1)
            x_le = x_le1 + t * (x_le2 - x_le1)
            
        S_half += c * dy
        c_bar_integral += (c**2) * dy
        x_le_bar_integral += x_le * c * dy
        
    S = 2 * S_half
    c_bar = c_bar_integral / S_half
    x_le_bar = x_le_bar_integral / S_half
    
    X_ac_wing = x_le_bar + 0.25 * c_bar
    X_np = X_ac_wing - 0.04 * c_bar
    
    return {
        "S": S,
        "c_bar": c_bar,
        "x_le_bar": x_le_bar,
        "X_ac_wing": X_ac_wing,
        "X_np": X_np,
        "x_le1": x_le1,
        "x_le2": x_le2
    }

def analyze_stability_and_control(props):
    MTOW = 1796.5 # kg
    g = 9.81
    W = MTOW * g
    S = props["S"]
    c_bar = props["c_bar"]
    X_np = props["X_np"]
    
    SM = 0.0865
    X_cg = X_np - SM * c_bar
    
    z_prop = 0.85
    T_TO = 4300.0
    M_thrust_TO = -T_TO * z_prop
    
    x_duck = 2.2
    A_duck = 0.6
    
    V_TO = 45.0
    rho = 1.225
    q_free = 0.5 * rho * (V_TO**2)
    
    D_prop = 2.1
    A_prop = math.pi * (D_prop / 2)**2
    V_slip_TO = math.sqrt(V_TO**2 + (2 * T_TO) / (rho * A_prop))
    q_slip_TO = 0.5 * rho * (V_slip_TO**2)
    
    F_duck_req_TO = -M_thrust_TO / x_duck
    CL_duck_req_TO = F_duck_req_TO / (q_slip_TO * A_duck)
    
    V_cruise = 61.1
    T_cruise = W / 19.4
    V_slip_cruise = math.sqrt(V_cruise**2 + (2 * T_cruise) / (rho * A_prop))
    q_free_cruise = 0.5 * rho * (V_cruise**2)
    q_slip_cruise = 0.5 * rho * (V_slip_cruise**2)
    
    M_thrust_cruise = -T_cruise * z_prop
    F_duck_req_cruise = -M_thrust_cruise / x_duck
    CL_duck_req_cruise = F_duck_req_cruise / (q_slip_cruise * A_duck)
    
    I_yy = 0.12 * MTOW * (c_bar**2)
    M_flare_req = I_yy * 0.15
    
    F_duck_req_flare = M_flare_req / x_duck
    CL_duck_req_flare = F_duck_req_flare / (q_free * A_duck)
    
    M_total_TO_flare = -M_thrust_TO + M_flare_req
    F_duck_req_TO_flare = M_total_TO_flare / x_duck
    CL_duck_req_TO_flare = F_duck_req_TO_flare / (q_slip_TO * A_duck)
    
    beta_deg = 10.0
    beta_rad = math.radians(beta_deg)
    b = 16.2
    N_sideslip_b = 0.05 * beta_rad * q_free * S * b
    
    y_edf = 0.8
    N_edf_max = 600.0 * y_edf
    
    yaw_deficit = N_sideslip_b - N_edf_max
    
    y_split = 7.0
    N_split_req = yaw_deficit
    F_split_drag_req = N_split_req / y_split
    
    return {
        "W": W,
        "X_cg": X_cg,
        "M_thrust_TO": M_thrust_TO,
        "V_slip_TO": V_slip_TO,
        "q_free": q_free,
        "q_slip_TO": q_slip_TO,
        "F_duck_req_TO": F_duck_req_TO,
        "CL_duck_req_TO": CL_duck_req_TO,
        "T_cruise": T_cruise,
        "V_slip_cruise": V_slip_cruise,
        "q_free_cruise": q_free_cruise,
        "q_slip_cruise": q_slip_cruise,
        "M_thrust_cruise": M_thrust_cruise,
        "F_duck_req_cruise": F_duck_req_cruise,
        "CL_duck_req_cruise": CL_duck_req_cruise,
        "I_yy": I_yy,
        "M_flare_req": M_flare_req,
        "F_duck_req_flare": F_duck_req_flare,
        "CL_duck_req_flare": CL_duck_req_flare,
        "M_total_TO_flare": M_total_TO_flare,
        "F_duck_req_TO_flare": F_duck_req_TO_flare,
        "CL_duck_req_TO_flare": CL_duck_req_TO_flare,
        "N_sideslip_b": N_sideslip_b,
        "N_edf_max": N_edf_max,
        "yaw_deficit": yaw_deficit,
        "y_split": y_split,
        "F_split_drag_req": F_split_drag_req
    }

if __name__ == "__main__":
    props = calculate_planform_properties()
    print("=== Planform Properties ===")
    for k, v in props.items():
        print(f"  {k}: {v:.4f}")
        
    analysis = analyze_stability_and_control(props)
    print("\n=== Aerodynamic Stability & Control Analysis (Milestone D) ===")
    for k, v in analysis.items():
        print(f"  {k}: {v:.4f}")
