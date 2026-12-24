import json
from pathlib import Path

found = invented = missed = right_action = 0

for folder in Path("outputs").iterdir():
    if not (folder / "corrected.json").exists():
        continue
    model = json.loads((folder / "model.json").read_text(encoding="utf-8"))
    fixed = json.loads((folder / "corrected.json").read_text(encoding="utf-8"))
    if any("id" not in item for item in model):
        continue  # skip runs saved before IDs were added

    predicted = {item["id"]: item for item in model}
    kept = set()
    for item in fixed:
        if item.get("id") in predicted:
            kept.add(item["id"])
            found += 1
            if item["suggested_action"] == predicted[item["id"]]["suggested_action"]:
                right_action += 1
        else:
            missed += 1
    invented += len(predicted) - len(kept)

if found:
    print(f"Recall: {found / (found + missed):.0%}")
    print(f"Precision: {found / (found + invented):.0%}")
    print(f"Action accuracy: {right_action / found:.0%}")
else:
    print("No corrected runs found yet")