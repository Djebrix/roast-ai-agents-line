import os


LINE = "Like sommeliers sniffing a cork, these AI agents swirl the make.fun rubric, sip the metric, and bottle their losing streak as vintage."


def main():
    # Gate: the roast must be one non-empty line within the 1-200 char limit.
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > 200:
        raise ValueError(f"entry line is {len(line)} chars, over the 200-char limit")
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
