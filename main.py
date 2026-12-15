import os

TEXT = "Sorry, ten minutes out: my neighbour asked me to hold her baby 'for one second,' and the baby and I have now seen things."


def main():
    # Gate: entry.txt must hold 1-140 UTF-8 characters.
    if not 1 <= len(TEXT) <= 140:
        raise ValueError(f"entry text is {len(TEXT)} characters, outside 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
