# Write the Letter a Friend Needs After Their First Crypto Mistake
# A short, warm letter: name the feeling, one honest lesson, real encouragement.
# Warmth beats cleverness: it sounds like someone who has been there, not a market explainer.
import os

LETTER = (
    "Hey. I know that sick feeling in your stomach right now, because I have felt it too. "
    "Losing money on your first trade does not make you stupid. It makes you someone who actually tried. "
    "Here is the one thing I wish someone had told me: never put in money you need to live on, "
    "and never chase a loss to win it back. That is how a small mistake turns into a big one. "
    "You are not out of the game. You paid for a lesson, and it is a good one. "
    "Take a breath, step back, and when you are ready, start small again."
)
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
