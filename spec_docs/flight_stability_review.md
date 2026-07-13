# Aerodynamic Stability & Control Authority Review (Milestone D Sizing - Canted Winglet Update)

This document provides a rigorous aerodynamic and control stability review of the proposed BWB-inspired aircraft layout (Milestone D: $1,796.5\text{ kg}$ MTOW) featuring **30° canted winglets** at the tips. It details the planform properties, longitudinal (pitch) stability/control, and lateral-directional (yaw/roll) stability/control, comparing the canted winglet configuration against the baseline vertical fins.

---

## 1. Planform & Mass Properties (With 30° Canted Winglets)

Integrating the BWB planform across the span (incorporating the aggressive $45^\circ$ inboard sweep, $28^\circ$ outboard sweep, and the $30^\circ$ canted winglets at the tips) yields the following reference parameters:

*   **Wingspan ($b$):** $16.20\text{ m}$ (semi-span $b/2 = 8.10\text{ m}$, including wingtips)
*   **Reference Area ($S$):** $32.12\text{ m}^2$ (Wing Loading: $55.9\text{ kg/m}^2$ at MTOW)
*   **Mean Aerodynamic Chord ($\bar{c}$):** $2.39\text{ m}$
*   **Centroid of MAC Leading Edge ($\bar{x}_{LE}$):** $2.42\text{ m}$ (relative to root nose $X = 0$)
*   **Combined Neutral Point ($X_{np}$):** $2.92\text{ m}$ (shifted forward $4\%$ of MAC by lifting body fuselage)
*   **Design Center of Gravity ($X_{cg}$):** $2.72\text{ m}$
    *   *Static Longitudinal Stability Margin (SM):*
        $$\text{SM} = \frac{X_{np} - X_{cg}}{\bar{c}} = \frac{2.924\text{ m} - 2.718\text{ m}}{2.386\text{ m}} = \mathbf{8.65\% \text{ MAC}}$$
*   **Wingtip Coordinates:** $X_{tip} = 5.48\text{ m}$, $Y_{tip} = \pm 8.10\text{ m}$, $Z_{tip} = -0.10\text{ m}$
*   **Winglet Geometry:**
    *   *Cant Angle ($\phi$):* $30.0^\circ$ upward from the horizontal plane.
    *   *Span ($b_w$):* $1.0\text{ m}$, *Chord ($c_w$):* $0.8\text{ m}$, *Area ($A_w$):* $0.8\text{ m}^2$.

---

## 2. Winglet Cant Angle Trade Study

To justify the selection of a $30^\circ$ cant angle, the following table evaluates the trade-offs of winglet cant angles from $0^\circ$ (horizontal wing extension) to $90^\circ$ (pure vertical fin):

