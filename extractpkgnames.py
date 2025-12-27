INPUT = "simple.html"
OUTPUT = "pip.txt"


def extract_packages(input_file, output_file):
    with (
        open(input_file, "r", encoding="utf-8", errors="ignore") as f,
        open(output_file, "w", encoding="utf-8") as out,
    ):
        write = out.write

        for line in f:
            line = line.strip()
            if "<a " not in line:
                continue

            # Look for the inner text between > and <
            start = line.find(">")
            if start == -1:
                continue
            end = line.find("<", start + 1)
            if end == -1:
                continue

            pkg = line[start + 1 : end].strip()
            if pkg:
                write(pkg + "\n")


extract_packages(INPUT, OUTPUT)
print("Completed.")
