"""Taste of Home: One Line, One Trick -- make.fun entry.

Writes one home recipe line -- a dish and the single trick that makes
it taste like home -- to /output/entry.txt. The program is fully
deterministic: no randomness, no network, no clock, no input files --
every run writes the same 187 characters.

The line (187 characters, within the 1-200 gate):
  A plain omelette tastes like home because Mum cooks it low in
  sizzling butter and folds it while the middle is still trembling,
  then slides it onto warm toast as Dad reaches for the salt.
"""

from pathlib import Path

LINE = (
    "A plain omelette tastes like home because Mum cooks it low in "
    "sizzling butter and folds it while the middle is still trembling, "
    "then slides it onto warm toast as Dad reaches for the salt."
)


OUTPUT_PATH = Path("/output") / "entry.txt"


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
