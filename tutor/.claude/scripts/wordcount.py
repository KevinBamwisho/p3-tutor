"""Count the visible words of a lesson the way the bench does, and show the length against a target.

Usage: python .claude/scripts/wordcount.py <lesson.html> [minutes]

Visible words are the whitespace-separated tokens with a letter or digit in the page's text, after dropping
everything inside <script>, <style>, <template> and <title>; the bench divides them by 150 to estimate minutes.
With minutes given, it also prints the target (minutes x 150), the percent of it, and the length ratio.
It prints the words of each <h2> section, so a short section can be found.
"""

import sys
from html.parser import HTMLParser

SKIP = {"script", "style", "template", "title"}
BLOCK = {
    "p", "div", "section", "article", "header", "footer", "main", "aside", "nav", "h1", "h2", "h3", "h4", "h5", "h6",
    "li", "ul", "ol", "dl", "dt", "dd", "tr", "td", "th", "table", "pre", "blockquote", "figure", "figcaption", "br", "hr",
    "details", "summary",
}


class Counter(HTMLParser):
    """Collects the visible text of each <h2> section; a block tag ends a word, an inline tag does not."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = []
        self.names = ["(before the first h2)"]
        self.texts = [[]]

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip.append(tag)
        if tag == "h2" and not self.skip:
            self.names.append("")
            self.texts.append([])
        if tag in BLOCK:
            self.texts[-1].append("\n")

    def handle_endtag(self, tag):
        if self.skip and tag == self.skip[-1]:
            self.skip.pop()
        if tag in BLOCK:
            self.texts[-1].append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.texts[-1].append(data)


def words(text):
    return sum(1 for token in text.split() if any(ch.isalnum() for ch in token))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        parser = Counter()
        parser.feed(f.read())
        parser.close()
    counts = []
    for name, parts in zip(parser.names, parser.texts):
        text = "".join(parts)
        title = name or " ".join(text.split())[:60]
        counts.append((title, words(text)))
    total = sum(n for _, n in counts)
    print(f"file: {path}")
    print(f"visible words: {total}")
    print(f"estimated minutes (words / 150): {total / 150:.1f}")
    if len(sys.argv) > 2:
        minutes = float(sys.argv[2])
        target = minutes * 150
        print(f"asked for {minutes:g} minutes: target {target:g} words")
        print(f"percent of target: {100 * total / target:.0f}%")
        print(f"length ratio: {total / 150 / minutes:.2f} (the bench wants 0.6 to 1.5)")
        if total < 0.9 * target:
            print(f"SHORT: {int(0.9 * target) - total} words under the 90 percent line")
        elif total > 1.2 * target:
            print(f"LONG: {total - int(1.2 * target)} words over the 120 percent line")
        else:
            print("OK: between 90 and 120 percent of the target")
    print("words by section (the heading's own words included):")
    for title, n in counts:
        if n:
            print(f"  {n:5d}  {title}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
