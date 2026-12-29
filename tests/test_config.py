import tempfile
import unittest
from pathlib import Path

from src.config.loader import load_config


class LoadConfigTest(unittest.TestCase):
    def load(self, text: str):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "config.yaml"
            path.write_text(text)
            return load_config(path)

    def test_bad_ids_are_disabled_and_good_ones_kept(self):
        config = self.load('channels:\n  welcome: 42\n  bump: "43"\n  rules: abc\n  image_gallery:\nlanguage: en\n')
        self.assertEqual(config.channels.welcome, 42)
        self.assertEqual(config.channels.bump, 43)
        self.assertEqual(config.channels.counting, 0)
        self.assertEqual(config.channels.rules, 0)
        self.assertEqual(config.channels.image_gallery, 0)
        self.assertEqual(config.roles.staff, 0)
        self.assertEqual(config.language, "en")

    def test_broken_yaml(self):
        config = self.load("channels:\n  welcome: 42\n bump: 43\n")
        self.assertEqual(config.channels.welcome, 0)
        self.assertEqual(config.language, "de")

    def test_empty_or_missing_file(self):
        self.assertEqual(self.load("").language, "de")
        self.assertEqual(load_config(Path("does_not_exist.yaml")).channels.counting, 0)


if __name__ == "__main__":
    unittest.main()
