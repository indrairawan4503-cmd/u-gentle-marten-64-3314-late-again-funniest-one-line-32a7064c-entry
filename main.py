import os

# v8 FINAL (157 chars, within the 1-159 gate): tightened "forty minutes" to
# "an hour" to fit; keeps the emergency-intercom inversion, the jazz, the
# metal box, and the "cut me out" ending. See NOTES.md for v1-v8 history.
ENTRY_TEXT = ("The lift stopped between floors and the emergency intercom put me on hold, "
              "so I spent an hour listening to jazz in a metal box before maintenance "
              "cut me out.")

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass

if __name__ == "__main__":
    main()
