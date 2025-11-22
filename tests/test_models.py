# tests/test_models.py
import unittest
from melody_utils import load_melodies, save_melodies
import os

class TestMelodyFunctions(unittest.TestCase):

    def test_load_existing_file(self):
        """Test loading melodies from an existing file"""
        melodies = load_melodies("data/melodies.txt")
        self.assertEqual(len(melodies), 3)  # 我们文件里有 3 条旋律
        self.assertEqual(melodies[0], ["C4", "D4", "E4", "F4", "G4"])

    def test_load_missing_file(self):
        """Test loading melodies from a non-existent file"""
        melodies = load_melodies("data/nonexistent.txt")
        self.assertEqual(melodies, [])  # 文件不存在应返回空列表

    def test_save_and_load(self):
        """Test saving melodies to a file and loading them back"""
        test_melodies = [["C4", "D4", "E4"], ["F4", "G4", "A4"]]
        save_melodies(test_melodies, "data/test_save.txt")
        loaded = load_melodies("data/test_save.txt")
        self.assertEqual(test_melodies, loaded)
        os.remove("data/test_save.txt")  # 测试后删除临时文件

if __name__ == "__main__":
    unittest.main()
