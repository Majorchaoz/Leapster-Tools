"""Experimental fixed-length ROM patches; does not repair checksums."""
import argparse
from pathlib import Path
from rom_inspect import inspect

def patch(data, offset, expected, replacement):
    inspect(data)
    if not expected or len(expected) != len(replacement):
        raise ValueError("Patch must have equal nonzero lengths")
    if offset < 0 or offset + len(expected) > len(data):
        raise ValueError("Patch outside ROM")
    if data[offset:offset+len(expected)] != expected:
        raise ValueError("Original bytes do not match")
    return data[:offset] + replacement + data[offset+len(expected):]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("rom", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("offset", type=lambda x: int(x, 0))
    p.add_argument("expected", type=bytes.fromhex)
    p.add_argument("replacement", type=bytes.fromhex)
    a = p.parse_args()
    try:
        result = patch(a.rom.read_bytes(), a.offset, a.expected, a.replacement)
        with a.output.open("xb") as f:
            f.write(result)
    except (ValueError, OSError) as exc:
        p.exit(1, f"Error: {exc}\n")
    print("Experimental image written; checksums not repaired. Test in emulator only.")

if __name__ == "__main__":
    main()
