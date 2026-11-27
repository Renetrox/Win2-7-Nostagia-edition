import unittest
from theme_profiles import match_profile

class Profiles(unittest.TestCase):
    def test_matching(self):
        for name, menu, button in [
            ("Aerobird", "Win2-7Standard-Es", "Win2-7Orb"),
            ("Aerobird-Blue", "Win2-7Blue", "Win2-7Orb"),
            ("Aerobird-Violet", "Win2-7Purple", "Win2-7Orb"),
            ("Aerobird-Vista", "Vista", "WinOrb"),
            ("Aerobird-Royale", "XP", "XP"),
            ("Aerobird-XP-Silver", "SilverXP", "XP"),
            ("Aerobird-XP-Royale-hdpi", "XP", "XP"),
            ("Aerobird-Lavendar-hdpi", "Win2-7Purple", "Win2-7Orb"),
            ("Aerobird-Blush", "Win2-7Pink", "Win2-7Orb"),
            ("Aerobird-Leaf", "Win2-7Green", "Win2-7Orb"),
            ("Aerobird-Sky", "Win2-7Blue", "Win2-7Orb"),
            ("Aerobird-Slate", "Win2-7Black", "Win2-7Orb"),
            ("Aerobird-Pumpkin", "Win2-7Human", "Win2-7Orb"),
        ]:
            with self.subTest(name=name):
                opts = {"gtk": [name], "wm": [name], "menu": [menu], "button": [button]}
                self.assertEqual(match_profile(name, opts), {"gtk": name, "wm": name, "menu": menu, "button": button})
    def test_missing_assets(self):
        self.assertEqual(match_profile("Aerobird-Vista", {"gtk": ["Aerobird-Vista"]}), {"gtk": "Aerobird-Vista"})
    def test_unknown(self):
        self.assertEqual(match_profile("Aerobird-Mystery", {"gtk": ["Aerobird-Mystery"], "menu": ["Win2-7Standard"]}), {"gtk": "Aerobird-Mystery"})
    def test_not_installed(self):
        self.assertEqual(match_profile("Aerobird-Blue", {"gtk": []}), {})
    def test_unrelated(self):
        self.assertEqual(match_profile("Adwaita", {"gtk": ["Adwaita"]}), {})

if __name__ == "__main__":
    unittest.main()
