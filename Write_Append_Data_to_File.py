from pathlib import Path

file_name = Path("output.txt")

try:
    choice = input("1. Write  2. Append: ")

    mode = "w" if choice == '1' else "a"

    with open(file_name, mode) as fh:
        fh.write(input("Enter the text here: ") + "\n")

    print("Operation successful")

except Exception as e:
    print("Error:", e)