| Cant Angle ($\phi$) | Lift Component ($\cos\phi$) | Sideforce Component ($\sin\phi$) | Pitch Moment ($M_y$) | Yaw Moment ($N_{yaw\_side}$) | Roll Moment ($L_{roll}$) | Passive Stability ($C_{n\beta}$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0° (Horizontal)** | $100.0\%$ | $0.0\%$ | $-2,190.9\text{ N}\cdot\text{m}$ | $0.0\text{ N}\cdot\text{m}$ | $6,429.8\text{ N}\cdot\text{m}$ | $0.00000\text{ rad}^{-1}$ |
| **15°** | $96.6\%$ | $25.9\%$ | $-2,116.2\text{ N}\cdot\text{m}$ | $567.0\text{ N}\cdot\text{m}$ | $6,210.7\text{ N}\cdot\text{m}$ | $0.00227\text{ rad}^{-1}$ |
| **30° (Selected)** | **$86.6\%$** | **$50.0\%$** | **$-1,897.4\text{ N}\cdot\text{m}$** | **$1,095.4\text{ N}\cdot\text{m}$** | **$5,568.4\text{ N}\cdot\text{m}$** | **$0.00849\text{ rad}^{-1}$** |
| **45°** | $70.7\%$ | $70.7\%$ | $-1,549.2\text{ N}\cdot\text{m}$ | $1,549.2\text{ N}\cdot\text{m}$ | $4,546.5\text{ N}\cdot\text{m}$ | $0.01697\text{ rad}^{-1}$ |
| **60°** | $50.0\%$ | $86.6\%$ | $-1,095.4\text{ N}\cdot\text{m}$ | $1,897.4\text{ N}\cdot\text{m}$ | $3,214.9\text{ N}\cdot\text{m}$ | $0.02546\text{ rad}^{-1}$ |
| **75°** | $25.9\%$ | $96.6\%$ | $-567.0\text{ N}\cdot\text{m}$ | $2,116.2\text{ N}\cdot\text{m}$ | $1,664.1\text{ N}\cdot\text{m}$ | $0.03167\text{ rad}^{-1}$ |
| **90° (Vertical)** | $0.0\%$ | $100.0\%$ | $0.0\text{ N}\cdot\text{m}$ | $2,190.9\text{ N}\cdot\text{m}$ | $0.0\text{ N}\cdot\text{m}$ | $0.03395\text{ rad}^{-1}$ |

### Key Trade-Off Analysis:
1.  **Lift Generation:** At $30^\circ$ cant, the winglets preserve **$86.6\%$ of their lifting capacity** ($\cos 30^\circ$), effectively acting as wing extensions to reduce induced drag.
2.  **Longitudinal Control (Pitch):** Symmetric deflection of the winglet controls (ruddervators) generates a powerful pitching moment of **$-1,897.4\text{ N}\cdot\text{m}$**, providing excellent pitch control authority at the wingtips ($dx = 2.76\text{ m}$ aft of CG).
3.  **Passive Weathercock Stability ($C_{n\beta}$):** The $30^\circ$ cant provides a passive directional stability contribution of **$0.00849\text{ rad}^{-1}$** ($17\%$ of the target $C_{n\beta} = 0.05\text{ rad}^{-1}$). While not making the aircraft passively stable on its own, it reduces active control actuator wear.
4.  **⚠️ Roll-Yaw Coupling Risk:** Differential deflection of the winglet control surfaces generates a sideforce yaw moment of $1,095.4\text{ N}\cdot\text{m}$, but is coupled with a massive roll moment of **$5,568.4\text{ N}\cdot\text{m}$**. This makes pure sideforce-based yaw control highly problematic for decrab maneuvers during crosswind landings.

---

## 3. Selected Design: 30° Canted Winglet with Integrated Clamshell Control

To combine the benefits of the $30^\circ$ canted winglet (lift, pitch authority, weathercock stability) with decoupled yaw control, the winglets incorporate **integrated clamshell (split-flap) surfaces**.

```
                         Canted Winglet Control Modes
                         
    [Closed - Symmetric]       [Closed - Differential]         [Open - Asymmetric]
          /    \                       /    \                       / \  / \
         /      \                     /      \                     /   \/   \
        /        \                   /        \                   /          \
      [Elevon Mode]               [Aileron Mode]              [Clamshell Yaw Mode]
    (Pitch Trim/Control)         (Roll Trim/Control)          (Pure Decoupled Drag)
```

### 3.1 Pitch Control Authority & Trim Integration
*   **takeoff Thrust Pitch Coupling:** Takeoff thrust ($4,300\text{ N}$) at $z_{\text{prop}} = 0.85\text{ m}$ generates a nose-down moment $M_{\text{thrust\_TO}} = -3,655\text{ N}\cdot\text{m}$.
*   **Primary Trim:** The central Duck Tail (in propeller slipstream) trims this moment at $C_{L\_duck} = 1.116$.
*   **Auxiliary Pitch Authority:** Symmetrically deflecting the winglet clamshells (closed) upward generates auxiliary pitch-up force. With a required control force of $764.6\text{ N}$ per tip for full trim, the winglet surfaces can offload the Duck Tail, reducing overall trim drag.

### 3.2 Decoupled Yaw Control Sizing
Yaw control is achieved by opening the clamshell surface on one winglet (asymmetric drag). Because drag acts purely in the flight direction ($-X$ direction), it generates no lateral sideforce ($F_y = 0$) and zero roll-coupling.

*   **Required Restoring Moment (10° sideslip gust):** $N_{\text{sideslip}} = 5,631.8\text{ N}\cdot\text{m}$.
*   **Active EDF Yaw Moment:** $N_{\text{edf\_max}} = 480.0\text{ N}\cdot\text{m}$ (differential thrust at $y_{\text{EDF}} = 0.8\text{ m}$).
*   **Remaining Yaw Deficit:** $N_{\text{deficit}} = 5,151.8\text{ N}\cdot\text{m}$.
*   **Clamshell Drag Sizing:** Sized at the wingtips ($y_{\text{split}} = 8.1\text{ m}$):
    $$F_{\text{drag\_req}} = \frac{N_{\text{deficit}}}{y_{\text{split}}} = \frac{5,151.8\text{ N}\cdot\text{m}}{8.1\text{ m}} = \mathbf{636.0\text{ N (Drag)}}$$
    Using a split-flap drag coefficient $C_{D\_split} \approx 1.2$ at $60^\circ$ opening angle:
    $$A_{\text{clamshell\_req}} = \frac{F_{\text{drag\_req}}}{q_{\text{free}} \cdot C_{D\_split}} = \frac{636.0\text{ N}}{1,240.3\text{ Pa} \cdot 1.2} = \mathbf{0.427\text{ m}^2}$$
    The canted winglet has an area of $0.8\text{ m}^2$. Sizing the clamshell surface to occupy the aft $55\%$ chord of the winglet yields an area of **$0.44\text{ m}^2$**, which is sufficient to satisfy the $10^\circ$ crosswind landing gust requirement with decoupled yaw authority.

---

## 4. Flight Control Law Recommendations (Updated)

1.  **Direct Yaw Control (DYC) Mixer:** The FCS must map yaw commands to the clamshell drag rudders on the winglets. To yaw left, the left winglet clamshell opens. To yaw right, the right winglet clamshell opens. This creates pure, decoupled yaw moment without roll-coupling.
2.  **Symmetric Elevon Blend:** The closed clamshells will function as high-rate pitch/roll surfaces, blended with the inboard elevons and the central Duck Tail.
3.  **Active Dutch Roll Damper:** Lacking a vertical stabilizer, active yaw rate feedback will command rapid, small asymmetric deflections of the clamshell drag rudders and differential EDF thrust.
