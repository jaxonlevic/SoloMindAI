import json
import random
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List

@dataclass(frozen=True)
class PromptDeck:
    prompts: List[str]
    moods: List[str]
    locations: List[str]
    palettes: List[Dict[str, List[str]]] = field(default_factory=list)

class AuroraDriftEngine:
    """Simple prompt layer that mixes moods, locations, and short fragments."""

    def __init__(self, deck: PromptDeck) -> None:
        self.deck = deck

    @classmethod
    def from_file(cls, path: Path) -> "AuroraDriftEngine":
        raw = json.loads(path.read_text())
        palette_data = raw.get("palettes")
        palette_path = path.parent / "mood_palette.json"
        if not palette_data and palette_path.exists():
            palette_data = json.loads(palette_path.read_text())
        deck = PromptDeck(
            prompts=raw.get("prompts", []),
            moods=raw.get("moods", []),
            locations=raw.get("locations", []),
            palettes=palette_data or [],
        )
        return cls(deck)

    def _choose_tag(self, options: List[str], fallback: str = "quiet hush") -> str:
        if not options:
            return fallback
        return random.choice(options)

    def _choose_palette(self) -> Dict[str, List[str]]:
        return random.choice(self.deck.palettes) if self.deck.palettes else {}

    def build_prompt(self, fragments: int = 3) -> str:
        mood = self._choose_tag(self.deck.moods, "sleepy narrator")
        location = self._choose_tag(self.deck.locations, "unmapped night sky")
        fragments = min(fragments, len(self.deck.prompts))
        lines = random.sample(self.deck.prompts, fragments)
        joined = " \n".join(lines)

        palette = self._choose_palette()
        palette_name = palette.get("name", "Soft twilight")
        palette_tags = palette.get("tags", [])
        mood_line = f"{mood} ({palette_name}"
        if palette_tags:
            mood_line += f" • {', '.join(palette_tags)}"
        mood_line += ")"

        return f"{mood_line} @ {location}:\n{joined}"

    def create_session(self, count: int = 3) -> List[str]:
        return [self.build_prompt() for _ in range(count)]


if __name__ == "__main__":
    source = Path(__file__).resolve().parent.parent / "samples" / "base_prompts.json"
    engine = AuroraDriftEngine.from_file(source)
    ideas = engine.create_session()
    for idea in ideas:
        print(idea)
