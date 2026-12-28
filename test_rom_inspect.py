import struct
import unittest
from rom_inspect import inspect

def fixture():
    data = bytearray(512)
    base = 0x80000000
    data[0x100:0x117] = b"Copyright LeapFrog     "
    struct.pack_into("<BBHIIIII", data, 0x118, 0, 1, 1, base, base+511, 0, 0, 0)
    struct.pack_into("<I", data, 0x140, base+0x160)
    struct.pack_into("<4sBBH", data, 0x160, b"LEAP", 0, 1, 1)
    struct.pack_into("<HHI", data, 0x180, 0x1001, 1, base+0x1a0)
    return data

class InspectorTests(unittest.TestCase):
    def test_valid(self):
        result = inspect(fixture())
        self.assertEqual(result["rib_offset"], 0x160)
        self.assertEqual(result["groups"][0]["offset"], 0x1a0)
        self.assertTrue(result["groups"][0]["in_bounds"])

    def test_bad_signature(self):
        with self.assertRaises(ValueError):
            inspect(bytes(512))

    def test_truncated(self):
        with self.assertRaises(ValueError):
            inspect(fixture()[:0x165])

    def test_invalid_pointer(self):
        data = fixture()
        struct.pack_into("<I", data, 0x184, 0)
        self.assertFalse(inspect(data)["groups"][0]["in_bounds"])

if __name__ == "__main__":
    unittest.main()
