"""Write one late-to-work excuse that also reads as an app listing.

Construction: name the app and its one-tap benefit first, embed a
specific, visual excuse as the proof, then close with a download
invite. The joke lands because the excuse is oddly detailed yet
oddly plausible, and the listing frame makes it feel instantly usable.
"""

from pathlib import Path

LINE = (
    "LateMate creates believable late excuses in one tap: "
    "\"My neighbour's parrot locked me out, reciting my Wi-Fi "
    "password.\" Download it today and arrive explained."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
