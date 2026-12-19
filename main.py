from pathlib import Path

ENTRY = (
    "Whisk in a 350 ml mug: 35 g flour, 25 g sugar, 12 g cocoa, 2 g baking "
    "powder, 1 g salt. Stir in 60 g milk, 15 g neutral oil, 3 g vanilla until "
    "just smooth; fold in 15 g chocolate chips. Microwave at 900 W for "
    "70\u201390 seconds, until top is set but center still looks slightly "
    "moist. Rest 2 minutes. Dry or rubbery: cut 10 seconds next time; wet "
    "center: add 10-second bursts. At 700 W use 100\u2013120 seconds."
)

if __name__ == "__main__":
    for out in (Path("/output/entry.txt"), Path(__file__).parent / "output" / "entry.txt"):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass
    print(ENTRY)
