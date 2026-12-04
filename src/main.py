import argparse, json
from decimal import Decimal
from pathlib import Path
from .market import load_bonds
from .engine import run_engine

def json_default(value):
    if isinstance(value, Decimal): return str(value)
    raise TypeError(f"Cannot serialize {type(value)}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/bonds.csv")
    parser.add_argument("--output", default="output/results.json")
    args = parser.parse_args()
    results = run_engine(load_bonds(args.input))
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(results, indent=2, default=json_default), encoding="utf-8")
    print(f"Priced {len(results)} bond(s). Results: {target}")
    for r in results:
        print(f"{r['bond_id']}: clean={r['clean_price']} dirty={r['dirty_price']} accrued={r['accrued_interest']} demand={r['estimated_demand']}")

if __name__ == "__main__": main()
