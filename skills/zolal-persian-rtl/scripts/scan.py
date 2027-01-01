#!/usr/bin/env python3
"""Find likely AI-look tells in UI code. Reads files only. Hits are leads, not proof.

Usage: python3 scan.py <file-or-folder> [...]
"""
import re
import sys
from pathlib import Path

EXT = {".html", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro"}
SKIP = {"node_modules", "dist", "build", "vendor", "coverage"}

# rule code, label, pattern. P rules run only on RTL files, P11 only on Persian ones.
RULES = [
    ("C3", "colored edge stripe", r"border-(?:left|right|inline-start)\s*:\s*[2-9]px|\bborder-[lrs]-(?:[248]|\[)"),
    ("C1", "gradient or glow", r"(?:linear|radial|conic)-gradient\(|\bbg-(?:gradient|linear)-to-|\bbg-clip-text\b|\bblur-[23]xl\b|\bshadow-\[0_0_"),
    ("C2", "emoji", "[\U0001F300-\U0001FAFF\u2705\u26A1\u2B50]"),
    ("C6", "pulsing element", r"\banimate-(?:pulse|ping)\b"),
    ("C4", "tracked or uppercase label", r"text-transform\s*:\s*uppercase|\btracking-wide(?:r|st)?\b"),
    ("W4", "vague button", r">\s*(?:Submit|OK|Confirm|Click here|Learn more|تأیید|تایید|ارسال)\s*[→←]?\s*<"),
    ("I4", "sparkle icon", r"\bIconSparkles?\b|<Sparkles?\b|✨"),
    ("W2", "hype word", r"\b(?:seamless(?:ly)?|effortless(?:ly)?|supercharge|elevate|unleash|AI-powered)\b|بی‌نظیر|هوشمندترین"),
    ("W3", "vague error", r"\bOops\b|something went wrong|اوپس|خطایی رخ داد"),
    ("I5", "arrow on link or button", r"[→←]\s*</(?:a|button|Link|Button)>"),
    ("B9", "scroll fade or transition all", r"\bwhileInView\b|\bdata-aos\b|\btransition-all\b|transition\s*:\s*all\b"),
    ("C8", "decorative number", r">\s*0[1-9]\s*(?:/|\.|//)?\s*<|padStart\(\s*2\s*,"),
    ("C9", "grid or dot background", r"1px\s*,\s*transparent\s+(?:1px|0)|\bbg-(?:grid|dot)-"),
    ("I2", "default beige or clay", r"#(?:F4F1EA|FAF7F2|F5F0E8|FDFBF7|D97757)\b"),
    ("B18", "error style before the user acts", r":invalid\b|(?<![\w-])invalid:(?:border|text|bg|ring|outline)"),
    ("B8", "success toast", r"\btoast\.success\("),
    ("W7", "separator characters", r"\S\s[·•|]\s[^\s|]+[^<>{}()=;]*<"),
    ("W1", "greeting title", r"Welcome back|خوش (?:برگشت|آمد)ی"),
    ("P2", "physical side in RTL file", r"(?:margin|padding)-(?:left|right)\s*:|text-align\s*:\s*(?:left|right)|(?<![\w-])(?:ml|mr|pl|pr)-(?:\d|\[)|\btext-(?:left|right)\b"),
    ("P4", "letter spacing in RTL file", r"letter-spacing\s*:\s*-?(?:0?\.\d*[1-9]|[1-9])|\btracking-(?!normal)\w+"),
    ("P16", "dir=auto on a table cell", r"<t[dh]\b[^>]*\bdir=[\"']auto"),
    ("P18", "background fixed to the right", r"background(?:-position)?\s*:[^;]*\bright\b|\bbg-right\b"),
    ("P11", "Arabic ي or ك, or Arabic digits", r"[يك٤٥٦]"),
]
RULES = [(n, label, re.compile(p, re.I)) for n, label, p in RULES]
RTL = re.compile(r"[\u0600-\u06FF]|dir=[\"']rtl|direction\s*:\s*rtl")


def files(targets):
    for t in map(Path, targets):
        if t.is_file():
            yield t
        elif t.is_dir():
            for p in sorted(t.rglob("*")):
                parts = p.relative_to(t).parts
                if p.suffix in EXT and p.is_file() and not any(x in SKIP or x.startswith(".") for x in parts):
                    yield p
        else:
            sys.exit(f"Not found: {t}")


def main(targets):
    if not targets or targets[0] in ("-h", "--help"):
        print(__doc__)
        return
    hits = scanned = 0
    for path in files(targets):
        scanned += 1
        text = path.read_text(encoding="utf-8", errors="replace")
        rtl = bool(RTL.search(text))
        persian = bool(re.search(r"[پچژگیک]|lang=[\"']fa", text))
        for no, line in enumerate(text.splitlines(), 1):
            if len(line) > 5000:  # minified
                continue
            for num, label, rx in RULES:
                if (num[0] == "P" and not rtl) or (num == "P11" and not persian):
                    continue
                m = rx.search(line)
                if m:
                    hits += 1
                    print(f"{path}:{no}  [{num}] {label}: {m.group(0).strip()[:60]}")
    print(f"\n{hits} leads in {scanned} files. Check each one on the screen.")


if __name__ == "__main__":
    main(sys.argv[1:])
