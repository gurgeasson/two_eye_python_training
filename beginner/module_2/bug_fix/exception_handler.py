def first_line_safe(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            line = f.readline()
    except FileNotFoundError:
        return "File not found"
    return line
