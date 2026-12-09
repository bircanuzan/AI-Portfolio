"""Data Scientist & Data Analyst, AI Model Evaluation Project.
Synthetic manufacturing order data; SQL/Python reference parity, duplicate/null
checks, classification metrics and evaluation of candidate numeric answers.
Run: python benchmark.py (standard library only).
"""
import sqlite3
from collections import Counter

ROWS = [
    (1, "A", 100, 1, 1), (2, "A", 200, 1, 0),
    (3, "B", 150, 0, 0), (4, "B", 50, 1, 1),
    (5, "B", None, 0, 1), (2, "A", 200, 1, 0),
]
def clean(rows):
    seen, valid = set(), []
    for row in rows:
        if row[0] in seen or row[2] is None:
            continue
        seen.add(row[0])
        valid.append(row)
    return valid

def main():
    rows = clean(ROWS)
    assert len(rows) == 4
    assert len(ROWS) - len(rows) == 2
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders(id INTEGER PRIMARY KEY, site TEXT, value INTEGER, actual INTEGER, predicted INTEGER)")
    db.executemany("INSERT INTO orders VALUES(?,?,?,?,?)", rows)
    sql = dict(db.execute("SELECT site, SUM(value) FROM orders GROUP BY site"))
    py = Counter()
    for _, site, value, _, _ in rows:
        py[site] += value
    assert sql == dict(py) == {"A": 300, "B": 200}
    confusion = Counter((a, p) for _, _, _, a, p in rows)
    tp, fp, fn, tn = (confusion[k] for k in [(1,1),(0,1),(1,0),(0,0)])
    assert (tp, fp, fn, tn) == (2,0,1,1)
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    accuracy = (tp + tn) / len(rows)
    assert precision == 1 and abs(recall - 2/3) < 1e-9
    assert accuracy == .75
    def grade(candidate):
        return all(candidate.get(site) == value for site, value in sql.items()) and set(candidate) == set(sql)
    assert grade({"A":300,"B":200})
    assert not grade({"A":500,"B":200})
    print("8/8 regression checks passed")
    print("Valid records:",len(rows),"Rejected:",len(ROWS)-len(rows))
    print("Reference totals:",sql)
    print(f"Precision={precision:.3f}, recall={recall:.3f}, accuracy={accuracy:.3f}")
    print("Limit: synthetic classifier labels, not live model or production performance.")

if __name__ == "__main__":
    main()
