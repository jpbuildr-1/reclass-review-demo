# Reclass Review Demo

A small Python demo that reviews accounting transactions and flags possible reclasses based on configurable rules.

This project models a common accounting workflow problem:

- Transaction data gets exported from one system
- Someone reviews the details manually
- Coding issues are found late in the close process
- The team spends extra time correcting entries after the fact

The script turns that manual review into a repeatable process. It scans transaction descriptions and account names, applies review rules, and creates an output file with suggested reclass accounts, confidence levels, and explanations.

## What this demonstrates

- Workflow automation
- Accounting data review
- Rule-based classification
- Data mapping
- Exception reporting
- Python file processing

## Files

```text
data/sample_transactions.csv    # Fake accounting transaction export
data/reclass_rules.csv          # Configurable review rules
src/reclass_review.py           # Python script
output/reclass_review_output.csv # Generated review file
```

## How it works

The script reads a transaction export and a rules file.

Each rule includes:

- Keywords to search for
- Suggested account
- Suggested account name
- Confidence level
- Explanation

If a transaction description or account name contains one of the keywords, the transaction is flagged for review.

## Run the demo

From the project folder:

```bash
python src/reclass_review.py
```

The script will create:

```text
output/reclass_review_output.csv
```

## Example use case

A transaction coded to repairs and maintenance may include words like "water heater" or "HVAC". The script flags it for review and suggests that the accounting team check whether it should be reclassed to a capital expense account.

This does not automatically post journal entries. It creates a review file so the accounting team can make the final decision.
