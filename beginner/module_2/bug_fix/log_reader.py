import sys

def read_logs(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()
        return lines
    except FileNotFoundError:
        print(f"file does not exist at {file_path}")
        sys.exit(1)

print(read_logs(""))
