#!/usr/bin/env python3
"""
Generate plain-text sidecars for every .docx in the corpus, so git can DIFF them.

WHY THIS EXISTS
    A .docx is a ZIP. Git stores it as an opaque binary blob: you get history
    (the bytes are safe) but no readable change tracking -- you cannot see WHAT
    moved between CurrentNewTheoryV_6 and V_7. The sidecars fix that. They are
    derived, never authoritative: the .docx is the document, the sidecar is the
    lens. Regenerate any time; `git diff _sidecars/` is then a real prose diff.

    This is the CO's own established pattern -- every IAM_* document in
    Desktop/KV260-scan15 ships as an .md + .docx pair for exactly this reason.

TWO TRAPS THIS HANDLES, BOTH MEASURED ON THIS CORPUS
    1. `grep` over a real .docx returns 0 SILENTLY (it is a zip, not text).
    2. SEVEN files in CurrentNewTheoryV_7(Dynamo) are NAMED .docx but are plain
       UTF-8 text -- so a zip-only extractor skips them, also silently. Each fix
       defeats the other, so this tool tries BOTH routes per file and PRINTS ITS
       OWN DENOMINATOR. A run that cannot state "N walked, M written, K failed"
       is not a measurement.

    Also: read EVERY word/*.xml part, not just document.xml, or footnotes,
    endnotes, comments and footers are invisible.
"""
import os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT  = os.path.join(ROOT, "_sidecars")
SKIP_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", ".idea", ".Xil",
             "_sidecars", "dist", "build"}

TAG   = re.compile(r"<[^>]+>")
PARA  = re.compile(r"</w:p>")
BREAK = re.compile(r"<w:(?:br|tab)\b[^>]*/?>")

def from_zip(path):
    """Real .docx: concatenate the text of every word/*.xml part."""
    with zipfile.ZipFile(path) as z:
        parts = sorted(p for p in z.namelist()
                       if p.startswith("word/") and p.endswith(".xml"))
        if not parts:
            raise ValueError("zip with no word/*.xml parts")
        out = []
        for p in parts:
            raw = z.read(p).decode("utf8", "replace")
            raw = BREAK.sub(" ", raw)
            raw = PARA.sub("\n", raw)          # paragraph boundaries survive
            out.append(f"\n<!-- part: {p} -->\n" + TAG.sub("", raw))
        return "".join(out)

def from_text(path):
    """Mislabelled .docx that is actually plain text."""
    with open(path, encoding="utf8", errors="replace") as fh:
        data = fh.read()
    if "\x00" in data[:4096]:
        raise ValueError("binary, not text")
    return data

def tidy(s):
    s = s.replace("\r\n", "\n").replace("\xa0", " ")
    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip() + "\n"

def main():
    walked = written = unchanged = 0
    failed, routes = [], {"zip": 0, "text": 0}

    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if not fn.lower().endswith(".docx"):
                continue
            src = os.path.join(dirpath, fn)
            walked += 1
            text, route, err = None, None, None
            for name, fn_ in (("zip", from_zip), ("text", from_text)):
                try:
                    text, route = fn_(src), name
                    break
                except Exception as e:
                    err = f"{name}: {e}"
            if text is None:
                failed.append((os.path.relpath(src, ROOT), err))
                continue
            routes[route] += 1

            rel = os.path.relpath(src, ROOT)
            dst = os.path.join(OUT, rel + ".md")
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            body = (f"<!-- DERIVED SIDECAR. Not authoritative; the .docx is.\n"
                    f"     source: {rel}\n"
                    f"     route:  {route}\n"
                    f"     regenerate: python3 tools/extract_sidecars.py -->\n\n"
                    + tidy(text))
            prev = None
            if os.path.exists(dst):
                with open(dst, encoding="utf8") as fh:
                    prev = fh.read()
            if prev == body:
                unchanged += 1
                continue
            with open(dst, "w", encoding="utf8") as fh:
                fh.write(body)
            written += 1

    print(f"walked   {walked:4d} .docx")
    print(f"  via zip  {routes['zip']:4d}   via text {routes['text']:4d}   "
          f"<- BOTH routes used; a zip-only tool would miss the second number")
    print(f"written  {written:4d}   unchanged {unchanged:4d}   failed {len(failed):4d}")
    for rel, err in failed:
        print(f"  !! UNREADABLE  {rel}  ({err})")
    if walked == 0:
        print("!! walked 0 files -- the walk itself is broken, not the corpus")
        return 2
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
