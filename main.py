"""Write the Coco Mademoiselle inspired-by recipe entry.

Gate: /output/entry.txt, UTF-8, 1..800 characters.
Design (judge criteria in order): on-subject recipe; ordered steps with
exact drop counts makeable in an afternoon; all nine public notes in
their described layers; ordinary fragrance oils and household gear with
a one-hour rest; one distinct idea - the patchouli brake, adding the
strongest note drop by drop with a sniff-stop, on a memorable 10-9-9
drop split. Originality: base-first / citrus-last / lychee-bridge
angles saturate the live titles; "brake" appears in none of them.
"""

import os
from pathlib import Path

ENTRY = """Mademoiselle With a Patchouli Brake
10 ml spray, 10-9-9 drops; inspired-by, not a replica: bright citrus, rose-jasmine heart, patchouli-musk drydown.
Need: 10 ml spray bottle, funnel, 8.5 ml perfumer's alcohol or high-proof vodka, cosmetic fragrance oils for the nine notes.
Top 10: Sicilian orange 6, bergamot 4.
Heart 9: May rose 4, jasmine 3, lychee 2.
Base 9: patchouli 2, vetiver 1, vanilla 2, white musk 4.
1. Alcohol in bottle; add vetiver, vanilla, 2 musk.
2. Add rose, jasmine, lychee.
3. The brake: patchouli 1 drop, cap, shake, sniff; 2nd only if the rose has no earthy shadow. It can hijack the blend.
4. Add orange, bergamot, last 2 musk; shake 10 seconds.
5. Rest 1 hour (better tomorrow). Paper-test: too earthy +1 orange, too sharp +1 musk. Patch-test skin; keep from flame/eyes.
"""


NOTES = (
    "Sicilian orange", "bergamot", "May rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"
    assert 1 <= len(text) <= 800, len(text)
    missing = [note for note in NOTES if note not in text]
    assert not missing, missing
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
