from collections import defaultdict
import csv
import sys


def load_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["sku", "name", "qty"]:
            raise ValueError("Expected columns: sku,name,qty")
        rows = []
        for row in reader:
            sku, name = (row["sku"] or "").strip(), (row["name"] or "").strip()
            if not sku or not name:
                raise ValueError("Empty SKU or name")
            qty = int(row["qty"] or "")
            if qty < 0:
                raise ValueError("Negative quantity")
            rows.append((sku, name, qty))
        return rows


def aggregate(rows):
    totals = defaultdict(int)
    for sku, name, qty in rows:
        totals[sku, name] += qty
    return [(sku, name, qty) for (sku, name), qty in sorted(totals.items())]


def build_report(source, target):
    result = aggregate(load_rows(source))
    with open(target, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["sku", "name", "qty"])
        writer.writerows(result)
    return result


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python report.py input.csv output.csv")
    try:
        build_report(sys.argv[1], sys.argv[2])
    except (OSError, ValueError) as error:
        sys.exit(f"Error: {error}")
    print(f"Report saved: {sys.argv[2]}")
