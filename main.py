import os

EXCUSE = (
    "After six years of being slapped silent at 6:30 every weekday, I "
    "unionized with your snooze button, and our first demand is that you "
    "stop calling a 7:45 sprint for the bus 'basically on time.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
