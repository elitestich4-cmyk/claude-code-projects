#!/usr/bin/env python3
"""Angel (VYOMRIX DIGITAL) template generator — works today without API key.
Angel draft banata hai, tum approve karo. Fine-tune ke liye train.ipynb dekho. Base: Qwen/Qwen2.5-1.5B-Instruct, adapter angel-vyomrix-adapter.

Upgrades:
- --type seo full SEO plan: meta title, meta description, keyword cluster, H1-H3, 150-word intro,
  FAQ 5, internal linking, GBP checklist, 30-day SEO checklist.
- --command "seo likho bakery ke liye" free-text command parse karke type+topic nikalo.
- --llm groq|openai|off : free API se real AI text laaye (API key env se, bina key ke template fallback).
"""
import argparse, os, re, json, sys, urllib.request, urllib.error

p = argparse.ArgumentParser(description="Vyomrix Digital content generator (template draft)")
p.add_argument("--topic", required=False, default="", help="client/business topic, e.g. 'bakery in Lucknow'")
p.add_argument("--type", default="caption", choices=[
    "caption", "reel", "seo", "ad", "email", "whatsapp", "report",
    "landing", "proposal", "reply", "content", "calendar", "review", "gbp", "video",
], help="draft type")
p.add_argument("--command", required=False, default="", help="free-text command e.g. 'seo likho bakery ke liye'")
p.add_argument("--llm", default="off", help="groq / openai / off (env: GROQ_API_KEY / OPENAI_API_KEY)")
a = p.parse_args()

BRAND = "VYOMRIX DIGITAL"
MODEL = "Angel"
TAGLINE = "Your business, growing online every day."

# ---------- command parsing ----------
TYPE_KEYWORDS = [
    ("seo", ["seo", "search engine", "rank", "google me aao"]),
    ("video", ["image to video", "video banao", "video likho", "video"]),
    ("reel",  ["reel", "reels"]),
    ("ad",    ["google ad", "meta ad", "ads", "ad likho", "ad banao", "advertisement"]),
    ("caption",["caption"]),
    ("email", ["email", "mail"]),
    ("whatsapp",["whatsapp"]),
    ("report",["monthly report", "report"]),
    ("landing",["landing page", "website page", "landing"]),
    ("proposal",["proposal","quotation"]),
    ("reply", ["reply","jawab"]),
    ("content",["blog","article","guide","content"]),
    ("calendar",["calendar","30 day plan"]),
    ("review", ["review reply","thank"]),
    ("gbp",   ["google business","google profile","gbp","google maps"]),
]
FILLER = {"likho","likh","banao","bana","bana","ke","liye","ka","ki","k","l","tum","mujhe","or","aur","a","an","the","for","me","ko","se","hai","hain","chahiye","kar","karo","karke","do","y","e","w","r","t","s","p","ek","mera","meri","hamara","hum","apna","apne","lo","lo","mein","koi","g","h","j",
"seo","reel","video","ad","ads","caption","email","whatsapp","report","landing","page","website","blog","article","calendar","review","google","business","profile"}

def parse_command(cmd: str):
    raw = (cmd or "").strip()
    if not raw:
        return None, None
    low = raw.lower()
    detected = None
    for t, kws in TYPE_KEYWORDS:
        for kw in kws:
            if kw in low:
                detected = t
                break
        if detected:
            break
    # extract topic: remove type/filler words, keep meaningful words
    words = re.findall(r"[A-Za-z0-9\u0900-\u097F]+", low)
    topic_words = []
    for w in words:
        if w in FILLER:
            continue
        # skip other type words that are composition
        if any(w == kw for kw in ["seo","reel","video","ads","ad"]):
            continue
        topic_words.append(w)
    topic = " ".join(topic_words).strip()
    # heuristics: title-case preserve original casing parts
    if topic:
        topic = " ".join(word.capitalize() if word.islower() else word for word in topic.split())
    return detected, topic

cmd_type, cmd_topic = parse_command(a.command)
if cmd_type:
    a.type = cmd_type
if cmd_topic:
    a.topic = cmd_topic
