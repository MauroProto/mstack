"""Every tool's manifest names the same plugin, version, and description."""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFESTS = [
    ".claude-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".factory-plugin/plugin.json",
    ".antigravity-plugin/plugin.json",
    "gemini-extension.json",
]
MARKETPLACES = [".claude-plugin/marketplace.json", ".factory-plugin/marketplace.json", ".agents/plugins/marketplace.json"]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class Manifests(unittest.TestCase):
    def test_manifests_agree(self):
        first = load(MANIFESTS[0])
        for path in MANIFESTS:
            data = load(path)
            for key in ("name", "version", "description"):
                self.assertEqual(data[key], first[key], f"{path}: {key}")

    def test_skill_paths_exist(self):
        for path in MANIFESTS:
            skills = load(path).get("skills")
            if skills:
                self.assertTrue((ROOT / skills).is_dir(), path)

    def test_marketplaces_list_the_plugin_at_the_root(self):
        name = load(MANIFESTS[0])["name"]
        for path in MARKETPLACES:
            plugins = load(path)["plugins"]
            self.assertEqual([p["name"] for p in plugins], [name], path)
            if path == ".claude-plugin/marketplace.json":
                self.assertEqual(plugins[0]["version"], load(MANIFESTS[0])["version"])
            source = plugins[0]["source"]
            self.assertEqual(source["path"] if isinstance(source, dict) else source, "./", path)

    def test_every_skill_has_a_name_and_a_description(self):
        for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
            head = skill.read_text(encoding="utf-8").split("---")[1]
            self.assertIn(f"name: {skill.parent.name}", head, skill)
            self.assertIn("description: ", head, skill)
            description = head.partition("description: ")[2].partition("\n")[0].strip()
            self.assertTrue(description, skill)
            # A colon followed by a space breaks an unquoted YAML description.
            if ": " in description:
                self.assertRegex(description, r"""^(['"]).*\1$""", skill)


if __name__ == "__main__":
    unittest.main()
