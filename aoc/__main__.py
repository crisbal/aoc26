import argparse
import datetime
import importlib
import pathlib


def init(day: int | None):
    if day is None:
        today = datetime.date.today()
        day = today.day
    THIS_DIR = pathlib.Path(__file__).parent
    TEMPLATE_FILE = THIS_DIR / "template.py"
    day_file = THIS_DIR / f"day{day:02d}.py"
    if day_file.exists():
        raise FileExistsError(f"File {day_file} already exists.")
    # Update the day number in the copied file
    content = TEMPLATE_FILE.read_text().replace("dayNN", f"day{day:02d}")
    day_file.write_text(content)

    INPUT_DIR = THIS_DIR.parent / "inputs"
    EXAMPLE_DIR = THIS_DIR.parent / "examples"
    input_file = INPUT_DIR / f"day{day:02d}.txt"
    example_file = EXAMPLE_DIR / f"day{day:02d}.txt"
    # Create input and example files if they don't exist
    input_file.touch(exist_ok=True)
    example_file.touch(exist_ok=True)


def run(day: int | None):
    if day is None:
        today = datetime.date.today()
        day = today.day
    day_module_name = f"aoc.day{day:02d}"
    day_module = importlib.import_module(day_module_name)
    print(f"Running {day_module_name}...")
    day_module.main()


def main():
    parser = argparse.ArgumentParser(description="AOC26 CLI")
    parser.add_argument(
        "command",
        nargs="?",
        choices=["init", "run"],
        help="Command to execute",
        default="run",
    )
    parser.add_argument(
        "day", nargs="?", type=int, help="Day number (1-25)", default=None
    )
    args = parser.parse_args()

    if args.command == "init":
        init(args.day)
    elif args.command == "run":
        run(args.day)


if __name__ == "__main__":
    main()
