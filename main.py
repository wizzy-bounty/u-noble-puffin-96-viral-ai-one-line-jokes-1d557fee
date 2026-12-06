import os

SETUP = "My autocomplete finished my sentence, my email, and then my "
PUNCH = "resignation."


def build_entry():
    return SETUP + PUNCH


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
