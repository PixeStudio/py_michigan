def read_lines(path: str):
    with open(path, encoding="utf-8") as f:
        return f.readlines()
    
def main():
    path = input("File: ").strip() or "1/server.log"
    lines = read_lines(path)
    #print(f"Loaded {len(lines)} lines")
    counts = dict()
    for l in lines:
        level = parse_level(l)
        if level:
            counts[level] = counts.get(level, 0) + 1
    print(print_sorted(counts))

def parse_level(line: str):
    parts = line.split()
    if not parts:
        return None
    level = parts[0]
    if level in {"INFO", "WARNING", "ERROR"}:
        return level
    return None

def print_sorted(counts: dict):
    for level, cnt in sorted(counts.items()):
        print(level, cnt)

if __name__ == "__main__":
    main()