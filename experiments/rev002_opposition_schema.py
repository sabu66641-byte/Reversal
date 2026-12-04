#!/usr/bin/env python3
"""REV-002 comparative check of candidate opposition operators.

This is a finite formal consistency test, not a claim that all natural
reversals share one universal operator.
"""
import json


def converse(relation):
    return frozenset((b, a) for a, b in relation)


def polarity_opposite(value):
    return -value


def chirality_opposite(value):
    return {"right": "left", "left": "right", "degenerate": "degenerate"}[value]


def check_involution(values, operator):
    return all(operator(operator(value)) == value for value in values)


def run():
    relation = frozenset({("A", "B"), ("B", "C")})
    reversed_relation = converse(relation)
    polarity_values = [-1, 0, 1]
    chirality_values = ["right", "degenerate", "left"]

    checks = {
        "relation_converse_applied_twice_returns_original":
            converse(converse(relation)) == relation,
        "polarity_opposition_applied_twice_returns_original":
            check_involution(polarity_values, polarity_opposite),
        "chirality_opposition_applied_twice_returns_original":
            check_involution(chirality_values, chirality_opposite),
        "relation_example_has_distinct_opposite":
            relation != reversed_relation,
        "positive_and_negative_polarity_are_opposites":
            polarity_opposite(1) == -1,
        "right_and_left_chirality_are_opposites":
            chirality_opposite("right") == "left",
        "degenerate_chirality_is_fixed_by_opposition":
            chirality_opposite("degenerate") == "degenerate",
    }
    return {
        "experiment": "REV-002-TAXONOMY",
        "scope": "formal consistency check across three explicitly defined opposition maps",
        "candidate_common_structure": {
            "property_map": "q(state)",
            "opposition_map": "J",
            "law": "J(J(q)) = q",
            "nontriviality": "J(q) != q",
        },
        "examples": {
            "relation": {
                "input": sorted([list(pair) for pair in relation]),
                "opposite": sorted([list(pair) for pair in reversed_relation]),
                "operator": "converse: reverse each ordered pair",
            },
            "polarity": {
                "input": 1,
                "opposite": polarity_opposite(1),
                "operator": "multiply selected scalar property by -1",
            },
            "chirality": {
                "input": "right",
                "opposite": chirality_opposite("right"),
                "fixed_degenerate_case": chirality_opposite("degenerate"),
                "operator": "mirror-opposition on handedness labels",
            },
        },
        "checks": checks,
        "all_checks_passed": all(checks.values()),
        "limitation": (
            "The operators are supplied by each model. The test shows a shared "
            "involution pattern after those choices; it does not prove that a "
            "canonical opposition map exists for every changing system."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))
