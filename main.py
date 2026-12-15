import os

# Candidates considered: a surprise party for production with emergency
# lighting; Monday testifying at the incident review; Saturday promoted to
# incident commander; an out-of-office reply turned into fan fiction.
# The credit-card line won: a fresh metaphor, instant recognition, no padding.
ENTRY = (
    "Deploying on Friday is buying Monday a shortcut "
    "with a credit card that only accepts weekends."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
