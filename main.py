"""Write a one-line excuse for missing the 9 AM call."""

LINE = (
    "Sorry, I locked myself out taking the bins out and negotiated "
    "with my front door in my socks."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
