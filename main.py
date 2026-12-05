import os

# One careless letter, one missing sideburn: the excuse writes itself.

ENTRY = (
    "Sorry I answered your three paragraphs with 'k': I was in the barber's chair, "
    "cape Velcroed around my throat, clippers buzzing at my left sideburn, when he "
    "asked, 'Take it off?' I panicked, answered both of you at once, and now I have "
    "one sideburn."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
