"""Experimental module inventory based on upstream UglyFunctions.py."""
import argparse
import json
import struct
from pathlib import Path
from rom_inspect import inspect

def modules(data):
    header = inspect(data)
    base = int(header["base"], 16)
    def read(fmt, offset):
        if offset < 0 or offset + struct.calcsize(fmt) > len(data):
            raise ValueError(f"Invalid structure at {offset:#x}")
        return struct.unpack_from(fmt, data, offset)
    def pointers(offset, count):
        return read(f"<{count}I", offset)
    def string(ptr):
        if not ptr:
            return None
        offset = ptr - base
        if not 0 <= offset < len(data):
            return None
        end = data.find(b"\0", offset, min(len(data), offset+4096))
        return None if end < 0 else data[offset:end].decode("utf-8", errors="replace")
    result = []
    for group in header["groups"]:
        if group["id"] != "0x1001":
            continue
        offset = group["offset"]
        count, = read("<I", offset)
        if count > (len(data)-offset-4)//4:
            raise ValueError("Invalid module table count")
        for sub in pointers(offset+4, count):
            if not sub:
                continue
            pos = sub-base
            n, = read("<H", pos+2)
            for ptr in pointers(pos+12, n):
                if not ptr:
                    continue
                name, desc, n1, n2, t1, t2 = read("<IIHHII", ptr-base+12)
                tables = []
                for address, size in [(t1,n1),(t2,n2)]:
                    entries = []
                    if size:
                        for target in pointers(address-base, size):
                            off = target-base
                            entries.append({"address":hex(target),
                                            "rom_offset":off if 0 <= off < len(data) else None})
                    tables.append(entries)
                result.append({"address":hex(ptr), "name":string(name),
                               "description":string(desc), "function_tables":tables})
    return result

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("rom", type=Path)
    a = p.parse_args()
    try:
        print(json.dumps(modules(a.rom.read_bytes()), indent=2))
    except (ValueError, OSError) as exc:
        p.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
