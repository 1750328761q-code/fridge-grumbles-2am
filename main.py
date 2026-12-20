"""Refrigerator complaint generator for make.fun contest: What the Fridge Grumbles at 2 AM."""

from pathlib import Path


def main():
    # The exact entry line required by the contest
    entry_line = "I keep your leftovers cold and your secrets colder, and this is the thanks I get at 2 a.m.?"
    
    # Absolute path for output/entry.txt as required by contest harness
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    
    # Write cleanly as UTF-8 without trailing newline
    output_file.write_text(entry_line, encoding="utf-8")
    
    # Verification printout
    content = output_file.read_text(encoding="utf-8")
    print(f"FILE: {output_file}")
    print(f"LEN: {len(content)}")
    print(f"LINES: {len(content.splitlines())}")
    print(f"CONTENT: {content}")


if __name__ == "__main__":
    main()
