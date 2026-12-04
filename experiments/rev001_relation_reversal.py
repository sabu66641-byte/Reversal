#!/usr/bin/env python3
"""REV-001 exhaustive finite-model experiment; standard library only."""


def all_binary_relations(n):
    pairs = [(i, j) for i in range(n) for j in range(n)]
    for mask in range(1 << len(pairs)):
        yield frozenset(pairs[k] for k in range(len(pairs)) if mask & (1 << k))


def converse(relation):
    return frozenset((b, a) for a, b in relation)


def invariants(relation, n):
    loops = sum(a == b for a, b in relation)
    out_degree = tuple(sum((a, b) in relation for b in range(n)) for a in range(n))
    in_degree = tuple(sum((a, b) in relation for a in range(n)) for b in range(n))
    return len(relation), loops, out_degree, in_degree


def run():
    summary = {}
    for n in (1, 2, 3):
        relations = list(all_binary_relations(n))
        fixed = sum(converse(r) == r for r in relations)
        non_symmetric = len(relations) - fixed
        pair_total = len(relations) ** 2
        exact_converse_pairs = sum(
            s == converse(r) for r in relations for s in relations
        )
        distinct_converse_pairs = sum(
            s == converse(r) and s != r for r in relations for s in relations
        )
        assert all(converse(converse(r)) == r for r in relations)
        for r in relations:
            e, loops, out_d, in_d = invariants(r, n)
            ce, cloops, cout_d, cin_d = invariants(converse(r), n)
            assert (e, loops) == (ce, cloops)
            assert cout_d == in_d and cin_d == out_d
        summary[str(n)] = {
            "carrier_size": n,
            "relation_count": len(relations),
            "symmetric_fixed_points": fixed,
            "non_symmetric_relations": non_symmetric,
            "ordered_relation_state_pairs": pair_total,
            "pairs_where_second_is_exact_converse": exact_converse_pairs,
            "pairs_where_second_is_distinct_exact_converse": distinct_converse_pairs,
            "converse_is_involution_for_all": True,
            "edge_loop_degree_invariants_verified": True,
        }

    base = frozenset({(0, 1)})
    changed = frozenset({(1, 0), (0, 2)})
    counterexample = {
        "base_relation": sorted([list(p) for p in base]),
        "changed_relation": sorted([list(p) for p in changed]),
        "base_converse": sorted([list(p) for p in converse(base)]),
        "changed_equals_base_converse": changed == converse(base),
        "edge_counts": [len(base), len(changed)],
    }
    assert not counterexample["changed_equals_base_converse"]
    assert len(base) != len(changed)

    return {
        "experiment": "REV-001",
        "method": "exhaustive enumeration of all binary relations on labeled finite carriers",
        "scope": "mathematical/computational model only; not empirical evidence about nature",
        "summary_by_carrier_size": summary,
        "structural_change_counterexample": counterexample,
        "one_object_nontrivial_directional_reversals": 0,
        "interpretation": [
            "Converse reversal is a precise operation on a fixed binary-relation type.",
            "It is involutive and preserves edge count and loop count; it swaps in-degree and out-degree.",
            "Some relations are their own converse (symmetric relations), so not every relation has a distinct reversed state.",
            "Arbitrary changes of relation state are not necessarily exact converses.",
            "This does not establish that every non-converse change is a meaningful reversal; that depends on an independently specified opposition criterion."
        ]
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, ensure_ascii=False))
