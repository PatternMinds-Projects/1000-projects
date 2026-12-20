import csv
import json
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "data" / "projects.json"
CSV_PATH = ROOT / "data" / "projects.csv"

REQUIRED_FIELDS = [
    "id",
    "track",
    "difficulty",
    "title",
    "problem_statement",
    "key_methods",
    "deliverable",
    "dataset_name",
    "dataset_url",
]

EXPECTED_TRACKS = {
    "Quantitative Finance",
    "Machine Learning",
    "Actuarial Science",
    "Operations Research",
}

def check_url(url: str):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            status = resp.getcode()
            chunk = resp.read(4096).decode("utf-8", errors="ignore")
            m = re.search(r"<title>([^<]+)</title>", chunk, re.I)
            title = m.group(1).strip() if m else ""
            ok = status == 200 and "404" not in title.lower() and "page not found" not in title.lower()
            return (url, ok, status, title[:60])
    except urllib.error.HTTPError as e:
        return (url, False, e.code, str(e)[:60])
    except Exception as e:
        try:
            import subprocess
            cp = subprocess.run(
                ["curl", "-sL", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "20", url],
                capture_output=True, text=True, check=False
            )
            code = int(cp.stdout.strip() or "0")
            if code == 200:
                return (url, True, 200, "verified via curl")
            return (url, False, code, str(e)[:60])
        except Exception:
            return (url, False, "ERR", str(e)[:80])

def main():
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        json_rows = json.load(f)

    with open(CSV_PATH, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        csv_fields = reader.fieldnames
        csv_rows = list(reader)

    assert csv_fields == REQUIRED_FIELDS, f"CSV header mismatch: {csv_fields}"
    assert len(json_rows) == 1000, f"JSON count mismatch: {len(json_rows)}"
    assert len(csv_rows) == 1000, f"CSV count mismatch: {len(csv_rows)}"
    assert json_rows == csv_rows, "JSON and CSV contents differ!"

    ids = set()
    titles = set()
    statements = set()
    track_counts = Counter()
    track_diff_counts = Counter()

    for row in json_rows:
        for k in REQUIRED_FIELDS:
            v = row.get(k)
            assert isinstance(v, str) and v.strip(), f"Empty field {k} in {row.get('id')}"
        ids.add(row["id"])
        titles.add(row["title"].strip().lower())
        statements.add(row["problem_statement"].strip().lower())
        track_counts[row["track"]] += 1
        track_diff_counts[(row["track"], row["difficulty"])] += 1

    assert len(ids) == 1000, f"Duplicate IDs found: {len(ids)}"
    assert len(titles) == 1000, f"Duplicate titles found: {len(titles)}"
    assert len(statements) == 1000, f"Duplicate problem statements found: {len(statements)}"
    assert set(track_counts.keys()) == EXPECTED_TRACKS, f"Track mismatch: {track_counts}"

    for t in sorted(EXPECTED_TRACKS):
        assert track_counts[t] == 250, f"{t} count != 250: {track_counts[t]}"
        assert track_diff_counts[(t, "Easy")] == 80, f"{t} Easy != 80"
        assert track_diff_counts[(t, "Intermediate")] == 90, f"{t} Intermediate != 90"
        assert track_diff_counts[(t, "Difficult")] == 80, f"{t} Difficult != 80"

    print("STRUCTURAL VERIFICATION PASSED:")
    print(f"  Total projects: {len(json_rows)}")
    print(f"  Unique IDs: {len(ids)} | Unique Titles: {len(titles)} | Unique Problem Statements: {len(statements)}")
    for t in sorted(EXPECTED_TRACKS):
        print(f"  {t}: 250 (Easy={track_diff_counts[(t,'Easy')]}, Intermediate={track_diff_counts[(t,'Intermediate')]}, Difficult={track_diff_counts[(t,'Difficult')]})")

    unique_urls = sorted(set(r["dataset_url"] for r in json_rows))
    direct_urls = [u for u in unique_urls if "?search=" not in u]
    search_urls = [u for u in unique_urls if "?search=" in u]
    print(f"\nVERIFYING {len(unique_urls)} UNIQUE DATASET URLS ({len(direct_urls)} direct, {len(search_urls)} Kaggle search)...")

    failed = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(check_url, u): u for u in unique_urls}
        for fut in as_completed(futs):
            res = fut.result()
            if not res[1]:
                failed.append(res)

    print(f"URL VERIFICATION COMPLETE: {len(unique_urls) - len(failed)}/{len(unique_urls)} returned HTTP 200.")
    if failed:
        print("FAILED URLS:")
        for u, ok, code, msg in sorted(failed):
            print(f"  [{code}] {u} ({msg})")
        sys.exit(1)
    else:
        print("ALL DATASET URLS VERIFIED REACHABLE (ZERO 404s).")

if __name__ == "__main__":
    main()
