"""Sideways (roll) stability of the Believer on the launch dolly.

Geometry is from the Fusion "Dolly" model (2026-12-03). Coordinates: x forward
(front axle at x = 120 mm, rear axle at x = -460 mm), h = height above ground,
lateral distances from the dolly centreline. Run with `python sideways_stability.py`;
writes `results.json` next to this file and
`docs/assets/launch-dolly/launch-dolly-sideways-stability.png`.

Checks:
  1. Combined (aircraft + dolly) CG and the static stability factor
     SSF = (lateral distance from CG to the tip axis) / (CG height), which is the
     lateral acceleration in g that lifts the inner wheels on level ground.
  2. Roll angle about the wheel line at which a wing tip touches the ground,
     and at which a propeller disc touches the ground.
  3. One-wheel bump height that rolls the dolly to the wing-tip strike angle,
     quasi-static and with a 2x dynamic overshoot allowance.
  4. Whether the aircraft can roll off the trays (CG above or below the tray
     contact).
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- dolly (Fusion)
X_FRONT, X_REAR = 120.0, -460.0          # axle stations
TRACK_F, TRACK_R = 470.0, 420.0          # wheel-centre track
H_AXLE = 110.0                           # axle and rail centreline above ground
TRAY_REAR = (-147.8, 330.2)              # tray top surface (x, h), rear edge
TRAY_FRONT = (150.0, 356.2)              # tray top surface (x, h), front edge
TRAY_Y_OUT = 140.0 + 26.0                # tray outer edge from centreline
TPU_COVER = 2.0                          # tray cover thickness

PVC_KG_PER_M = 0.33                      # DN25 PVC pressure pipe (33.4 OD), ASSUMED - weigh a sample
PETG_DENSITY = 1.27e-3                   # g/mm3
PRINT_FILL = 0.50                        # effective solid fraction of printed parts, ASSUMED
WHEEL_KG = 0.340                         # rim 131 g + tyre 185 g + 2 x 608 bearings
AXLE_KG = 0.135                          # per wheel: half an M8 threaded rod, end cap, nuts, washers, spacer (estimate)

# PVC pieces: (qty, cut length mm, centroid x, centroid h)
PVC = [
    (2, 540, -170.0, 110.0),   # A rail
    (2, 190, 120.0, 225.0),    # B front upright
    (2, 246, -222.8, 227.2),   # C diagonal
    (1, 280, 120.0, 110.0),    # D front cross member
    (1, 280, -460.0, 110.0),   # E rear cross member
    (1, 120, -460.0, 190.0),   # F tail post
]
# Printed parts: (qty, solid volume cm3, centroid x, centroid h) from the Fusion bodies
PRINTED = [
    (2, 92.3, 155.0, 343.0),   # ramp head
    (2, 415.4, -14.0, 314.0),  # wing-support tray
    (2, 85.0, 105.0, 125.0),   # Front Tee (two halves)
    (2, 72.2, -331.0, 134.0),  # Rear-Coupler (two halves)
    (2, 58.7, -440.0, 110.0),  # Rear Tee (two halves)
    (1, 65.6, -460.0, 125.0),  # Rear Rest Tee (two halves)
    (1, 63.8, -450.0, 252.0),  # tail cradle
]

# ---------------------------------------------------------------- aircraft
SEMI_SPAN = 980.0
X_LE = 147.0                  # wing root LE, 3 mm behind the ramp face
CG_AFT_OF_LE = 65.0           # 25% of a 260 mm MAC
C_TIP = 220.0                 # ASSUMED (concept model)
DIHEDRAL_DEG = 0.0            # ASSUMED; dihedral raises the tips, so 0 is conservative
ALPHA_REST = 5.0              # tray angle
PROP_R = 152.4                # 12 in
MOTOR_Y = 293.0               # motor station from the manufacturer drawing (330 in the concept model)
HUB_H = 396.0                 # propeller hub above ground at rest (Fusion prop check)

# Aircraft CG below the wing underside. Mass build-up at 4.0 kg (heights relative
# to the wing underside, mm): 6S4P Li-ion battery 1.5 kg at -105 (fuselage floor),
# wing with servos 0.9 kg at +18, motors/ESCs/props 0.55 kg at 0 (shaft about level
# with the wing underside), fuselage shell and tail 0.6 kg at -58, avionics 0.45 kg
# at -50  ->  about -50 mm. Estimate only; the cases below bracket it.
CG_BELOW_WING_CASES = {"nominal": 50.0, "high (CG at wing underside)": 0.0, "low": 100.0}


def tray_h(x):
    (x0, h0), (x1, h1) = TRAY_REAR, TRAY_FRONT
    return h0 + (h1 - h0) * (x - x0) / (x1 - x0)


def wheel_line_y(x):
    """Lateral distance of the tip axis (front-rear contact line) at station x."""
    f = (x - X_REAR) / (X_FRONT - X_REAR)
    return TRACK_R / 2 + f * (TRACK_F - TRACK_R) / 2


def dolly_mass(fill=PRINT_FILL, pvc_kg_m=PVC_KG_PER_M):
    items = []
    for q, L, x, h in PVC:
        items.append((q * L / 1000 * pvc_kg_m, x, h))
    for q, v, x, h in PRINTED:
        items.append((q * v * 1000 * PETG_DENSITY * fill / 1000, x, h))
    items.append((2 * (WHEEL_KG + AXLE_KG), X_FRONT, H_AXLE))
    items.append((2 * (WHEEL_KG + AXLE_KG), X_REAR, H_AXLE))
    m = sum(i[0] for i in items)
    x = sum(i[0] * i[1] for i in items) / m
    h = sum(i[0] * i[2] for i in items) / m
    return m, x, h


def aircraft_cg(cg_below_wing):
    x = X_LE - CG_AFT_OF_LE
    h = tray_h(x) + TPU_COVER - cg_below_wing
    return x, h


def tip_strike_angle():
    """Roll about the wheel line until the lowest wing-tip point touches the ground."""
    x_te = X_LE - C_TIP * math.cos(math.radians(ALPHA_REST))
    h_le_root = tray_h(X_LE) + TPU_COVER
    h_tip = h_le_root - C_TIP * math.sin(math.radians(ALPHA_REST)) \
        + (SEMI_SPAN - TRAY_Y_OUT) * math.tan(math.radians(DIHEDRAL_DEG))
    arm = SEMI_SPAN - wheel_line_y(x_te)
    return math.degrees(math.atan2(h_tip, arm)), h_tip, arm


def prop_strike_angle():
    arm = MOTOR_Y - wheel_line_y(X_LE + 60)
    lo, hi = 0.0, 89.0
    for _ in range(60):
        phi = (lo + hi) / 2
        r = math.radians(phi)
        h_hub = HUB_H * math.cos(r) - arm * math.sin(r)
        lo, hi = (phi, hi) if h_hub > PROP_R else (lo, phi)
    return lo


def combined(m_ac, cg_below_wing, fill=PRINT_FILL, pvc_kg_m=PVC_KG_PER_M):
    md, xd, hd = dolly_mass(fill, pvc_kg_m)
    xa, ha = aircraft_cg(cg_below_wing)
    m = md + m_ac
    x = (md * xd + m_ac * xa) / m
    h = (md * hd + m_ac * ha) / m
    y_axis = wheel_line_y(x)
    lean = math.atan((TRACK_F - TRACK_R) / 2 / (X_FRONT - X_REAR))
    d = y_axis * math.cos(lean)          # perpendicular distance to the tip axis
    ssf = d / h
    return {
        "dolly_kg": round(md, 2), "dolly_cg_x": round(xd), "dolly_cg_h": round(hd),
        "aircraft_kg": m_ac, "aircraft_cg_x": round(xa), "aircraft_cg_h": round(ha),
        "total_kg": round(m, 2), "cg_x": round(x), "cg_h": round(h),
        "front_wheel_share": round((x - X_REAR) / (X_FRONT - X_REAR), 2),
        "tip_axis_distance": round(d), "ssf_g": round(ssf, 2),
        "tip_over_angle_deg": round(math.degrees(math.atan(ssf)), 1),
    }


def main():
    strike, h_tip, arm = tip_strike_angle()
    prop = prop_strike_angle()
    cases = {}
    for m_ac in (4.0, 5.5):
        for name, c in CG_BELOW_WING_CASES.items():
            cases[f"{m_ac} kg, {name}"] = combined(m_ac, c)
    # dolly mass bounds
    bounds = {
        "light (fill 0.35, PVC 0.25 kg/m)": dolly_mass(0.35, 0.25),
        "heavy (fill 0.70, PVC 0.40 kg/m)": dolly_mass(0.70, 0.40),
    }
    worst = min(min(combined(m, c, f, k)["ssf_g"] for m in (4.0, 5.5)
                    for c in CG_BELOW_WING_CASES.values())
                for f, k in ((0.35, 0.25), (0.70, 0.40), (PRINT_FILL, PVC_KG_PER_M)))
    bump = {}
    for label, track in (("rear wheel", TRACK_R), ("front wheel", TRACK_F)):
        bump[label] = {
            "bump_for_tip_strike_static_mm": round(track * math.tan(math.radians(strike))),
            "bump_for_tip_strike_2x_dynamic_mm": round(track * math.tan(math.radians(strike / 2))),
            "roll_deg_per_25mm": round(math.degrees(math.atan(25 / track)), 1),
            "roll_deg_per_50mm": round(math.degrees(math.atan(50 / track)), 1),
        }
    ac_cg_vs_tray = {k: round(-c + TPU_COVER, 0) for k, c in CG_BELOW_WING_CASES.items()}
    res = {
        "wing_tip_strike_roll_deg": round(strike, 1),
        "wing_tip_lowest_point_h": round(h_tip),
        "wing_tip_arm_from_wheel_line": round(arm),
        "prop_disc_strike_roll_deg": round(prop, 1),
        "cases": cases,
        "dolly_mass_bounds_kg": {k: round(v[0], 2) for k, v in bounds.items()},
        "worst_ssf_g_over_all_bounds": worst,
        "one_wheel_bump": bump,
        "aircraft_cg_above_tray_contact_mm": ac_cg_vs_tray,
    }
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))
    return res


def plot(res):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Arc, Polygon

    for fam in ("Segoe UI", "DejaVu Sans"):
        try:
            matplotlib.font_manager.findfont(fam, fallback_to_default=False)
            plt.rcParams["font.family"] = fam
            break
        except Exception:
            pass
    ink, navy, orange, grey, light = "#1f2937", "#1f3a5f", "#d9731a", "#9ca3af", "#e5e7eb"
    nom = res["cases"]["4.0 kg, nominal"]
    fig, ax = plt.subplots(figsize=(13, 4.9), dpi=160)

    xa, ha = aircraft_cg(CG_BELOW_WING_CASES["nominal"])
    h_wing = tray_h(xa) + TPU_COVER
    belly = h_wing - 150
    # ground
    ax.plot([-1150, 1150], [0, 0], color=ink, lw=1.4)
    ax.fill_between([-1150, 1150], [-25, -25], [0, 0], color=light, lw=0)
    # rear wheels (behind, dashed) and front wheels
    for s in (-1, 1):
        ax.add_patch(Rectangle((s * TRACK_R / 2 - 20, 0), 40, 220, fill=False, ec=grey, lw=1, ls="--"))
        ax.add_patch(FancyBboxPatch((s * TRACK_F / 2 - 20, 2), 40, 216, boxstyle="round,pad=0,rounding_size=12",
                                    fc="#374151", ec=ink, lw=1))
        # rail, upright, tray
        ax.add_patch(Circle((s * 140, H_AXLE), 16.7, fc="#f3f4f6", ec=ink, lw=1))
        ax.add_patch(Rectangle((s * 140 - 16.7, H_AXLE + 20), 33.4, h_wing - H_AXLE - 40, fc="#f3f4f6", ec=ink, lw=1))
        ax.add_patch(Rectangle((s * 140 - 26, h_wing - 22), 52, 20, fc="#e7a15f", ec=ink, lw=1))
        # propeller disc
        ax.add_patch(Circle((s * MOTOR_Y, HUB_H), PROP_R, fill=False, ec=grey, lw=0.9, ls=(0, (4, 3))))
    ax.plot([-140, 140], [H_AXLE, H_AXLE], color=ink, lw=1)
    # aircraft: fuselage and wing silhouette
    ax.add_patch(FancyBboxPatch((-80, belly), 160, 185, boxstyle="round,pad=0,rounding_size=30",
                                fc="#dbe4f0", ec=navy, lw=1.2))
    tip_h = res["wing_tip_lowest_point_h"]
    wing = [(-SEMI_SPAN, tip_h), (-80, h_wing - 20), (80, h_wing - 20), (SEMI_SPAN, tip_h),
            (SEMI_SPAN, tip_h + 30), (80, h_wing + 36), (-80, h_wing + 36), (-SEMI_SPAN, tip_h + 30)]
    ax.add_patch(Polygon(wing, closed=True, fc="#dbe4f0", ec=navy, lw=1.2))

    def cg(x, h, label, h_lab, col):
        ax.add_patch(Circle((x, h), 13, fc="white", ec=col, lw=1.4, zorder=5))
        ax.add_patch(Polygon([(x, h), (x + 13, h), (x, h + 13)], fc=col, ec=col, zorder=6))
        ax.add_patch(Polygon([(x, h), (x - 13, h), (x, h - 13)], fc=col, ec=col, zorder=6))
        ax.plot([-300, -14], [h_lab, h], color=col, lw=0.7, alpha=0.8, zorder=4)
        ax.text(-310, h_lab, label, va="center", ha="right", fontsize=9.5, color=col)

    cg(0, nom["aircraft_cg_h"], f"Aircraft CG, about {nom['aircraft_cg_h']} mm", 215, navy)
    cg(0, nom["cg_h"], f"Combined CG, {nom['cg_h']} mm", 165, orange)
    cg(0, nom["dolly_cg_h"], f"Dolly CG, {nom['dolly_cg_h']} mm", 115, ink)

    # tip axis contact and the two angle lines
    yc = nom["tip_axis_distance"]
    ax.plot([yc], [0], marker="^", ms=9, color=orange, zorder=6)
    ax.plot([yc, 0], [0, nom["cg_h"]], color=orange, lw=1.4)
    ax.plot([yc, SEMI_SPAN], [0, tip_h], color=navy, lw=1.4, ls=(0, (6, 3)))
    a_tip = math.degrees(math.atan2(nom["cg_h"], -yc))
    ax.add_patch(Arc((yc, 0), 170, 170, theta1=90, theta2=a_tip, color=orange, lw=1.2))
    ax.plot([yc, yc], [0, 120], color=orange, lw=0.8, ls=":")
    ax.text(yc - 62, 92, f"{nom['tip_over_angle_deg']:.0f}°", ha="right", fontsize=10, color=orange, weight="bold")
    ax.add_patch(Arc((yc, 0), 420, 420, theta1=0, theta2=res["wing_tip_strike_roll_deg"], color=navy, lw=1.2))
    ax.text(yc + 225, 35, f"{res['wing_tip_strike_roll_deg']:.0f}°", fontsize=10, color=navy, weight="bold")

    ax.text(-1130, 640, "Believer on the launch dolly - sideways stability", fontsize=15, weight="bold", color=ink)
    ax.text(-1130, 600, "Front view at the combined-CG station, 4.0 kg aircraft, nominal CG estimate. Dimensions in mm above ground.",
            fontsize=9.5, color="#4b5563")
    notes = [
        (orange, f"Tip-over about the wheel line: {nom['tip_over_angle_deg']:.0f}° of roll, or {nom['ssf_g']:.2f} g sideways"
                 f" ({res['worst_ssf_g_over_all_bounds']:.2f} g worst case)"),
        (navy, f"Wing tip touches the ground at {res['wing_tip_strike_roll_deg']:.0f}° of roll about the wheel line"),
        (grey, f"Propeller disc touches at {res['prop_disc_strike_roll_deg']:.0f}°"),
    ]
    for i, (c, t) in enumerate(notes):
        ax.plot([-1120], [-70 - i * 38], marker="s", ms=8, color=c)
        ax.text(-1090, -70 - i * 38, t, va="center", fontsize=10, color=ink)
    ax.text(yc + 30, -12, f"Tip axis, {yc} mm from centreline", fontsize=8.5, color=orange, va="top")
    ax.text(TRACK_R / 2 + 60, 205, "rear wheel (dashed, behind)", fontsize=8, color=grey, ha="left", va="bottom")

    ax.set_xlim(-1150, 1150)
    ax.set_ylim(-160, 670)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout()
    out = os.path.normpath(os.path.join(HERE, "..", "..", "..", "assets", "launch-dolly", "launch-dolly-sideways-stability.png"))
    fig.savefig(out, facecolor="white", bbox_inches="tight", pad_inches=0.15)
    print("wrote", out)


if __name__ == "__main__":
    plot(main())
