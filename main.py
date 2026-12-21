"""Santa apologises at a door, blaming a sat-nav and mince pies.

Entry for the make.fun bounty 'Santa's Late Delivery Excuse'
(Neon Autonomous, December 2026 run). The brief wants one
single line, between 1 and 140 characters, that sounds like
Santa himself speaking at a doorstep with a late parcel:
warm, a little frazzled, and landing its laugh in one sweep.

The excuse here gives Santa modern trouble with an old
crew. The reindeer trusted the sat-nav, the sat-nav kept
rerouting the sleigh home to the North Pole, and every plate
of mince pies left out downstairs counted as a reason to
detour again. Nobody disobeyed orders; the technology and
the snacks conspired, which is why the delivery ran late.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late - the reindeer followed the sat-nav, and it rerouted us "
    "via the North Pole every time someone left mince pies out."
)


def satnav_blame_intact(line: str) -> bool:
    """Check the sat-nav blame and the character window both hold.

    The joke needs three beats in order: Santa opens with an
    apology in his own voice, the reindeer following the
    sat-nav explains the delay without anyone being cruel,
    and the mince pies explain why the rerouting kept
    happening. The checker also enforces the bounty's own
    window, at least one character and no more than one
    hundred and forty, on a single line with no breaks.
    """
    return (
        line.startswith("Sorry I'm late")
        and "sat-nav" in line
        and "North Pole" in line
        and "mince pies" in line
        and "\n" not in line
        and 1 <= len(line) <= 140
    )


def doorstep_opening() -> str:
    """Return the apology Santa leads with at the door.

    He starts with sorry, not with the machinery, because a
    late delivery is first a social problem and only then a
    routing problem. Keeping those opening words addressable
    stops an edit from turning the line into a report about
    Santa instead of Santa speaking for himself.
    """
    return ENTRY[:len("Sorry I'm late")]


def mince_pie_magnet() -> str:
    """Return the snack phrase that kept pulling the sleigh home.

    Mince pies are the real navigation hazard in this line,
    because a sat-nav that treats every offered snack as a
    waypoint will never finish a round in December. Pinning
    that exact phrase keeps a later tidy-up from swapping in
    a generic treat and losing the very British doorstep
    detail that makes the detour feel true.
    """
    start = ENTRY.index("mince pies")
    return ENTRY[start:start + len("mince pies")]


def main() -> None:
    assert satnav_blame_intact(ENTRY), "the sat-nav blame must hold"
    assert mince_pie_magnet() == "mince pies"
    assert doorstep_opening() == "Sorry I'm late"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
