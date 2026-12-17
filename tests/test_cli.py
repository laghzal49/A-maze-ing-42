"""Headless smoke tests for the package entry point."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest


class MazeCliTest(unittest.TestCase):
    def test_seeded_generation_works_without_a_terminal(self):
        root = Path(__file__).resolve().parents[1]
        config = (
            "WIDTH=10\nHEIGHT=10\nENTRY=9,9\nEXIT=0,0\n"
            "OUTPUT_FILE=maze.txt\nPERFECT=True\nSEED=42\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / "config.txt").write_text(config)
            env = {**os.environ, "PYTHONPATH": str(root), "TERM": "dumb"}
            cmd = [sys.executable, "-m", "mazegen", "--no-ui", "config.txt"]
            subprocess.run(cmd, cwd=tmp, env=env, check=True, capture_output=True)
            first = (path / "maze.txt").read_bytes()
            self.assertIn(b"9,9", first)
            self.assertIn(b"0,0", first)
            subprocess.run(cmd, cwd=tmp, env=env, check=True, capture_output=True)
            self.assertEqual(first, (path / "maze.txt").read_bytes())


if __name__ == "__main__":
    unittest.main()
