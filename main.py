import os

# Draft: the smart-fridge version was funny, but the causal link to being
# late was weak (why would breakfast trap you?). The smart lock fixes that:
# you physically cannot leave home until the update's terms are accepted.
LINE = (
    "Sorry I'm late: my smart lock updated overnight and now wants me "
    "to accept new terms before leaving home."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
