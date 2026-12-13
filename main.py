"""Write the one-line home recipe (184 chars) to /output/entry.txt.

Miso-honey lacquered chicken thighs: the trick is broiling the
last two minutes so the edges char like candy — the black bits
everyone fights over.
"""

import os

LINE = (
    "Miso-honey lacquered chicken thighs, sizzling, edges charred "
    "like candy — trick: broil the last two minutes and claim the "
    "black bits were intentional; everyone fights over them anyway."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
