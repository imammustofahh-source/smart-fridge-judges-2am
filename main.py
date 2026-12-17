import os

ENTRY = (
    "Fridge to family: Leo opened me 4 times at 2 AM for the last cheesecake, "
    "so I locked it and ordered him a salad for breakfast."
)


def main():
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
