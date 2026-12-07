import os

ENTRY_TEXT = "Average query latency has dropped from 412ms to 0.00ms following the strategic deprecation of all 84 tables in `public`."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        chars_written = f.write(ENTRY_TEXT)
    os.chmod(entry_path, 0o644)
    print(f"Wrote {chars_written} characters to {entry_path}")


if __name__ == "__main__":
    main()
