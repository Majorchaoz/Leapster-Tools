import unittest
from test_rom_inspect import fixture
from rom_patch import patch

class PatchTests(unittest.TestCase):
    def test_roundtrip(self):
        original = bytes(fixture())
        modified = patch(original, 0x1a0, b"\x00\x00", b"AB")
        self.assertEqual(len(modified), len(original))
        self.assertEqual(modified[0x1a0:0x1a2], b"AB")
        self.assertEqual(patch(modified, 0x1a0, b"AB", b"\x00\x00"), original)

    def test_reject_invalid(self):
        for offset, old, new in [(-1,b"A",b"B"), (512,b"A",b"B"),
                                 (0x1a0,b"A",b"B"), (0x1a0,b"\x00",b"AB"),
                                 (0,b"",b"")]:
            with self.subTest(offset=offset, old=old, new=new):
                with self.assertRaises(ValueError):
                    patch(bytes(fixture()), offset, old, new)

if __name__ == "__main__":
    unittest.main()
