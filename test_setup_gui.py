import unittest
from setup_gui import install_args

class SetupArgs(unittest.TestCase):
    def test_modes(self):
        expected = [[], ["--full"], ["--apply", "--offline"], ["--offline"], ["--panel", "--offline"]]
        for mode, flags in enumerate(expected):
            with self.subTest(mode=mode):
                self.assertEqual(install_args(mode, "Aerobird", "Windows-7"),
                                 ["install.sh", *flags, "--theme", "Aerobird", "--icons", "Windows-7"])
    def test_variant(self):
        self.assertEqual(install_args(1, "Aerobird-Blue", "Win2-7Libre"),
                         ["install.sh", "--full", "--theme", "Aerobird-Blue", "--icons", "Win2-7Libre"])
    def test_reject(self):
        with self.assertRaises(ValueError):
            install_args(0, "../invalid", "Windows-7")

if __name__ == "__main__":
    unittest.main()
