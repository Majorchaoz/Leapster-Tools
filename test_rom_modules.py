import struct
import unittest
from test_rom_inspect import fixture
from rom_modules import modules

def module_fixture():
    data = fixture()
    data.extend(bytes(512))
    base = 0x80000000
    struct.pack_into("<II", data, 0x1a0, 1, base+0x200)
    struct.pack_into("<H", data, 0x202, 1)
    struct.pack_into("<I", data, 0x20c, base+0x220)
    struct.pack_into("<IIHHII", data, 0x22c, base+0x280, base+0x290,
                     2, 0, base+0x260, 0)
    struct.pack_into("<II", data, 0x260, base+0x300, 0)
    data[0x280:0x285] = b"Test\0"
    data[0x290:0x295] = b"Demo\0"
    return data

class ModuleTests(unittest.TestCase):
    def test_module(self):
        result = modules(module_fixture())
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Test")
        self.assertEqual(result[0]["description"], "Demo")
        self.assertEqual(result[0]["function_tables"][0][0]["rom_offset"], 0x300)
        self.assertIsNone(result[0]["function_tables"][0][1]["rom_offset"])

    def test_bad_table(self):
        data = module_fixture()
        struct.pack_into("<I", data, 0x1a4, 1)
        with self.assertRaises(ValueError):
            modules(data)

if __name__ == "__main__":
    unittest.main()
