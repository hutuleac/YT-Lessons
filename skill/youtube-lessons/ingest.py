#!/usr/bin/env python3
"""Fetch and clean a batch of shorts in one pass.

    python3 ingest.py <url|id> [<url|id> ...]
    python3 ingest.py --channel https://www.youtube.com/@mattpocockuk/shorts --limit 20
    python3 ingest.py --list   https://www.youtube.com/@mattpocockuk/shorts --limit 40

Writes `<id>.txt` (cleaned) and `<id>.en.srt` (raw) into --out, default ./_ingest, and prints
one `id | duration | channel | title | words` line per video so you can see what you got
before reading anything.

--list only prints what is on a channel, downloading nothing. Use it to pick before you fetch.

Batch ingestion is the whole point: extracting a note is cheap, fetching twenty transcripts by
hand is not.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

CLEAN = pathlib.Path(__file__).parent / "clean_transcript.py"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def vid(u):
    """Accept a full URL or a bare id."""
    m = re.search(r"(?:shorts/|watch\?v=|youtu\.be/)([\w-]{6,})", u)
    return m.group(1) if m else u.strip()


def listing(url, limit):
    r = run(["yt-dlp", "--flat-playlist", "--dump-json", "--playlist-end", str(limit), url])
    out = []
    for line in r.stdout.splitlines():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        out.append((d.get("id"), d.get("duration") or 0, d.get("title") or ""))
    return out


def fetch(v, outdir):
    meta = run(["yt-dlp", "--skip-download", "--print",
                "%(id)s\t%(duration)s\t%(channel)s\t%(title)s",
                f"https://www.youtube.com/watch?v={v}"])
    parts = (meta.stdout.strip().splitlines() or [""])[-1].split("\t")
    if len(parts) < 4:
        return None, f"{v}: no metadata (private, removed, or region-locked)"

    # English auto-captions often exist only as `en-orig` (the raw ASR track) while `en` 429s,
    # and a failed track aborts the whole call before --convert-subs runs. One call per track.
    srt = outdir / f"{v}.en.srt"
    for lang in ("en", "en-orig"):
        sub = run(["yt-dlp", "--skip-download", "--write-auto-sub", "--sub-lang", lang,
                   "--convert-subs", "srt", "--no-warnings",
                   f"https://www.youtube.com/watch?v={v}", "-o", str(outdir / "%(id)s.%(ext)s")])
        got = outdir / f"{v}.{lang}.srt"
        if got.exists():
            got.rename(srt)
            break
    if not srt.exists():
        return None, f"{v}: no English captions ({sub.returncode})"

    run([sys.executable, str(CLEAN), str(srt)])
    txt = outdir / f"{v}.en.txt"
    if not txt.exists():
        return None, f"{v}: transcript cleaning produced nothing"
    words = len(txt.read_text(encoding="utf-8").split())
    return (parts[0], parts[1], parts[2], parts[3], words), None


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--channel", help="fetch every short from a channel shorts URL")
    ap.add_argument("--list", dest="listonly", help="print a channel's shorts, download nothing")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--out", default="_ingest")
    a = ap.parse_args()

    if a.listonly:
        # --flat-playlist does not carry durations, so don't print a misleading 0s.
        for i, (v, _dur, title) in enumerate(listing(a.listonly, a.limit), 1):
            print(f"{i:3}. {v}  {title}")
        return 0

    outdir = pathlib.Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)

    targets = [vid(u) for u in a.urls]
    if a.channel:
        targets += [v for v, _, _ in listing(a.channel, a.limit)]
    if not targets:
        return ap.print_help() or 2

    ok, bad = [], []
    for v in dict.fromkeys(targets):  # de-dupe, keep order
        row, err = fetch(v, outdir)
        (bad if err else ok).append(err or row)

    print(f"\n{len(ok)} fetched into {outdir}/\n")
    for r in ok:
        print(f"  {r[0]}  {r[1]:>4}s  {r[2]}  |  {r[3][:58]}  ({r[4]} words)")
    if bad:
        print(f"\n{len(bad)} skipped:")
        for b in bad:
            print(f"  {b}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
