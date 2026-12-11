#!/usr/bin/env python3
"""Angel Talk (VYOMRIX DIGITAL) — customer se baat karke draft dene wala chat mode.

Customer Hinglish/English me likhega, Angel intent samjhega (reel/caption, SEO,
code, ad, whatsapp/reply, price/package, demo booking) aur usi type ka draft
scripts/generate.py logic se dega. Loop chalega ek exit/help/demo tak.

Bina API key: template fallback (generate.py se). --llm groq|openai lagao to
real AI ki koshish hogi, bina key ke wapas template fallback — error nahi.

Examples:
  python3 scripts/talk.py
  python3 scripts/talk.py --llm groq
  printf 'bakery ke liye reel banao\nexit\n' | python3 scripts/talk.py
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

BRAND = "VYOMRIX DIGITAL"
MODEL = "Angel"
GEN = Path(__file__).resolve().parent / "generate.py"

HELP_TEXT = """Angel ki help:
- reel banao bakery Lucknow ke liye        -> Reel script + caption draft
- caption likho cafe offer ke liye         -> Caption draft
- seo karo bakery Lucknow ke liye          -> Full SEO plan draft
- landing page code banao bakery ke liye   -> HTML code draft
- python code banao leads count ke liye    -> Python script draft
- ad banao coaching demo class ke liye     -> Google/Meta ad draft
- whatsapp message likho offer ke liye     -> WhatsApp draft
- price kya hai / package batao            -> Packages jankari
- demo book karo                           -> Free trial demo details mangega
- demo                                     -> Teen sample drafts dikhayega
- help                                     -> Ye list
- exit / bye                               -> Baat band"""

PRICE_TEXT = """{brand} packages (monthly):
- Starter Rs 14,999/month — Social media + Reels, basic SEO/GBP, monthly report
- Growth Rs 29,999/month — Starter + Google/Meta Ads management, content, landing page support
- Scale Rs 59,999/month — Growth + full SEO, email/WhatsApp campaigns, priority support
Ad spend alag hota hai. Exact scope/price tumhare goal par call/demo me confirm hoga.
Pehla trial free hai — tumhara business, city aur offer batao, main usi par demo draft bana dunga."""

BOOKING_TEXT = """Bilkul, free trial demo shuru karte hain. Teen cheezein bata do:
1) Business kya hai? (jaise bakery, coaching, salon)
2) City konsi hai?
3) Aaj kya offer hai? (jaise fresh bakes, free demo class)
Tum likhoge to main usi par Reel + caption + ad draft bana dunga — tum approve karke post/ads run karoge. Ye chat abhi booking/payment confirm nahi karta, demo draft ke liye details mang raha hai."""

FILLER = {
    "likho", "likh", "banao", "bana", "ke", "liye", "ka", "ki", "k", "tum", "mujhe",
    "or", "aur", "a", "an", "the", "for", "me", "ko", "se", "hai", "hain", "chahiye",
    "kar", "karo", "karke", "do", "ek", "mera", "meri", "hamara", "hum", "apna", "apne",
    "lo", "mein", "koi", "bhai", "please", "angel",
    "seo", "reel", "reels", "video", "ad", "ads", "caption", "email", "whatsapp",
    "report", "landing", "page", "website", "blog", "article", "calendar",
    "review", "google", "business", "profile", "code", "coding", "html", "css",
    "js", "javascript", "python", "json", "ld", "schema", "script", "bug", "fix",
    "reply", "jawab", "demo", "book", "booking", "price", "package", "kya", "kitna",
    "batao", "bata", "samjhao",
}

EXIT_WORDS = {"exit", "quit", "bye", "goodbye", "band", "band karo", "baat band", "niklo"}
GREET_WORDS = {"hi", "hii", "hello", "hey", "namaste", "namaskar", "hola"}


def extract_topic(text: str) -> str:
    words = re.findall(r"[A-Za-z0-9\u0900-\u097F]+", (text or "").lower())
    kept = [w for w in words if w not in FILLER]
    topic = " ".join(kept).strip()
    if topic:
        topic = " ".join(w.capitalize() if w.islower() else w for w in topic.split())
    return topic


def detect_intent(low: str):
    """(intent, type-for-generate) — order important: code/json-ld pehle, price/booking apni jagah."""
    if any(k in low for k in ["price", "package", "kitna lagega", "kitne ka", "cost", "fees", "charge", "rate kya", "budget me kya"]):
        return "price", None
    if any(k in low for k in ["demo book", "booking karo", "book karo", "trial chahiye", "free trial", "demo chahiye", "call karo", "baat karni hai", "kaam shuru karo", "shuru karna hai"]):
        return "demo booking", None
    if any(k in low for k in ["json-ld", "json_ld", "schema code", "html code", "python code", "code banao", "code likho", "coding", "script banao", "website code", "landing page code", "bug fix", "code"]):
        return "code", "code"
    if "seo" in low or "search engine" in low or "rank" in low or "google me aao" in low:
        return "seo", "seo"
    if "reel" in low:
        return "reel", "reel"
    if "whatsapp" in low:
        return "whatsapp", "whatsapp"
    if "caption" in low:
        return "caption", "caption"
    if any(k in low for k in ["ad likho", "ad banao", "ads", "google ad", "meta ad", "advertisement"]) or low.strip() == "ad" or " ad " in f" {low} ":
        return "ad", "ad"
    if any(k in low for k in ["reply", "jawab likho", "jawab do"]):
        return "reply", "reply"
    if "email" in low:
        return "email", "email"
    if any(k in low for k in ["mera business", "meri shop", "meri bakery", "hamari agency", "hamara business", "main ek"]):
        return "business note", None
    return None, None


def draft_via_generate(gen_type: str, raw: str, topic: str, llm: str) -> str:
    """generate.py ko subprocess se chalao — wahi logic, koi duplicate template nahi."""
    cmd = [sys.executable, str(GEN)]
    if gen_type == "code":
        low_raw = raw.lower()
        if any(k in low_raw for k in ["python", "javascript", "json-ld", "schema code", "css", "countdown", "bug"]):
            # python/html/js pehchan topic text se hoti hai, poora raw topic me bhejo
            code_topic = raw
        else:
            # saaf title ke liye nikala hua topic + code hint bhejo
            code_topic = f"{topic or extract_topic(raw) or 'Bakery'} landing page HTML code"
        cmd += ["--topic", code_topic, "--type", "code"]
    elif topic:
        cmd += ["--command", raw]
        if not cmd:
            pass
    else:
        cmd += ["--command", raw]
    if llm and llm != "off":
        cmd += ["--llm", llm]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
    except Exception as e:
        return f"(Draft nahi ban paya: {e}) Dobara likho, jaise: bakery ke liye reel banao"
    out = (r.stdout or "").strip()
    if not out:
        return f"(Draft khaali aaya) Dobara likho, jaise: bakery ke liye reel banao — VYOMRIX DIGITAL"
    lines = out.splitlines()
    # generate.py ke header/footer hata do, chat me saaf draft do
    if lines and lines[0].startswith("--- Angel draft"):
        lines = lines[1:]
    if lines and lines[-1].startswith("--- Draft by Angel"):
        lines = lines[:-1]
    body = "\n".join(lines).strip()
    return body or out


def run_demo(llm: str, last_topic: str = ""):
    samples = [
        ("Customer: bakery ke liye reel banao", "reel", "bakery ke liye reel banao", "Bakery"),
        ("Customer: seo karo bakery Lucknow ke liye", "seo", "seo karo bakery Lucknow ke liye", "Bakery Lucknow"),
        ("Customer: landing page code banao bakery ke liye", "code", "landing page code banao bakery ke liye", "Bakery"),
    ]
    print("\n--- DEMO: Angel kaise jawab deta hai ---")
    for label, gen_type, raw, topic in samples:
        print(f"\n{label}")
        print("Angel:")
        print(draft_via_generate(gen_type, raw, topic, llm))
    print("\n--- Demo khatam. Ab tum likho ---")


def answer(raw: str, llm: str, state: dict) -> bool:
    """Ek line ka jawab print karo. Return True = baat khatam (exit)."""
    text = (raw or "").strip()
    low = text.lower()
    if not text:
        return False
    if low in EXIT_WORDS or low.startswith("exit") or low in {"bye bye"}:
        print(f"Angel: Dhanyavaad! {BRAND} — {MODEL} dobara yahin milega. Bye!")
        return True
    if low in {"help", "madad"} or "kya kar sakte ho" in low or "kya kar sakti ho" in low:
        print("Angel:\n" + HELP_TEXT)
        return False
    if low in {"demo", "show demo", "demo dikhao"}:
        run_demo(llm, state.get("topic", ""))
        return False
    if low in GREET_WORDS or low.rstrip("!?.") in GREET_WORDS:
        print(f"Angel: Namaste! Main Angel hun, {BRAND} ka assistant. Bolo — tumhare business ke liye reel, SEO, code ya ad me se kya banau? 'help' likho to poori list milegi.")
        return False
    if any(k in low for k in ["thank", "shukriya", "dhanyavaad"]):
        print(f"Angel: Shukriya! Aur kuch banau? Reel, SEO, code ka draft yahin banega. — {BRAND}")
        return False

    intent, gen_type = detect_intent(low)

    if intent == "price":
        print("Angel:\n" + PRICE_TEXT.format(brand=BRAND))
        return False
    if intent == "demo booking":
        print("Angel: " + BOOKING_TEXT)
        return False
    if intent == "business note":
        topic = extract_topic(text) or state.get("topic", "")
        if topic:
            state["topic"] = topic
        print(f"Angel: Noted — {topic or 'tumhara business'}. Ab bolo, iske liye reel banau, SEO plan dun, ya landing page code banau? Example: '{topic or 'bakery'} ke liye reel banao' likh do.")
        return False

    if gen_type:
        topic = extract_topic(text)
        if topic:
            state["topic"] = topic
        elif state.get("topic"):
            topic = state["topic"]
            print(draft_via_generate(gen_type, topic, topic, llm) if gen_type != "code" else draft_via_generate("code", f"{topic} code", topic, llm))
            print("\nAngel: (upar wala draft tumhare pehle wale topic par banaya hai) Aur kuch banau?")
            return False
        body = draft_via_generate(gen_type, text, topic, llm)
        print(f"Angel: Ye raha tumhara {intent} draft — check karke approve karo, phir use karo:\n{body}")
        print("\nAur kuch banau? (reel / seo / code / ad — ya 'exit' likho)")
        return False

    print("Angel: Ye samajh nahi aaya, thoda saaf likho. Main ye sab bana sakta hun:")
    print(HELP_TEXT)
    return False


def main():
    ap = argparse.ArgumentParser(description="Angel Talk — customer chat mode (VYOMRIX DIGITAL)")
    ap.add_argument("--llm", default="off", help="groq / openai / off (env: GROQ_API_KEY / OPENAI_API_KEY). Bina key ke template fallback.")
    args = ap.parse_args()
    state = {"topic": ""}
    print(f"--- Angel Talk — {BRAND} ---")
    print(f"Namaste! Main Angel hun. Apne business ke liye likho, jaise: 'bakery Lucknow ke liye reel banao'.")
    print("Commands: help | demo | exit. Aur kuch samajh na aaye to 'help' likh do.")
    if args.llm and args.llm != "off":
        print("(--llm on hai: bina API key ke template fallback chalega, ghabrao mat)")
    while True:
        try:
            raw = input("\nCustomer: ")
        except EOFError:
            print(f"\nAngel: Baat yahin khatam. Dhanyavaad! — {BRAND}")
            break
        except KeyboardInterrupt:
            print(f"\nAngel: Baat band kar di. Dhanyavaad! — {BRAND}")
            break
        if answer(raw, args.llm, state):
            break


if __name__ == "__main__":
    main()
