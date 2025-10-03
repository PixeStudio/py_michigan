def read_lines(path: str):
    with open(path, encoding="utf-8") as f:
        return f.readlines()
    
def main():
    path = input("Enter file name: ").strip() or "1/shopping.txt"
    lines = read_lines(path)
    print(f"Loaded {len(lines)} lines")
    counts = {}
    total = 0.0
    for l in lines:
        parts = l.split()
        if len(parts) != 2:
            continue
        price = float(parts[1])
        total += price
        product = parts[0]
        counts[product] = counts.get(product, 0) + 1
    print("Total spent: ", round(total, 2))
    print(counts)

    best_product, best_count = max(counts.items(), key=lambda kv: kv[1])
    print("Most bought: ", best_product, best_count)

    top3 = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:3]
    print("Top 3 products: ")
    for product, cnt in top3:
        print(product, cnt)

if __name__ == "__main__":
    main()