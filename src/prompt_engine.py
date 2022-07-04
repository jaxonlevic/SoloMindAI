import json
import random
from dataclasses import dataclass
from pathlib import Path
from typing import List

@dataclass(frozen=True)
class PromptDeck:
    prompts: List[str]
    moods: List[str]
    locations: List[str]

class AuroraDriftEngine:
    """Simple prompt layer that mixes moods, locations, and short fragments."""

    def __init__(self, deck: PromptDeck) -> None:
        self.deck = deck

    @classmethod
    def from_file(cls, path: Path) -> "AuroraDriftEngine":
        raw = json.loads(path.read_text())
        deck = PromptDeck(
            prompts=raw.get("prompts", []),
            moods=raw.get("moods", []),
            locations=raw.get("locations", []),
        )
        return cls(deck)

    def _choose_tag(self, options: List[str]) -> str:
        if not options:
            return "quiet hush"
        return random.choice(options)

    def build_prompt(self, fragments: int = 3) -> str:
        mood = self._choose_tag(self.deck.moods)
        location = self._choose_tag(self.deck.locations)
        fragments = min(fragments, len(self.deck.prompts))
        lines = random.sample(self.deck.prompts, fragments)
        joined = " \n".join(lines)
        return f"{mood} @ {location}:\n{joined}"

    def create_session(self, count: int = 3) -> List[str]:
        return [self.build_prompt() for _ in range(count)]


if __name__ == "__main__":
    source = Path(__file__).resolve().parent.parent / "samples" / "base_prompts.json"
    engine = AuroraDriftEngine.from_file(source)
    ideas = engine.create_session()
    for idea in ideas:
        print(idea)
