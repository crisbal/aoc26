import pathlib
import time


def read_raw(file: str) -> str:
    file_path = pathlib.Path(file)
    return file_path.read_text().strip()


def read_lines(file: str) -> list[str]:
    file_path = pathlib.Path(file)
    return [line.strip() for line in file_path.read_text().splitlines()]


def timeit(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        elapsed_time = end_time - start_time
        print(f"Execution time: {elapsed_time} seconds")
        return result

    return wrapper