if not a.topic.strip():
    a.topic = "Vyomrix Digital agency"

t = a.topic.strip()

# ---------- LLM call (free API) ----------
def llm_call(prompt: str) -> str:
    mode = (a.llm or "off").strip().lower()
    if mode in ("", "off", "none", "template", "false"):
        return ""
    try:
        if mode == "groq":
            key = os.environ.get("GROQ_API_KEY") or os.environ.get("GROQ_KEY") or ""
            if not key:
                return ""
            url = "https://api.groq.com/openai/v1/chat/completions"
            payload = {
                "model": os.environ.get("GROQ_MODEL","llama-3.1-8b-instant"),
                "messages": [{"role":"user","content": prompt}]
            }
            headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
        elif mode == "openai":
            key = os.environ.get("OPENAI_API_KEY") or ""
            if not key:
                return ""
            url = "https://api.openai.com/v1/chat/completions"
            payload = {
                "model": os.environ.get("OPENAI_MODEL","gpt-4o-mini"),
                "messages": [{"role":"user","content": prompt}]
            }
            headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
        else:
            # openai-compatible generic
            key = os.environ.get("LLM_API_KEY") or os.environ.get("OPENAI_API_KEY") or os.environ.get("GROQ_API_KEY") or ""
            base = os.environ.get("LLM_BASE_URL") or "https://api.openai.com/v1"
            url = base.rstrip("/") + "/chat/completions"
            if not key:
                return ""
            payload = {
                "model": os.environ.get("LLM_MODEL","llama-3.1-8b-instant"),
                "messages": [{"role":"user","content": prompt}]
            }
            headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
        data = json.dumps(payload).encode()
        req = urllib.request.Request(url, data=data, headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode()
            j = json.loads(body)
            return j["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print(f"[llm error: {e} — template fallback]", file=sys.stderr)
        return ""

# ---------- templates ----------
def caption():
    return (f"{t} — ab online bhi utna hi fresh jitna shop par.\n"
            f"Benefit: order ghar baithe, quality wahi jo shop par milti hai.\n"
            f"CTA: DM karo 'ORDER'.\n"
            f"{BRAND} | {TAGLINE} | #VyomrixDigital #LocalBusiness")

def reel():
    return (f"Hook (0-3s): '{t} — ye try kiya aapne?' close-up shot\n"
            f"Main (3-8s): making/service shot, sound on\n"
            f"Result (8-12s): final result, slow zoom\n"
            f"On-screen text: {t} | Caption + CTA: DM karo\n"
            f"Hashtags: #VyomrixDigital #ReelsIndia #LocalBusiness #GrowOnline")

def seo():
    # Full SEO plan template
    low_t = t.lower()
    return (
    f"===== SEO PLAN — {t} — {BRAND} =====\n"
    f"1) Meta Title (55-60 chars): {t} — Best Options & Prices | {BRAND}\n"
    f"2) Meta Description (150-160 chars): {t} ki best options, honest prices aur fast service. "
    f"Abhi {t} online order/book karein — trusted local brand, {TAGLINE}\n"
    f"3) Keyword Cluster:\n"
    f"   Primary: {t}, best {t}\n"
    f"   Long-tail: best {t} near me, {t} price / cost, {t} online order, affordable {t} in your city\n"
    f"   Local: {t} near me, {t} in [city], top rated {t}\n"
    f"4) URL Structure: /{re.sub(r'[^a-z0-9]+','-',low_t).strip('-')}/  (short, clean, no filler words)\n"
    f"5) Headings:\n"
    f"   H1: {t} — Best Quality, Honest Prices\n"
    f"   H2: {t} kyun choose karein (benefits — fast, quality, support)\n"
    f"   H2: {t} ke types / options (comparison table)\n"
    f"   H2: {t} ki price (range table, no fake numbers — client real rate)\n"
    f"   H2: Real customer reviews (client ke real reviews, rating as-is)\n"
    f"   H2: FAQ (neeche 5 sawal)\n"
    f"   H3: {t} kaise order/book karein (3 steps) | Delivery options | Offer\n"
    f"6) 150-word Intro (draft):\n"
    f"   \"{t} chahiye bina jhanjhat ke? {BRAND} aapke liye laata hai best {t} — quality wahi jo customers pasand karte hain, "
    f"price honest, service fast. Chahe aap nearby hain ya online order karna hai, yahan har step simple hai. "
    f"Is page par aapko milenge options, prices, real reviews aur direct order link. Aaj hi DM ya CTA par click karke "
    f"apna order/book confirm karein.\" (150 words approx, no fake claims — numbers client se)\n"
    f"7) FAQ (5):\n"
    f"   Q1: {t} ki best price kya hai? A: Rate table dekho, exact price confirm karke batein.\n"
    f"   Q2: {t} online order ho sakta hai? A: Haan, DM/order link, delivery options.\n"
    f"   Q3: Delivery kitne din me hogi? A: City-wise clear batayenge.\n"
    f"   Q4: Quality guarantee hai? A: Real policy client se milegi.\n"
    f"   Q5: How to contact? A: WhatsApp/call link, working hours.\n"
    f"8) Internal Linking: service pages -> {t} page, /blog/{re.sub(r'[^a-z0-9]+','-',low_t).strip('-')}-guide/, /local/, /prices/ pages\n"
    f"9) Google Business Profile Checklist:\n"
    f"   [ ] Profile claim + verified, category correct\n"
    f"   [ ] Photos: shop/product 10+ real photos, logo + cover\n"
    f"   [ ] Timings, phone, WhatsApp, address correct\n"
    f"   [ ] Har hafte 1 post + har review ka 24h me reply\n"
    f"   [ ] Q&A section up to date\n"
    f"10) 30-Day SEO Checklist:\n"
    f"    Week 1: On-page (title/meta/H1-H3/intro/FAQ/schema) + GBP setup\n"
    f"    Week 2: 2 blogs + 4 Reels (sirf {t} keywords) + internal links\n"
    f"    Week 3: Review request flow + local citations + backlink outreach (real)\n"
    f"    Week 4: GA4 + Search Console check, rank tracking, report to client\n"
    f"    Monthly Report: impressions, clicks, calls, enquiries (real data only)\n"
    f"Note: Numbers/rankings sirf real client data se — model khali numbers nahi bharega. Approve karke use karo. — {BRAND}"
    )

def ad():
    return (f"Google Ads — Headlines: '{t} | Best Quality' | 'Order Today' | 'Trusted Local Brand'\n"
            f"Descriptions: 'Best {t} at honest prices. Order online, fast delivery.' + 'DM to book. 4.8 rated by customers.'\n"
            f"Meta Ad — Primary: '{t} chahiye? Ab ghar baithe order karo. Aaj ki offer miss mat karo.'\n"
            f"Headline: Order Now | Button: Shop Now | Audience: local, 18-45, interest: {t}")

def email():
    return (f"Subject: {t} — aapke liye special offer\n\n"
            f"Namaste,\n{t} par is hafte special offer hai. Sirf limited time ke liye.\n"
            f"CTA: Abhi order/book karo — reply karein yahin email par.\n"
            f"{BRAND} | {TAGLINE}")

def whatsapp():
    return (f"Namaste! {t} par aaj ki special offer live hai.\n"
            f"Order karne ke liye reply karein 'YES'. Offer sirf is hafte ke liye.\n"
            f"Rokne ke liye STOP likhein. — {BRAND}")

def report():
    return (f"Monthly Report — {t} (numbers tum bharo, model khali nahi bharega)\n"
            f"1) Kaam hua: posts, reels, ads (list)\n"
            f"2) Result: views ___, enquiries ___, sales ___ (client real data)\n"
            f"3) Best performer: ___  4) Next month plan: ___\n"
            f"{BRAND} | {TAGLINE}")

def landing():
    return (f"Hero headline: '{t} — bina jhanjhat, best quality'\n"
            f"Subhead: Ghar baithe order karo, trusted service.\n"
            f"3 benefits: 1) Fast delivery 2) Quality guarantee 3) Easy support\n"
            f"CTA: Order Now | Trust line: Real customer reviews yahan (numbers client se)\n"
            f"Order: hero -> benefits -> proof -> offer -> FAQ -> CTA")

def proposal():
    return (f"Proposal — {t} ke liye {BRAND}\n"
            f"Problem: online customers kam mil rahe hain.\n"
            f"Solution: SEO + Reels + Ads + Google Profile, ek plan me.\n"
            f"Deliverables: 4 reels, 7 captions, 30-day calendar, 1 monthly report.\n"
            f"Process: 15-min call -> 3 din draft -> feedback -> final.\n"
            f"Price: [starter price likho]. CTA: kal 10-min demo call?")

def reply():
    return (f"Namaste! {t} ki jaankari ke liye shukriya.\n"
            f"Main details bhejta hoon — price/timing confirm karke.\n"
            f"Order karna ho to yahin reply karein. — {BRAND}")

def content():
    return (f"Blog title: {t} — Complete Guide\n"
            f"Meta: {t} ke baare me sab kuch — prices, benefits, kaise order karein.\n"
            f"H2 outline: 1) Problem 2) Solution 3) Benefits 4) Prices 5) FAQ\n"
            f"Intro (150 words): customer problem -> our answer -> CTA. Copied text mat use karo.")

def calendar():
    return (f"30-day calendar — {t}\n"
            f"Som: offer post | Budh: Reel (making) | Fri: customer review/UGC | Sun: educational tip\n"
            f"Har post: hook + benefit + CTA. Hafte me 2 reels, 4 posts, 1 story poll.")

def review():
    return (f"Shukriya! Aapka review hamare liye bahut important hai.\n"
            f"Phir aaiye — {t} hamesha fresh milega. — {BRAND} team")

def gbp():
    return (f"Google Profile post — {t}\n"
            f"Offer + timing + CTA: 'Abhi call karo'. Photo: real shop/product ki.\n"
            f"Har hafte 1 post, har review ka reply 24 ghante me.")

def video():
    return (f"Hook (0-3s): '{t} — ye try kiya aapne?' close-up\n"
            f"Shot list (3 scenes, 9:16): 1) Mixing 2) Baking 3) Packing\n"
            f"--- Image-to-Video (Angel images -> Hailuo/Luma video) ---\n"
            f"Image 1 prompt: close-up of {t}, realistic photo, bright light, vertical 9:16\n"
            f"Image 2 prompt: {t} close-up, golden, realistic photo, vertical 9:16\n"
            f"Image 3 prompt: {t} final product packing, realistic photo, vertical 9:16\n"
            f"Hailuo/Luma motion prompt 1: smooth motion, slow zoom in, realistic, 9:16, 5 sec\n"
            f"Hailuo/Luma motion prompt 2: steam / movement, camera push, realistic, 9:16, 5 sec\n"
            f"Hailuo/Luma motion prompt 3: fast packing movement, bright light, 9:16, 5 sec\n"
            f"Caption + CTA: DM karo 'ORDER' | {BRAND}\n"
            f"Hashtags: #VyomrixDigital #ReelsIndia #LocalBusiness #GrowOnline\n"
            f"Full flow: VIDEO-GUIDE.md dekho (Hailuo primary, Luma/Pika backup)")

handlers = {"caption": caption, "reel": reel, "seo": seo, "ad": ad, "email": email,
            "whatsapp": whatsapp, "report": report, "landing": landing,
            "proposal": proposal, "reply": reply, "content": content,
            "calendar": calendar, "review": review, "gbp": gbp, "video": video}

# If --llm is on and key present -> real AI text, else template fallback
llm_text = ""
if (a.llm or "").strip().lower() not in ("", "off", "none", "template", "false"):
    prompt = f"VYOMRIX DIGITAL ke Angel assistant ho. Topic: {t}. Type: {a.type}.\nWrite full ready-to-use draft. No fake claims, no fake numbers. User will approve."
    llm_text = llm_call(prompt)

print(f"--- Angel draft ({a.type}) — {BRAND} ---")
if llm_text:
    print(llm_text)
else:
    print(handlers[a.type]())
print(f"--- Draft by Angel hai, approve karke use karo. {TAGLINE} ---")
