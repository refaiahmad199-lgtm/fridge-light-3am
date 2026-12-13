import os

TEXT = "At 3:07 the fridge light watched me eat the last cheesecake slice 'to check it's still good'; at breakfast I blamed the cat, who had already hired a lawyer."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    os.chmod(entry_path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
