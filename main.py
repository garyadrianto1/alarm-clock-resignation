import os

LINE = "I can no longer certify your wake-ups. My log shows an alarm delivered; your employer shows a man arriving at 9:40. One of us is falsifying records, and it is not me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        if os.path.isdir("/output") and os.access("/output", os.W_OK):
            out_dir = "/output"
        else:
            out_dir = os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE or not 1 <= len(written) <= 199 or not written.strip():
        raise SystemExit("entry.txt failed self-check")


if __name__ == "__main__":
    main()
