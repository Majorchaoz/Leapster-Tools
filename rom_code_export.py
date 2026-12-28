"""Export candidate native entry points as CSV for reverse engineering."""
import argparse
import csv
from pathlib import Path
from rom_modules import modules

def entry_points(data):
    for module in modules(data):
        for table_index, table in enumerate(module["function_tables"], 1):
            for index, entry in enumerate(table):
                if entry["rom_offset"] is not None and int(entry["address"],16):
                    yield (module["name"] or "", table_index, index,
                           entry["address"], hex(entry["rom_offset"]))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("rom", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    try:
        rows = list(entry_points(a.rom.read_bytes()))
        with a.output.open("x", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["module","table","index","address","rom_offset"])
            writer.writerows(rows)
    except (ValueError, OSError) as exc:
        p.exit(1, f"Error: {exc}\n")
    print(f"Exported {len(rows)} candidate entry points")

if __name__ == "__main__":
    main()
