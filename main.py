import os

LINE = (
    "Mayo thinly outside two thick sourdough slices, fill with 40g grated "
    "sharp cheddar and 30g mozzarella, cook low 4 minutes a side, lidding "
    "minute one so the center melts before the crust crisps."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
