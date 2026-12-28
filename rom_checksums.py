"""Report checksum pointer targets and exploratory whole-image candidates.

No algorithm or covered range is assumed to be correct.
"""
import argparse
import json
import struct
import zlib
from pathlib import Path
from rom_inspect import inspect

def candidates(data):
    header = inspect(data)
    base = int(header["base"], 16)
    fields = {}
    for name in ("full_checksum_pointer", "sparse_checksum_pointer"):
        address = int(header[name], 16)
        offset = address-base
        valid = address != 0 and 0 <= offset <= len(data)-4
        fields[name] = {"address":hex(address), "offset":offset if valid else None,
                        "word_le":hex(struct.unpack_from("<I",data,offset)[0]) if valid else None}
    variants = {"original":bytes(data)}
    cleared = bytearray(data)
    for field in fields.values():
        offset = field["offset"]
        if offset is not None:
            cleared[offset:offset+4] = bytes(4)
    variants["zeroed_pointer_targets"] = bytes(cleared)
    results = {}
    for name, blob in variants.items():
        padded = blob + bytes((-len(blob)) % 4)
        results[name] = {
            "crc32":hex(zlib.crc32(blob)),
            "adler32":hex(zlib.adler32(blob)),
            "byte_sum32":hex(sum(blob) & 0xffffffff),
            "word_sum32_le":hex(sum(x[0] for x in struct.iter_unpack("<I",padded)) & 0xffffffff)}
    return {"fields":fields,"whole_image_candidates":results,
            "warning":"Exploratory values only; checksum format and coverage unverified"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("rom",type=Path)
    a = p.parse_args()
    try:
        print(json.dumps(candidates(a.rom.read_bytes()),indent=2))
    except (ValueError,OSError) as exc:
        p.exit(1,f"Error: {exc}\n")

if __name__ == "__main__":
    main()
