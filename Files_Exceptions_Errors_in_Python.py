from pathlib import Path
file_name = Path("sample.txt")

if file_name.exists():
    with open ("sample.txt", "rt") as fh:
        line1 = fh.readline().strip()
        line2 = fh.readline().strip()
        print("The content of the file are:")
        print(f" Line1: {line1}")
        print(f" Line2: {line2}")
else:
    print(" the file does not exist")