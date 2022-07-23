import json
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
sys.path.append(str(repo_root))
from src.prompt_engine import AuroraDriftEngine  # type: ignore  # script-level helper


def main() -> None:
    sample_path = repo_root / "samples" / "base_prompts.json"
    engine = AuroraDriftEngine.from_file(sample_path)
    session = engine.create_session(count=4)

    snapshot = {
        "session": session,
        "notes": "Session created for the journal export script.",
    }

    out_path = repo_root / "samples" / "session_snapshot.json"
    out_path.write_text(json.dumps(snapshot, indent=2))
    print(f"Wrote session snapshot to {out_path}")


if __name__ == "__main__":
    main()
