#!/usr/bin/env python3
"""Angel Automation (VYOMRIX DIGITAL) — ek command se poora din ka auto plan.

Reuse: saare drafts existing scripts/generate.py se subprocess karke laata hai.
Duplicated bada template code yahan nahi hai. Bina API key ke template fallback
(generate.py ka), --llm groq/openai ho to wahi flag generate.py ko pass hota hai;
LLM fail ho to generate.py khud template fallback de deta hai.

Usage:
  python3 scripts/automation.py --topic "bakery in Lucknow"
  python3 scripts/automation.py --topic "bakery in Lucknow" --days 5 --output automation-output/
  python3 scripts/automation.py --topic "coaching leads" --llm groq --output automation-output/

Honest limit: ye sirf draft plan banata hai. Post/send/ad-run khud nahi karta —
har cheez human approve ke baad jayegi. Roz khud chalane ke liye scheduler
(cron / GitHub Actions) setup karna padega — dekho AUTOMATION-GUIDE.md.
"""
import argparse
import datetime
import pathlib
import subprocess
import sys

BRAND = "VYOMRIX DIGITAL"
TAGLINE = "Your business, growing online every day."
HERE = pathlib.Path(__file__).resolve().parent
GENERATE = HERE / "generate.py"

# Calendar rotation: (label, generate.py --type ya None, kaam ka note)
ROTATION = [
    ("Caption + Reel", "reel", "Aaj ka reel post karo, caption neeche wala ready hai"),
    ("SEO tip", "seo", "SEO headline/keyword check karo, page update karo"),
    ("WhatsApp reply", "whatsapp", "WhatsApp par offer + reply draft bhejo (approve karke)"),
    ("Ad line", "ad", "Ad copy test karo, chhota budget pehle"),
    ("Caption + Review", "caption", "Review maango + aaj ka caption post karo"),
    ("Reel idea", "video", "Image-to-video idea try karo (VIDEO-GUIDE.md)"),
    ("Report", "report", "Hafte ka hisaab likho — numbers sirf real data se"),
]


def gen(topic, gtype, llm="off"):
    """Existing generate.py logic reuse karo (subprocess). Fail ho to khaali string."""
    cmd = [sys.executable, str(GENERATE), "--topic", topic, "--type", gtype]
    if llm and llm != "off":
        cmd += ["--llm", llm]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60,
                           cwd=str(HERE.parent))
    except Exception as e:
        print(f"[automation: generate {gtype} fail ({e}) — khaali chhod diya]", file=sys.stderr)
        return ""
    out = (r.stdout or "").strip()
    # generate.py header/footer lines hata do, beech ka draft rakho
    lines = out.splitlines()
    lines = [ln for ln in lines
             if not (ln.startswith("--- Angel draft") or ln.startswith("--- Draft by Angel"))]
    return "\n".join(lines).strip()


def first_lines(text, n=3):
    lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    return "\n".join(lines[:n]) if lines else "(draft nahi bana — generate.py check karo)"


def seo_tip(topic, llm):
    """SEO full plan se sirf aaj ke kaam layak hissa nikalo (meta title + keywords)."""
    full = gen(topic, "seo", llm)
    keep = []
    for ln in full.splitlines():
        s = ln.strip()
        low = s.lower()
        if s.startswith("1)") or s.startswith("2)") or "primary:" in low or "long-tail:" in low:
            keep.append(s)
        if len(keep) >= 4:
            break
    if not keep:
        keep = [first_lines(full, 2)]
    return "\n".join(keep) + f"\nPoora SEO plan: python3 scripts/generate.py --topic \"{topic}\" --type seo"


def ad_line(topic, llm):
    full = gen(topic, "ad", llm)
    for ln in full.splitlines():
        if "meta ad" in ln.lower() or "headlines:" in ln.lower():
            return ln.strip()
    return first_lines(full, 1)


def build_plan(topic, days, llm, start):
    caption = gen(topic, "caption", llm)
    reel = gen(topic, "reel", llm)
    whatsapp = gen(topic, "whatsapp", llm)
    seo = seo_tip(topic, llm)
    ad = ad_line(topic, llm)

    cal = []
    for i in range(days):
        d = start + datetime.timedelta(days=i)
        label, gtype, note = ROTATION[i % len(ROTATION)]
        cal.append(f"- **{d.isoformat()} ({d.strftime('%a')}) — {label}:** {note}  "
                   f"(topic: {topic})")

    return f"""# Angel Daily Automation Plan — {start.isoformat()}
Topic: {topic} | Brand: {BRAND} | Model: Angel
Note: Drafts ready hain — approve karke use karo. Angel khud post/send/ad-run nahi karta.

## 1) Aaj ka Caption
{caption}

## 2) Reel Script (12 sec)
{reel}

## 3) SEO Tip / Keyword (aaj ke liye)
{seo}

## 4) Mini Calendar ({days} din)
{chr(10).join(cal)}

## 5) WhatsApp Reply Draft
{whatsapp}

## 6) Ad Line (aaj ke liye)
{ad}

---
{BRAND} | Angel | {TAGLINE}
Template fallback hai (bina API key) — real smart generation ke liye Colab fine-tune (train.ipynb) ya API key (env: GROQ_API_KEY / OPENAI_API_KEY, phir --llm groq/openai) lagegi.
"""


def main():
    p = argparse.ArgumentParser(description="Angel daily automation — ek command, poora din ka plan")
    p.add_argument("--topic", default="Vyomrix Digital agency",
                   help="client/business topic, e.g. 'bakery in Lucknow'")
    p.add_argument("--days", type=int, default=5, help="mini calendar ke din (default 5, max 30)")
    p.add_argument("--output", default="",
                   help="folder (automation-output/) ya .md file path; khaali ho to sirf stdout")
    p.add_argument("--date", default="", help="start date YYYY-MM-DD (default: aaj)")
    p.add_argument("--llm", default="off", help="groq / openai / off — generate.py ko pass hota hai")
    a = p.parse_args()

    days = max(1, min(30, a.days))
    try:
        start = datetime.date.fromisoformat(a.date) if a.date else datetime.date.today()
    except ValueError:
        print(f"[date galat hai: {a.date} — YYYY-MM-DD use karo]", file=sys.stderr)
        start = datetime.date.today()

    plan = build_plan(a.topic.strip() or "Vyomrix Digital agency", days, a.llm, start)
    print(plan)

    if a.output:
        out = pathlib.Path(a.output)
        if out.suffix.lower() == ".md":
            target = out
        else:
            out.mkdir(parents=True, exist_ok=True)
            target = out / f"daily-plan-{start.isoformat()}.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(plan, encoding="utf-8")
        print(f"[saved: {target}]", file=sys.stderr)


if __name__ == "__main__":
    main()
