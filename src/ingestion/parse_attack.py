import json
from pathlib import Path

RAW = Path("data/raw/enterprise-attack.json")
OUT = Path("data/processed/techniques.jsonl")

def main():
    bundle = json.loads(RAW.read_text(encoding="utf-8"))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with open(OUT, "w", encoding="utf-8") as f:
        for obj in bundle["objects"]:
            if obj.get("type") != "attack-pattern":
                continue
            if obj.get("revoked") or obj.get("x_mitre_deprecated"):
                continue
            ref = next((r for r in obj.get("external_references", [])
                        if r.get("source_name") == "mitre-attack"), {})
            doc = {
                "id": ref.get("external_id"),
                "name": obj.get("name"),
                "url": ref.get("url"),
                "tactics": [p["phase_name"] for p in obj.get("kill_chain_phases", [])],
                "platforms": obj.get("x_mitre_platforms", []),
                "text": obj.get("description", "").strip(),
            }
            f.write(json.dumps(doc, ensure_ascii=False) + "\n")
            count += 1
    print(f"Wrote {count} techniques to {OUT}")

if __name__ == "__main__":
    main()