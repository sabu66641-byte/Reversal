#!/usr/bin/env python3
"""REV-003: continuous tetrahedral deformation and handedness inversion.
Standard-library only; geometric model, not molecular dynamics or empirical chemistry.
"""
import json
import math


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def signed_tetra_volume(points):
    if len(points) != 4:
        raise ValueError("exactly four labeled points are required")
    a, b, c = sub(points[1], points[0]), sub(points[2], points[0]), sub(points[3], points[0])
    return dot(a, cross(b, c)) / 6.0


def tetrahedron(height):
    return (
        (0.0, 0.0, 0.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.25, 0.25, float(height)),
    )


def transform(points, matrix, shift):
    return [
        tuple(sum(matrix[i][j] * p[j] for j in range(3)) + shift[i] for i in range(3))
        for p in points
    ]


def classify(value, tolerance=1e-12):
    if value > tolerance:
        return "right-handed"
    if value < -tolerance:
        return "left-handed"
    return "degenerate/planar"


def run():
    samples = []
    count = 201
    for index in range(count):
        t = index / (count - 1)
        z = 1.0 - 2.0 * t
        chi = signed_tetra_volume(tetrahedron(z))
        samples.append({"t": t, "z": z, "chi": chi, "property": classify(chi)})

    transitions = [
        {"from": a["property"], "to": b["property"], "interval": [a["t"], b["t"]]}
        for a, b in zip(samples, samples[1:])
        if a["property"] != b["property"]
    ]

    start = tetrahedron(1.0)
    chi0 = signed_tetra_volume(start)
    rotation = ((0.0, -1.0, 0.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0))
    reflection = ((-1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
    chi_rot = signed_tetra_volume(transform(start, rotation, (7.0, -2.0, 3.0)))
    chi_reflect = signed_tetra_volume(transform(start, reflection, (0.0, 0.0, 0.0)))
    swapped = (start[0], start[2], start[1], start[3])
    chi_swapped = signed_tetra_volume(swapped)

    checks = {
        "opposite_endpoint_handedness": chi0 * signed_tetra_volume(tetrahedron(-1.0)) < 0.0,
        "one_degenerate_middle_sample": sum(x["property"] == "degenerate/planar" for x in samples) == 1,
        "two_transition_edges_around_degenerate_state": len(transitions) == 2,
        "proper_rotation_and_translation_preserve_signed_volume": math.isclose(chi_rot, chi0, abs_tol=1e-12),
        "mirror_reflection_reverses_signed_volume": math.isclose(chi_reflect, -chi0, abs_tol=1e-12),
        "two_label_swap_flips_representation_sign": math.isclose(chi_swapped, -chi0, abs_tol=1e-12),
        "linear_path_crosses_degenerate_state_at_midpoint": math.isclose(samples[100]["t"], 0.5) and math.isclose(samples[100]["chi"], 0.0, abs_tol=1e-12),
    }

    return {
        "experiment": "REV-003",
        "method": "continuous tetrahedral deformation; 201 samples",
        "scope": "kinematic geometry only; not molecular dynamics or empirical chemistry",
        "analytic_result": {
            "signed_volume": "chi = z/6",
            "path": "z = 1 - 2*t, t in [0,1]",
            "initial": chi0,
            "boundary": signed_tetra_volume(tetrahedron(0.0)),
            "final": signed_tetra_volume(tetrahedron(-1.0)),
            "boundary_meaning": "four fixed labeled vertices are coplanar",
            "proof": "the signed volume is continuous in the coordinates; opposite endpoint signs imply at least one zero-volume state on any continuous path between them",
        },
        "transitions": transitions,
        "symmetry_checks": {
            "proper_rotation_plus_translation": chi_rot,
            "mirror_reflection": chi_reflect,
            "two_label_swap_without_moving_geometry": chi_swapped,
        },
        "checks": checks,
        "all_checks_passed": all(checks.values()),
        "sampled_trace": samples,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))
