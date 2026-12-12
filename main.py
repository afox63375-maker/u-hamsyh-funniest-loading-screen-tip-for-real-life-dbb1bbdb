"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Check for toilet paper before you sit down; "
    "this level has no checkpoints."
)


def main() -> None:
    # Competition gate: one sentence, at most 25 words, 1-160 characters.
    assert 1 <= len(TIP) <= 160
    assert len(TIP.split()) <= 25
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
