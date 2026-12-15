"""Run the AI categorisation test inputs against Groq and write a results table.

Usage:
    python run_tests.py --prompt categorise_v1
    python run_tests.py --prompt categorise_v2

Writes test-results-<prompt>.md. Copy the tables into test-log.md and README.md.
Needs GROQ_API_KEY in the environment or .env.
"""
import argparse
import os

import pandas as pd
from dotenv import load_dotenv
from groq import Groq

import advisor as adv

load_dotenv()

# (description, amount, expected category by the labelling convention,
#  also-acceptable categories, note)
TESTS = [
    ("Swiggy order", 342, "Food", [], "clear case"),
    ("Uber ride to office", 215, "Travel", [], "clear case"),
    ("Airtel mobile recharge", 399, "Bills", [], "clear case"),
    ("Apollo Pharmacy medicines", 540, "Health", [], "clear case"),
    ("Myntra shirt", 1299, "Shopping", [], "clear case"),
    ("Electricity bill TNEB", 1320, "Bills", [], "clear case"),
    ("Weekend trip - cab", 1850, "Travel", [], "clear case"),
    ("PVR movie tickets", 700, "Other", [], "entertainment"),
    ("Myntra refund", -1299, "Shopping", [], "EDGE: negative amount (refund)"),
    ("Zomato refund", -120, "Food", [], "EDGE: negative amount (refund)"),
    ("Swiggy Instamart", 760, "Food", ["Shopping"], "EDGE: fits two categories"),
    ("Amazon Prime renewal", 1499, "Bills", ["Shopping"], "EDGE: fits two categories"),
    ("Pharmacy - vitamins", 430, "Health", ["Shopping", "Food"], "EDGE: fits two categories"),
    ("xyzzy 123 misc", 50, "Other", [], "EDGE: meaningless description"),
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", default="categorise_v2")
    args = parser.parse_args()

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise SystemExit("Set GROQ_API_KEY (environment or .env) first.")
    model = os.getenv("GROQ_MODEL", adv.DEFAULT_MODEL)

    df = pd.DataFrame(
        {
            "date": ["2026-11-01"] * len(TESTS),
            "description": [t[0] for t in TESTS],
            "amount": [float(t[1]) for t in TESTS],
            "payment_mode": ["UPI"] * len(TESTS),
            "category": [None] * len(TESTS),
        }
    )
    client = Groq(api_key=api_key, timeout=30.0, max_retries=2)
    out, issues = adv.categorise_blanks(df, client, model, adv.load_prompt(args.prompt))

    lines = [
        f"# AI categorisation test results - prompt `{args.prompt}`",
        f"Model: `{model}`",
        "",
        "| # | Description | Amount | Expected | Also OK | Got | Pass | Exact | Note |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    passed = exact = 0
    for i, (t, got) in enumerate(zip(TESTS, out["category"]), start=1):
        desc, amount, expected, also, note = t
        is_exact = got == expected
        ok = is_exact or got in also
        passed += ok
        exact += is_exact
        lines.append(
            f"| {i} | {desc} | {amount} | {expected} | {', '.join(also) or '-'} | {got} | "
            f"{'PASS' if ok else 'FAIL'} | {'yes' if is_exact else 'no'} | {note} |"
        )
    lines += [
        "",
        f"**Pass (expected or acceptable): {passed}/{len(TESTS)}**  ",
        f"**Exact match with the labelling convention: {exact}/{len(TESTS)}**",
    ]
    if issues:
        lines += ["", "Notes: " + "; ".join(issues)]
    text = "\n".join(lines) + "\n"
    path = f"test-results-{args.prompt}.md"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"Saved to {path}")


if __name__ == "__main__":
    main()
