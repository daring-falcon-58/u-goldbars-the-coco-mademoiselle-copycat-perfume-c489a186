"""Candidate scoring for the Coco Mademoiselle copycat recipe contest.

Judge criteria, most important first (from the published brief):
 1 on-subject DIY recipe recreating the scent from public notes
 2 clear ordered steps + simple quantities, makeable in an afternoon
 3 notes used as described (orange/bergamot top; rose/jasmine/lychee
   heart; patchouli/vetiver/vanilla/white musk base)
 4 ordinary ingredients + household equipment, no lab gear, no long rest
 5 distinct inspired-by idea of its own
Gate: entry.txt 1..800 chars. Tie-break: smaller text.
Originality vs 1,137 live titles: base-first (28), citrus-last (11),
lychee-bridge (16), citrus-lid (5) are saturated angles; "brake" = 0 hits.
"""
# name, scores c1..c5, note
CANDIDATES = [
    ("base-first citrus-last 10ml", (5, 5, 5, 5, 2), "saturated: 28+11 live titles"),
    ("lychee bridge roller", (5, 5, 5, 5, 2), "16 live titles use the bridge"),
    ("citrus lid spray", (5, 5, 5, 5, 2), "5 live titles"),
    ("solid balm beeswax", (5, 4, 4, 4, 4), "melting + setting, top notes muted"),
    ("two-bottle layering", (5, 3, 5, 4, 5), "fresh but two mixes hurt criterion 2"),
    ("chilled citrus spray", (5, 5, 5, 5, 3), "4 chilled titles; gimmick, no control"),
    ("teaspoon concentrate split", (5, 4, 5, 5, 4), "spoon measures fresh, split adds steps"),
    ("three shot glasses", (5, 4, 5, 5, 3), "angle already titled live"),
    ("musk sandwich", (5, 5, 5, 5, 4), "half musk first/last softens patchouli"),
    ("patchouli brake", (5, 5, 5, 5, 5), "0 live titles; strongest note added drop by drop with a sniff-stop"),
    ("10-9-9 drop ratio", (5, 5, 5, 5, 4), "memorable counts, no live 10-9 title"),
    ("patchouli brake + 10-9-9 + musk split", (5, 5, 5, 5, 5),
     "one named idea (brake), ratio makes counts unforgettable, musk split is one clause"),
    ("orange-peel twist garnish", (5, 4, 4, 5, 4), "peel oil uncontrolled, fades"),
    ("14-day maceration ladder", (5, 4, 5, 2, 3), "fails criterion 4 long rest"),
]

if __name__ == "__main__":
    for name, scores, note in sorted(CANDIDATES, key=lambda c: -sum(c[1])):
        print(sum(scores), scores, name, "-", note)
