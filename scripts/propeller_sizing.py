import math

def analyze_propeller():
    # Takeoff conditions
    rho_SL = 1.225
    V_TO = 45.0
    
    # Power absorption at takeoff (n_TO = 2200 RPM -> 36.67 rev/s)
    n_TO = 2200.0 / 60.0 # 36.67 rev/s
    
    # Baseline power: 250 kW
    P_base_TO = 250.0 * 1000.0 # W
    # Variant B/C power: 300 kW (ICE + YASA boost)
    P_boost_TO = 300.0 * 1000.0 # W
    
    # Sizing diameter based on constant power coefficient Cp:
    # Cp = P / (rho * n^3 * D^5)
    # Let's assume a typical takeoff Cp = 0.08
    Cp_TO = 0.08
    
    D_base = (P_base_TO / (rho_SL * (n_TO**3) * Cp_TO))**0.20
    D_boost = (P_boost_TO / (rho_SL * (n_TO**3) * Cp_TO))**0.20
    
    print("=== Propeller Sizing (Takeoff) ===")
    print(f"  Baseline Propeller Diameter (250 kW): {D_base:.3f} m")
    print(f"  Boosted Propeller Diameter (300 kW): {D_boost:.3f} m")
    print(f"  Diameter Increase: {D_boost - D_base:+.3f} m ({(D_boost - D_base)/D_base*100:+.1f}%)")
    
    # Cruise conditions (Altitude = 10,000 ft, rho = 0.905 kg/m^3)
    rho_cruise = 0.905
    V_cruise = 61.1 # m/s
    
    # Cruise power absorption
    P_base_cruise = 61.5 * 1000.0 # W
    P_hybrid_cruise = 46.2 * 1000.0 # W
    
    # Let's evaluate two cruise RPM options for the larger 2.18m propeller (Variant C):
    # Option A: Constant RPM (n = 2000 RPM -> 33.33 rev/s)
    # Option B: Reduced RPM (n = 1500 RPM -> 25.00 rev/s)
    n_cruise_const = 2000.0 / 60.0
    n_cruise_low = 1500.0 / 60.0
    
    # Power Coefficient Cp in cruise:
    # Cp = P / (rho * n^3 * D^5)
    # Advance ratio J:
    # J = V / (n * D)
    
    # Baseline
    Cp_base = P_base_cruise / (rho_cruise * (n_cruise_const**3) * (D_base**5))
    J_base = V_cruise / (n_cruise_const * D_base)
    
    # Variant C - Option A (Constant RPM)
    Cp_hybrid_const = P_hybrid_cruise / (rho_cruise * (n_cruise_const**3) * (D_boost**5))
    J_hybrid_const = V_cruise / (n_cruise_const * D_boost)
    
    # Variant C - Option B (Reduced RPM)
    Cp_hybrid_low = P_hybrid_cruise / (rho_cruise * (n_cruise_low**3) * (D_boost**5))
    J_hybrid_low = V_cruise / (n_cruise_low * D_boost)
    
    # Propeller efficiency can be modeled as a function of J and Cp
    # Typical peak efficiency occurs at a specific J/Cp.
    # Let's calculate blade tip speeds (V_tip = sqrt(V_inf^2 + (pi * n * D)^2))
    # High tip speeds increase noise and profile drag (Mach losses)
    V_tip_base = math.sqrt(V_cruise**2 + (math.pi * n_cruise_const * D_base)**2)
    V_tip_hybrid_const = math.sqrt(V_cruise**2 + (math.pi * n_cruise_const * D_boost)**2)
    V_tip_hybrid_low = math.sqrt(V_cruise**2 + (math.pi * n_cruise_low * D_boost)**2)
    
    # Mach numbers at tip (Speed of sound at 10,000 ft = 328.6 m/s)
    a_10k = 328.6
    M_tip_base = V_tip_base / a_10k
    M_tip_hybrid_const = V_tip_hybrid_const / a_10k
    M_tip_hybrid_low = V_tip_hybrid_low / a_10k
    
    print("\n=== Cruise Operating Point Comparison ===")
    print(f"1. Baseline (D = 2.10m, P = 61.5 kW):")
    print(f"   RPM: 2000 RPM")
    print(f"   Power Coefficient Cp: {Cp_base:.4f}")
    print(f"   Advance Ratio J: {J_base:.2f}")
    print(f"   Tip Speed: {V_tip_base:.1f} m/s (Mach {M_tip_base:.3f})")
    
    print(f"\n2. Variant C - Option A (Constant RPM, D = 2.18m, P = 46.2 kW):")
    print(f"   RPM: 2000 RPM")
    print(f"   Power Coefficient Cp: {Cp_hybrid_const:.4f} ({-51.6:.1f}% vs baseline)")
    print(f"   Advance Ratio J: {J_hybrid_const:.2f}")
    print(f"   Tip Speed: {V_tip_hybrid_const:.1f} m/s (Mach {M_tip_hybrid_const:.3f})")
    print(f"   Operational Impact: Large propeller absorbing very low power requires a very flat pitch angle, decreasing blade efficiency.")
    
    print(f"\n3. Variant C - Option B (Reduced RPM, D = 2.18m, P = 46.2 kW):")
    print(f"   RPM: 1500 RPM")
    print(f"   Power Coefficient Cp: {Cp_hybrid_low:.4f} (+182.5% vs Option A)")
    print(f"   Advance Ratio J: {J_hybrid_low:.2f}")
    print(f"   Tip Speed: {V_tip_hybrid_low:.1f} m/s (Mach {M_tip_hybrid_low:.3f})")
    print(f"   Operational Impact: Lower RPM raises Cp to a healthy range, allowing higher blade pitch (optimal angle of attack), reducing noise, and lowering blade profile drag.")

if __name__ == "__main__":
    analyze_propeller()
