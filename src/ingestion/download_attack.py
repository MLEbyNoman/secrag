from pathlib import Path
import requests
from tqdm import tqdm

URL = ("https://raw.githubusercontent.com/mitre-attack/"
       "attack-stix-data/master/enterprise-attack/enterprise-attack.json")
OUT = Path("data/raw/enterprise-attack.json")

def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(URL, stream=True, timeout=60)
    r.raise_for_status()
    total = int(r.headers.get("content-length", 0))
    with open(OUT, "wb") as f, tqdm(total=total, unit="B", unit_scale=True) as bar:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)
            bar.update(len(chunk))
    print(f"Saved to {OUT}")

if __name__ == "__main__":
    main()