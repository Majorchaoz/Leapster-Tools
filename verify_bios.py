"""Verify the firmware matching the observed physical Leapster."""
import argparse
import hashlib
import zlib
from pathlib import Path

def verify(data):
    return (len(data) == 8388608 and
            hashlib.sha1(data).hexdigest() == "002873b782e823c7a8159deed16c78c149f2afab" and
            zlib.crc32(data) == 0x9639b3ae)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bios", type=Path)
    a = p.parse_args()
    data = a.bios.read_bytes()
    print("Size:", len(data))
    print("SHA1:", hashlib.sha1(data).hexdigest())
    print("CRC32:", format(zlib.crc32(data), "08x"))
    if not verify(data):
        p.exit(1, "Not an exact US v2.1 match\n")
    print("Verified US v2.1 firmware")

if __name__ == "__main__":
    main()
