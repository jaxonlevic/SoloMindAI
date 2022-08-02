# Usage Notes for AuroraDrift Studio

AuroraDrift Studio is intentionally low-fi. Everything runs by importing `AuroraDriftEngine` and gently shuffling the catalog.

1. `python -m src.prompt_engine` will print three prompt ideas with default fragments.
2. `scripts/remix_session.py` can be run once to dump a sample session draft; it writes to `samples/session_snapshot.json` so the creator can edit the results by hand.
3. Additional mood palettes can be dropped into `samples/mood_palette.json` without touching the code because the loader picks up the file automatically.

Each script is meant to be read, not deployed. The cottage-indie aesthetic is intentionally obvious so the repo stays in sync with a solo developer’s notebook.
