import unittest
from pathlib import Path

from src.prompt_engine import AuroraDriftEngine


class PromptEngineSmoke(unittest.TestCase):
    def setUp(self) -> None:
        catalog = Path(__file__).resolve().parent.parent / "samples" / "base_prompts.json"
        self.engine = AuroraDriftEngine.from_file(catalog)

    def test_session_has_entries(self) -> None:
        session = self.engine.create_session(count=2)
        self.assertEqual(len(session), 2)
        for entry in session:
            self.assertIn("@", entry)
            self.assertGreater(len(entry), 10)

    def test_build_prompt_repeats(self) -> None:
        prompt = self.engine.build_prompt(fragments=1)
        self.assertIn("@", prompt)
        self.assertIn("(", prompt)


if __name__ == "__main__":
    unittest.main()
