import tempfile
import unittest
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location(
    "file_search",
    Path(__file__).resolve().parents[1] / "dosya_arama.py",
)
module = module_from_spec(spec)
spec.loader.exec_module(module)


class FileSearchTests(unittest.TestCase):
    def test_finds_matching_files_recursively(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "notes.txt").write_text("a", encoding="utf-8")
            (root / "nested").mkdir()
            (root / "nested" / "meeting-notes.md").write_text("b", encoding="utf-8")
            results = module.find_files(root, "notes")
        self.assertEqual(len(results), 2)
        self.assertTrue(all("notes" in path.name.casefold() for path in results))

    def test_rejects_invalid_search_inputs(self):
        with tempfile.TemporaryDirectory() as directory:
            for query in ("", "   ", "x" * 256):
                with self.subTest(query=query):
                    with self.assertRaises(ValueError):
                        module.find_files(directory, query)
            with self.assertRaises(ValueError):
                module.find_files(directory, "file", 0)

    def test_requires_a_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "file.txt"
            file_path.write_text("x", encoding="utf-8")
            with self.assertRaises(NotADirectoryError):
                module.find_files(file_path, "file")


if __name__ == "__main__":
    unittest.main()
