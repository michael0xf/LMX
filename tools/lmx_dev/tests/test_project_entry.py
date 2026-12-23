"""The project's own MCP entry, .mcp.json at the root, and its copy in tools/lmx_dev are one text and start what is there."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3]


class ProjectEntry(unittest.TestCase):
    def test_the_two_files_are_one_text(self):
        self.assertEqual((ROOT / ".mcp.json").read_bytes(), (ROOT / "tools/lmx_dev/mcp.json").read_bytes())

    def test_the_entry_names_the_start_of_the_service(self):
        entry = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"]["lmx-dev"]
        self.assertEqual(entry["command"], "sh")
        self.assertTrue((ROOT / entry["args"][0]).is_file())
        self.assertFalse(Path(entry["args"][0]).is_absolute())


if __name__ == "__main__":
    unittest.main()
