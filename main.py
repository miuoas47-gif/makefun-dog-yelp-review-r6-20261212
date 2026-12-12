import os

LINE = "★★★☆☆ Fake-throws the ball 4 times a night, every night, same grin; then at 11:04 he lifts the blanket corner exactly my size. Terrible landlord. Renewing anyway."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    content = LINE + "\n"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(content)
    print(content, end="")


if __name__ == "__main__":
    main()
