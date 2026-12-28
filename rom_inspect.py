"""Read-only Chorus/RIB inspector, based on upstream LeapSplit."""
import argparse
import hashlib
import json
import struct
from pathlib import Path

def inspect(data):
    def read(fmt, offset):
        if offset < 0 or offset + struct.calcsize(fmt) > len(data):
            raise ValueError(f"Truncated structure at {offset:#x}")
        return struct.unpack_from(fmt, data, offset)
    if data[0x100:0x117] != b"Copyright LeapFrog     ":
        raise ValueError("Missing Chorus signature")
    minor, major, count, base, end, full, sparse, boot = read("<BBHIIIII", 0x118)
    rib, = read("<I", 0x140)
    off = rib - base
    sig, rminor, rmajor, groups = read("<4sBBH", off)
    if sig != b"LEAP":
        raise ValueError("Missing LEAP table")
    entries = []
    for i in range(groups):
        kind, n, ptr = read("<HHI", off + 32 + i * 8)
        pos = ptr - base
        entries.append(dict(id=hex(kind), count=n, address=hex(ptr),
                            offset=pos, in_bounds=0 <= pos < len(data)))
    return dict(size=len(data), sha256=hashlib.sha256(data).hexdigest(),
                chorus_version=[major, minor], header_count=count,
                base=hex(base), end=hex(end), full_checksum_pointer=hex(full),
                sparse_checksum_pointer=hex(sparse), boot_safe_pointer=hex(boot),
                rib_offset=off, rib_version=[rmajor, rminor], groups=entries)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.rom.read_bytes()), indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
