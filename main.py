import os

TEXT = (
    "1. Off heat now; pot on damp towel, lid off to vent smoke, never stir.\n"
    "2. Spoon only pale top rice into wide clean bowl, stopping well above scorch; "
    "leave charred bits behind.\n"
    "3. Rest uncovered 5 minutes: burnt smell escapes, no soggy steam; fluff gently, "
    "fluffy and separate.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
