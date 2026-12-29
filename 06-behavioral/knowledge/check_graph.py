"""Validate behavioral graph structure and report unresolved evidence gaps."""
import json
from pathlib import Path

base = Path(__file__).resolve().parent
graph = json.loads((base / "graph.json").read_text(encoding="utf-8"))
nodes = graph["nodes"]
ids = [n["id"] for n in nodes]
extras = [g["id"] for g in graph["extraGaps"]]
assert len(ids) == len(set(ids)) == 16, "Expected 16 unique professional slots"
assert set(ids) == {f"S{i}" for i in range(1, 17)}
assert len(set(ids + extras)) == len(ids + extras), "Duplicate node IDs"
assert sum(graph["rubric"].values()) == 100
assert graph["rules"]["minimum"] == 80
for n in nodes:
    assert (base.parent / n["source"]).is_file(), n["source"]
    assert n["gaps"] and n["evidence"]
    assert n["readiness"] == "not independently certified", "Review certification explicitly"
qids = [q["id"] for q in graph["questions"]]
assert len(qids) == len(set(qids))
for q in graph["questions"]:
    assert q["story"] in ids and q["requires"], q["id"]
assert len(set(graph["priority"])) == len(graph["priority"])
assert set(graph["priority"]) <= set(ids + extras)
print(f"Validated {len(nodes)} story slots and {len(qids)} question links.")
print("No readiness certificates issued by this structural checker.")
by_id = {n["id"]: n for n in nodes}
for sid in graph["priority"]:
    if sid in by_id:
        n = by_id[sid]
        print(f'{sid} | {n["status"]} | missing: {"; ".join(n["gaps"])}')
    else:
        print(sid, "| unresolved distinct incident")
