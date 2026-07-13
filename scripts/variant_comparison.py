import math

def run_comparison():
    # Constants
    g = 9.81
    rho = 1.225
    S_ref = 32.12
    V_cruise = 61.1 # m/s
    range_speed = 220.0 # km/h
    BSFC = 0.210 # kg/kWh
    fuel_capacity = 450.0 # kg
    payload = 400.0 # kg
    
    # -------------------------------------------------------------------------
    # 1. BASELINE: No EDF, No YASA, No Battery
    # -------------------------------------------------------------------------
    OEW_base = 780.9
    MTOW_base = OEW_base + payload + fuel_capacity # 1630.9
    CL_max_base = 1.3
    T_avg_TO_base = 3200.0 # N (ICE only)
    L_D_base = 19.4
    eta_base = 0.82
    
    # Takeoff
    W_base = MTOW_base * g
    V_stall_base = ((2 * W_base) / (rho * S_ref * CL_max_base))**0.5
    V_TO_base = 1.1 * V_stall_base
    S_TO_base = (1.44 * W_base**2) / (g * rho * S_ref * CL_max_base * T_avg_TO_base)
    
    # Landing (assuming OEW + 10% fuel + payload)
    W_land_base = (OEW_base + 0.1 * fuel_capacity + payload) * g
    V_land_base = 1.1 * ((2 * W_land_base) / (rho * S_ref * CL_max_base))**0.5
    S_land_base = (1.21 * W_land_base) / (g * rho * S_ref * CL_max_base * 0.35)
    
    # Cruise
    T_cruise_base = W_base / L_D_base
    P_shaft_base = (T_cruise_base * V_cruise) / (1000.0 * eta_base)
    fuel_flow_base = P_shaft_base * BSFC
    range_base = (fuel_capacity / fuel_flow_base) * range_speed
    
    # -------------------------------------------------------------------------
    # 2. VARIANT B: Yokeless YASA Motor & Battery, No EDFs
    # -------------------------------------------------------------------------
    OEW_var_b = 780.9 + 125.6 # +125.6 kg (Axial flux motor, battery, cables)
    MTOW_var_b = OEW_var_b + payload + fuel_capacity # 1706.5
    CL_max_var_b = 1.3 # No blown flaps without EDFs
    T_avg_TO_var_b = 4100.0 # N (ICE + YASA boost on pusher prop)
    L_D_var_b = 19.4
    eta_var_b = 0.82
    
    # Takeoff
    W_var_b = MTOW_var_b * g
    V_stall_var_b = ((2 * W_var_b) / (rho * S_ref * CL_max_var_b))**0.5
    V_TO_var_b = 1.1 * V_stall_var_b
    S_TO_var_b = (1.44 * W_var_b**2) / (g * rho * S_ref * CL_max_var_b * T_avg_TO_var_b)
    
    # Landing
    W_land_var_b = (OEW_var_b + 0.1 * fuel_capacity + payload) * g
    V_land_var_b = 1.1 * ((2 * W_land_var_b) / (rho * S_ref * CL_max_var_b))**0.5
    S_land_var_b = (1.21 * W_land_var_b) / (g * rho * S_ref * CL_max_var_b * 0.35)
    
    # Cruise
    T_cruise_var_b = W_var_b / L_D_var_b
    P_shaft_var_b = (T_cruise_var_b * V_cruise) / (1000.0 * 0.86) # eta = 0.86 due to reduced RPM cruise
    fuel_flow_var_b = P_shaft_var_b * BSFC
    range_var_b = (fuel_capacity / fuel_flow_var_b) * range_speed
    
    # -------------------------------------------------------------------------
    # 3. VARIANT C: YASA Motor, Battery, and Distributed EDFs (Full HDEP)
    # -------------------------------------------------------------------------
    OEW_var_c = 946.5
    MTOW_var_c = 1796.5
    CL_max_var_c = 2.2 # Blown flaps active
    T_avg_TO_var_c = 4600.0 # ICE + YASA + EDFs
    L_D_var_c = 21.34 # With 10% BLI benefit
    
    # Takeoff
    W_var_c = MTOW_var_c * g
    V_stall_var_c = ((2 * W_var_c) / (rho * S_ref * CL_max_var_c))**0.5
    V_TO_var_c = 1.1 * V_stall_var_c
    S_TO_var_c = (1.44 * W_var_c**2) / (g * rho * S_ref * CL_max_var_c * T_avg_TO_var_c)
    
    # Landing (Assuming Blown Flaps can be run at landing, CL_max = 2.0)
    CL_max_land_var_c = 2.0
    W_land_var_c = (OEW_var_c + 0.1 * fuel_capacity + payload) * g
    V_land_var_c = 1.1 * ((2 * W_land_var_c) / (rho * S_ref * CL_max_land_var_c))**0.5
    S_land_var_c = (1.21 * W_land_var_c) / (g * rho * S_ref * CL_max_land_var_c * 0.35)
    
    # Cruise (weighted efficiency with eta_prop = 0.86)
    T_cruise_var_c = W_var_c / L_D_var_c
    T_direct_c = 0.75 * T_cruise_var_c
    T_edf_c = 0.25 * T_cruise_var_c
    P_prop_direct_c = (T_direct_c * V_cruise) / 1000.0
    P_prop_edf_c = (T_edf_c * V_cruise) / 1000.0
    P_shaft_direct_c = P_prop_direct_c / 0.86 # eta_prop = 0.86 due to reduced RPM cruise
    P_shaft_edf_c = P_prop_edf_c / 0.586 # electrical path efficiency
    P_shaft_var_c = P_shaft_direct_c + P_shaft_edf_c
    fuel_flow_var_c = P_shaft_var_c * BSFC
    range_var_c = (fuel_capacity / fuel_flow_var_c) * range_speed
    
    # -------------------------------------------------------------------------
    # Helper for percentage delta
    # -------------------------------------------------------------------------
    def pct_change(new_val, base_val):
        return (new_val - base_val) / base_val * 100.0
        
    print("=== Configuration Sizing Comparison (Milestone D) ===")
    print(f"| Parameter | Baseline (Pure ICE) | Variant B (Hybrid Prop) | Variant C (HDEP Blown Flaps) |")
    print(f"| :--- | :---: | :---: | :---: |")
    print(f"| **OEW** | {OEW_base:.1f} kg | {OEW_var_b:.1f} kg ({pct_change(OEW_var_b, OEW_base):+.1f}%) | {OEW_var_c:.1f} kg ({pct_change(OEW_var_c, OEW_base):+.1f}%) |")
    print(f"| **MTOW** | {MTOW_base:.1f} kg | {MTOW_var_b:.1f} kg ({pct_change(MTOW_var_b, MTOW_base):+.1f}%) | {MTOW_var_c:.1f} kg ({pct_change(MTOW_var_c, MTOW_base):+.1f}%) |")
    print(f"| **Takeoff CL_max** | {CL_max_base:.2f} | {CL_max_var_b:.2f} (0.0%) | {CL_max_var_c:.2f} (+69.2%) |")
    print(f"| **Takeoff Speed** | {V_TO_base * 3.6:.1f} km/h | {V_TO_var_b * 3.6:.1f} km/h ({pct_change(V_TO_var_b, V_TO_base):+.1f}%) | {V_TO_var_c * 3.6:.1f} km/h ({pct_change(V_TO_var_c, V_TO_base):-.1f}%) |")
    print(f"| **Takeoff Ground Roll** | {S_TO_base:.1f} m | {S_TO_var_b:.1f} m ({pct_change(S_TO_var_b, S_TO_base):+.1f}%) | {S_TO_var_c:.1f} m ({pct_change(S_TO_var_c, S_TO_base):-.1f}%) |")
    print(f"| **Landing Speed** | {V_land_base * 3.6:.1f} km/h | {V_land_var_b * 3.6:.1f} km/h ({pct_change(V_land_var_b, V_land_base):+.1f}%) | {V_land_var_c * 3.6:.1f} km/h ({pct_change(V_land_var_c, V_land_base):-.1f}%) |")
    print(f"| **Landing Ground Roll** | {S_land_base:.1f} m | {S_land_var_b:.1f} m ({pct_change(S_land_var_b, S_land_base):+.1f}%) | {S_land_var_c:.1f} m ({pct_change(S_land_var_c, S_land_base):-.1f}%) |")
    print(f"| **Cruise Fuel Flow** | {fuel_flow_base:.2f} kg/h | {fuel_flow_var_b:.2f} kg/h ({pct_change(fuel_flow_var_b, fuel_flow_base):+.1f}%) | {fuel_flow_var_c:.2f} kg/h ({pct_change(fuel_flow_var_c, fuel_flow_base):+.1f}%) |")
    print(f"| **Cruise Range** | {range_base:.1f} km | {range_var_b:.1f} km ({pct_change(range_var_b, range_base):-.1f}%) | {range_var_c:.1f} km ({pct_change(range_var_c, range_base):-.1f}%) |")

if __name__ == "__main__":
    run_comparison()
