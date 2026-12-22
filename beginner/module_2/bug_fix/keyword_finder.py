def find_errors(lines):
    error_lines = []
    for line in lines:
        if "ERROR" in line:
            error_lines.append(line)
    return error_lines

my_lines = ["2025-08-11 00:02:15 [INFO] Backup job started successfully.",
            "2025-08-11 00:03:00 [DEBUG] Checking available disk space...",
            "2025-08-11 00:03:02 [INFO] Disk space available: 245GB",
            "2025-08-11 00:05:44 [WARNING] High memory usage detected: 87%",
            "2025-08-11 00:06:01 [ERROR] Failed to connect to database: Connection timed out]"]

print(find_errors(my_lines))