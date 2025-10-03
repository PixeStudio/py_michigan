def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.readlines()
    
def main():
    path = input("File: ").strip() or "1/access.log"
    lines = read_lines(path)
    for l in lines[:3]:
        print(parse_access(l))
    
    status_counts = dict()

    for l in lines:
        parsed = parse_access(l)
        if not parsed:
            continue
        method, path, status = parsed
        status_counts[status] = status_counts.get(status, 0) + 1
    print(status_counts)

def parse_access(line):
    parts = line.split('"')
    if len(parts) < 3:
        return None
    req_parts = parts[1].split()
    if len(req_parts) < 2:
        return None
    
    method = req_parts[0]
    path = req_parts[1]
    status = parts[2].strip().split()[0]

    return (method, path, status)





if __name__ == "__main__":
    main()