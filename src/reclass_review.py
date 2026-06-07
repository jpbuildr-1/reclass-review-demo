from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parents[1]
TRANSACTIONS_FILE = BASE_DIR / "data" / "sample_transactions.csv"
RULES_FILE = BASE_DIR / "data" / "reclass_rules.csv"
OUTPUT_FILE = BASE_DIR / "output" / "reclass_review_output.csv"


def load_csv(path):
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def normalize(value):
    return str(value or "").lower().strip()


def rule_matches_transaction(rule, transaction):
    search_text = " ".join([
        normalize(transaction.get("account")),
        normalize(transaction.get("account_name")),
        normalize(transaction.get("vendor")),
        normalize(transaction.get("description")),
    ])

    keywords = [keyword.strip().lower() for keyword in rule["keywords"].split("|")]

    for keyword in keywords:
        if keyword and keyword in search_text:
            return keyword

    return None


def review_transactions(transactions, rules):
    reviewed_rows = []

    for transaction in transactions:
        matches = []

        for rule in rules:
            matched_keyword = rule_matches_transaction(rule, transaction)

            if matched_keyword:
                matches.append({
                    "matched_keyword": matched_keyword,
                    "rule_name": rule["rule_name"],
                    "suggested_account": rule["suggested_account"],
                    "suggested_account_name": rule["suggested_account_name"],
                    "confidence": rule["confidence"],
                    "reason": rule["reason"],
                })

        if matches:
            for match in matches:
                reviewed_rows.append({
                    **transaction,
                    "review_status": "Flagged",
                    **match,
                })
        else:
            reviewed_rows.append({
                **transaction,
                "review_status": "No flag",
                "matched_keyword": "",
                "rule_name": "",
                "suggested_account": "",
                "suggested_account_name": "",
                "confidence": "",
                "reason": "",
            })

    return reviewed_rows


def write_output(rows, output_file):
    output_file.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "date",
        "property",
        "account",
        "account_name",
        "vendor",
        "description",
        "amount",
        "review_status",
        "matched_keyword",
        "rule_name",
        "suggested_account",
        "suggested_account_name",
        "confidence",
        "reason",
    ]

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    transactions = load_csv(TRANSACTIONS_FILE)
    rules = load_csv(RULES_FILE)

    reviewed_rows = review_transactions(transactions, rules)
    write_output(reviewed_rows, OUTPUT_FILE)

    flagged_count = sum(1 for row in reviewed_rows if row["review_status"] == "Flagged")
    total_count = len(transactions)

    print(f"Reviewed {total_count} transactions.")
    print(f"Flagged {flagged_count} transactions for reclass review.")
    print(f"Output created: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
