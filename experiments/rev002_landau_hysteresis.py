#!/usr/bin/env python3
"""REV-002: quasi-static hysteresis in a one-variable Landau model.

Standard-library only. This is a mathematical simulation, not a physical
measurement of a real magnetic sample.
"""
import json
import math


def relax(m, h, dt=0.01, max_steps=500_000, tol=1e-11):
    """Gradient-flow relaxation for dm/dt = m - m**3 + h."""
    for step in range(max_steps):
        next_m = m + dt * (m - m**3 + h)
        if abs(next_m - m) < tol:
            return next_m, step + 1
        m = next_m
    return m, max_steps


def sweep(step_size, direction):
    if direction == "up":
        fields = []
        count = round(1.6 / step_size)
        fields = [-0.8 + i * step_size for i in range(count + 1)]
        m = -1.0
    elif direction == "down":
        count = round(1.6 / step_size)
        fields = [0.8 - i * step_size for i in range(count + 1)]
        m = 1.0
    else:
        raise ValueError("direction must be 'up' or 'down'")

    rows = []
    for h in fields:
        m, steps = relax(m, h)
        rows.append({"h": h, "m": m, "relaxation_steps": steps})

    jumps = [
        abs(rows[i + 1]["m"] - rows[i]["m"])
        for i in range(len(rows) - 1)
    ]
    index = max(range(len(jumps)), key=jumps.__getitem__)
    return {
        "direction": direction,
        "rows": rows,
        "largest_jump": {
            "h_before": rows[index]["h"],
            "h_after": rows[index + 1]["h"],
            "m_before": rows[index]["m"],
            "m_after": rows[index + 1]["m"],
            "magnitude": jumps[index],
        },
        "m_near_zero_field": min(rows, key=lambda row: abs(row["h"])),
    }


def run():
    spinodal = 2.0 / (3.0 * math.sqrt(3.0))
    step_sizes = [0.004, 0.002, 0.001, 0.0005]
    convergence = []
    detailed = None

    for step in step_sizes:
        up = sweep(step, "up")
        down = sweep(step, "down")
        convergence.append({
            "field_step": step,
            "up_jump_interval": [
                up["largest_jump"]["h_before"],
                up["largest_jump"]["h_after"],
            ],
            "down_jump_interval": [
                down["largest_jump"]["h_before"],
                down["largest_jump"]["h_after"],
            ],
            "m_at_zero_up": up["m_near_zero_field"]["m"],
            "m_at_zero_down": down["m_near_zero_field"]["m"],
        })
        if step == 0.001:
            detailed = {"up": up, "down": down}

    return {
        "experiment": "REV-002",
        "model": {
            "free_energy": "V(m;h) = -m^2/2 + m^4/4 - h*m",
            "relaxation_law": "dm/dt = -dV/dm = m - m^3 + h",
            "meaning": "m is a scalar order parameter (magnetization-like); h is an externally controlled bias.",
            "scope": "uniform mean-field Landau toy model; not a real-material prediction",
        },
        "analytic_reference": {
            "spinodal_magnitude": spinodal,
            "spinodal_m_values": [-1.0 / math.sqrt(3.0), 1.0 / math.sqrt(3.0)],
            "jump_destination_at_up_spinodal": 2.0 / math.sqrt(3.0),
            "coexistence_field": 0.0,
        },
        "convergence": convergence,
        "detailed_step_0_001": {
            "up_jump": detailed["up"]["largest_jump"],
            "down_jump": detailed["down"]["largest_jump"],
            "m_at_zero_up": detailed["up"]["m_near_zero_field"]["m"],
            "m_at_zero_down": detailed["down"]["m_near_zero_field"]["m"],
        },
        "checks": {
            "up_and_down_have_opposite_zero_field_states": (
                detailed["up"]["m_near_zero_field"]["m"] < 0
                and detailed["down"]["m_near_zero_field"]["m"] > 0
            ),
            "up_switch_near_positive_spinodal": abs(
                detailed["up"]["largest_jump"]["h_after"] - spinodal
            ) < 0.002,
            "down_switch_near_negative_spinodal": abs(
                detailed["down"]["largest_jump"]["h_after"] + spinodal
            ) < 0.002,
            "coarse_to_fine_switch_intervals_shrink": (
                convergence[-1]["field_step"] < convergence[0]["field_step"]
                and convergence[-1]["up_jump_interval"][1]
                - convergence[-1]["up_jump_interval"][0]
                <= convergence[0]["up_jump_interval"][1]
                - convergence[0]["up_jump_interval"][0] + 1e-12
            ),
        },
        "interpretation": [
            "The order parameter reverses sign as the external field is swept.",
            "The switch point depends on sweep direction: this is hysteresis.",
            "At the same field h=0, opposite states persist depending on history.",
            "The equilibrium coexistence field h=0 differs from the metastability-loss spinodal fields.",
            "Therefore a reversal boundary is not determined by the current control value alone in this model; state history matters.",
            "This demonstrates a model property, not a universal law of all reversals or direct evidence about a real sample.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))
