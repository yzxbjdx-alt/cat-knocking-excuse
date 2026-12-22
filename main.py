"""Cat knocking excuse entry for make.fun."""
import os

LINE = (
    "Dana left it exactly where my paw lands at 3:14 a.m.; "
    "it's in the litter box now, which I consider filing."
)


def validate(line):
    if not line or "\n" in line:
        raise ValueError("entry must be one non-empty line")
    if len(line) > 200:
        raise ValueError("entry exceeds 200 characters")
    for anchor in ("Dana", "3:14 a.m.", "litter box"):
        if anchor not in line:
            raise ValueError(f"missing anchor: {anchor}")
    return line.strip()


def main():
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
