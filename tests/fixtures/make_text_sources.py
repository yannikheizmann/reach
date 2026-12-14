"""Build the Notion export folder the chain tests read.

The export is synthetic (written by this script, not by Notion):
two Markdown pages and one CSV database, sharing the word
"Stability" so a chain can look for it after every hop.

    python3 tests/fixtures/make_text_sources.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WORD = "Stability"


def notion():
    out = os.path.join(HERE, "notion", "Export")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "Reading notes.md"), "w",
              encoding="utf-8") as f:
        f.write("# %s\n\nA plan replans.\n\n- [x] read\n" % WORD)
    with open(os.path.join(out, "Papers.md"), "w",
              encoding="utf-8") as f:
        f.write("# Papers\n\nSee [[Reading notes]].\n")
    with open(os.path.join(out, "Papers.csv"), "w",
              encoding="utf-8") as f:
        f.write("Name,Year\nHewing 2020,2020\n")


def main():
    notion()
    print("wrote", os.path.join(HERE, "notion", "Export"))


if __name__ == "__main__":
    main()
