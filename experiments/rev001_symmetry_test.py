#!/usr/bin/env python3
"""REV-001 addendum: relabeling-invariant relations on unstructured finite sets."""
import itertools
import json


def all_relations(n):
    pairs = [(i, j) for i in range(n) for j in range(n)]
    for mask in range(1 << len(pairs)):
        yield frozenset(pairs[k] for k in range(len(pairs)) if mask & (1 << k))


def relabel(relation, permutation):
    return frozenset((permutation[a], permutation[b]) for a, b in relation)


def run():
    results = {}
    for n in (2, 3, 4):
        relations = list(all_relations(n))
        permutations = list(itertools.permutations(range(n)))
        invariant = [
            r for r in relations
            if all(relabel(r, p) == r for p in permutations)
        ]
        sizes = sorted(len(r) for r in invariant)
        assert len(invariant) == 4
        results[str(n)] = {
            "carrier_size": n,
            "all_binary_relations": len(relations),
            "relations_invariant_under_every_relabeling": len(invariant),
            "invariant_relation_sizes": sizes,
        }
    return {
        "experiment": "REV-001 symmetry addendum",
        "method": "exhaustive enumeration under all permutations of labeled finite carriers",
        "scope": "mathematical/computational model only",
        "results": results,
        "interpretation": (
            "For n=2,3,4 exactly four binary relations are invariant under every "
            "relabeling: empty, identity, inequality, and universal. No particular "
            "pair can be singled out as a unique opposite pair without additional structure."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
