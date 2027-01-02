from pathlib import Path

file_path = r"D:\Python +AI learning\foundation of python\AI_Agent\app.log"
# print(Path(file_path).read_text("utf-8"))

levels = ("INFO", "WARNING", "ERROR", "DEBUG")

def read_log_file(path):
    return Path(path).read_text("utf-8")

def count_log_levels(text):
    counter = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "DEBUG": 0
    }
    for line in text.splitlines():
        tokens = line.split()
        for level in levels:
            if level in tokens:
                counter[level] += 1
    # print("\nLog Level Counts:")
    # print("\n")
    # print(counter)

text = read_log_file(file_path)
count_log_levels(text)

  
