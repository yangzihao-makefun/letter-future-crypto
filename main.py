import os

# A letter, not an essay: one moment, one lesson, one keepsake.
# The moment is buying the top because a stranger was certain.
# The cost is named plainly, without self-pity or advice lists.
# It ends with something the future self can actually hold.
# Revised: kept the letter, sharpened the closing rule.
TEXT = """Dear future me,

Remember the night I bought the top because a stranger on the internet
sounded certain. I did not lose money to the market that night; I lost
it to borrowed conviction. The chart was never the problem. The problem
was that I wanted someone else to be brave for me.

So here is the only rule I am leaving you: if you cannot explain, in
one sentence of your own, why you own a thing and what would make you
sell it, you do not own an investment. You own a mood with a ticker.

Be slower than your fear and slower than your greed. The money comes
back. The years you spend refreshing a price do not.

With love from the version of you who learned it the expensive way."""


def entry_text():
    return TEXT


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
