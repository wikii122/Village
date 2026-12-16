"""Focused checks for source/adapter parity and safe regeneration."""

import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("generate_agents", HERE / "generate-agents.py")
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)

READ_ONLY = {"architect", "azrael", "brainy", "gargamel", "grouchy", "lazy", "smurfette"}
EDITORS = {"alchemist", "farmer", "hefty", "jokey", "scarlet", "vanity"}
ALL_ROLES = READ_ONLY | EDITORS | {"handy", "papa"}


class AdapterTests(unittest.TestCase):
    def test_role_names_and_tool_permissions(self):
        outputs = generator.build_outputs()
        self.assertEqual(set(outputs), {f"village-{name}.agent.md" for name in ALL_ROLES})
        for name in ALL_ROLES:
            output = outputs[f"village-{name}.agent.md"]
            self.assertIn(f"name: village-{name}\n", output)
            if name in READ_ONLY:
                self.assertIn('tools: ["read", "search"]\n', output)
            elif name in EDITORS:
                self.assertIn('tools: ["read", "search", "edit"]\n', output)
            else:
                self.assertNotIn("\ntools:", output)

    def test_body_and_description_parity(self):
        outputs = generator.build_outputs()
        for name in ALL_ROLES:
            source = (generator.SOURCE_PAPA if name == "papa"
                      else generator.SOURCE_AGENTS / f"{name}.md")
            source_text = source.read_text(encoding="utf-8")
            frontmatter, body = source_text.split("---\n\n", 1)
            description = next(line for line in frontmatter.splitlines()
                               if line.startswith("description: "))
            output = outputs[f"village-{name}.agent.md"]
            self.assertIn(description + "\n", output)
            if name == "papa":
                for role in ("smurfette", "architect", "handy", "brainy"):
                    body = body.replace(f"village:{role}", f"village/village-{role}")
            self.assertEqual(output.split("---\n\n", 1)[1], body)

    def test_check_and_regeneration_are_safe_and_reproducible(self):
        outputs = generator.build_outputs()
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            self.assertEqual(set(generator.sync(outputs, target, check=True)), set(outputs))
            self.assertEqual(list(target.iterdir()), [])
            generator.sync(outputs, target)
            self.assertEqual(generator.sync(outputs, target, check=True), [])
            example = target / "village-handy.agent.md"
            example.write_text("changed", encoding="utf-8")
            self.assertEqual(generator.sync(outputs, target, check=True), [example.name])
            self.assertEqual(example.read_text(encoding="utf-8"), "changed")
            generator.sync(outputs, target)
            self.assertEqual(generator.sync(outputs, target, check=True), [])
            extra = target / "village-extra.agent.md"
            extra.write_text("keep", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unexpected adapter"):
                generator.sync(outputs, target)
            self.assertEqual(extra.read_text(encoding="utf-8"), "keep")

    def test_unknown_tools_and_metadata_fail_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "example.md"
            source.write_text(
                "---\nname: example\ndescription: Example\n"
                "tools: Read, Bash\n---\n\nBody.\n", encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "Unsupported Claude tool"):
                generator.render(source, "example")
            source.write_text(
                "---\nname: example\ndescription: Example\n"
                "model: custom\n---\n\nBody.\n", encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "Unexpected source"):
                generator.render(source, "example")


if __name__ == "__main__":
    unittest.main()
