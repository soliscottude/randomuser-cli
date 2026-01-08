import requests

import logging

import argparse
import csv
import json
from pathlib import Path


def save_json(path: Path, data: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def save_csv(path: Path, rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def extract_simple_rows(data: dict):
    rows = []
    for u in data.get("results", []):
        name = u["name"]
        rows.append(
            {
                "full_name": f"{name['first']} {name['last']}",
                "email": u.get("email", ""),
                "country": u.get("location", {}).get("country", ""),
            }
        )
    return rows


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

file_handler = logging.FileHandler("app.log", encoding="utf-8")
file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)

URL = "https://randomuser.me/api/"


def fetch_users(results: int = 1):
    try:
        res = requests.get(URL, params={"results": results}, timeout=10)
        res.raise_for_status()
        logger.info("Successfully fetched %d users", results)
        return res.json()
    except requests.exceptions.Timeout:
        logger.error("Request timed out")
        raise
    except requests.exceptions.HTTPError as e:
        logger.error("HTTP error occurred: %s", e)
        raise
    except requests.exceptions.RequestException as e:
        logger.error("Network request failed: %s", e)
        raise


def main():
    parser = argparse.ArgumentParser(description="RandomUser CLI Tool")
    parser.add_argument("--count", type=int, default=5, help="Number of users to fetch")
    parser.add_argument(
        "--nat", type=str, default=None, help="Nationality filter (e.g. us, gb, au, nz)"
    )
    parser.add_argument(
        "--out", type=str, default="outputs/users.csv", help="CSV output path"
    )
    parser.add_argument(
        "--raw", type=str, default="outputs/raw.json", help="Raw JSON output path"
    )
    args = parser.parse_args()

    logger.info("Starting fetch: count=%d nat=%s", args.count, args.nat)

    data = fetch_users(results=args.count)
    rows = extract_simple_rows(data)

    save_json(Path(args.raw), data)
    save_csv(Path(args.out), rows)

    logger.info("Saved %d users", len(rows))
    logger.info("CSV: %s", args.out)
    logger.info("JSON: %s", args.raw)


if __name__ == "__main__":
    main()
