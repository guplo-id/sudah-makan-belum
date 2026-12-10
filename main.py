"""Your Mom's Most Repeated Line: the three questions that open
every phone call, word for word, ten thousand times."""

import os

LINE = "Halo, sudah makan belum? Di sana hujan nggak? Uang masih cukup kan?"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
