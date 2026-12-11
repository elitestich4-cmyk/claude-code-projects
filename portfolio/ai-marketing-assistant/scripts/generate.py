#!/usr/bin/env python3
"""Angel v2 (VYOMRIX DIGITAL) template generator — fast coding + marketing. — works today without API key.
Angel draft banata hai, tum approve karo. Fine-tune ke liye train.ipynb dekho. Angel v2 (fast + coding + marketing). Base: Qwen/Qwen2.5-Coder-1.5B-Instruct, adapter angel-vyomrix-fast-adapter.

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
    "landing", "proposal", "reply", "content", "calendar", "review", "gbp", "video", "code",
], help="draft type")
p.add_argument("--command", required=False, default="", help="free-text command e.g. 'seo likho bakery ke liye'")
p.add_argument("--llm", default="off", help="groq / openai / off (env: GROQ_API_KEY / OPENAI_API_KEY)")
a = p.parse_args()

BRAND = "VYOMRIX DIGITAL"
MODEL = "Angel"
TAGLINE = "Your business, growing online every day."

# ---------- command parsing ----------
TYPE_KEYWORDS = [
    ("code", ["landing page code", "html code", "python code", "website code", "code banao", "code likho", "coding", "script banao", "json-ld", "schema code", "code for", "code"]),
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

FILLER.update({"code","coding","html","css","js","javascript","python","json","ld","schema","script","bug","fix"})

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

def code():
    low = t.lower()
    slug = re.sub(r'[^a-z0-9]+', '-', low).strip('-') or 'vyomrix-site'
    clean = re.sub(r'\b(html|css|javascript|js|python|code|json-ld|json|ld|schema|script|banao|likho)\b', '', low)
    clean = re.sub(r'\s+', ' ', clean).strip()
    title = clean.title() if clean else t
    _tpl_html = (
'<!doctype html>\n'
'<html lang="en">\n'
'<head>\n'
'<meta charset="UTF-8">\n'
'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
'<title>__TITLE__ | VYOMRIX DIGITAL</title>\n'
'<meta name="description" content="__TOPIC__ — best options, honest prices. Order/book online.">\n'
'<style>\n'
'body{font-family:Arial,sans-serif;margin:0;line-height:1.6;color:#222}\n'
'.hero{padding:56px 20px;text-align:center;background:#111;color:#fff}\n'
'.hero h1{font-size:2.2rem;margin:0 0 12px}\n'
'.btn{display:inline-block;background:#f59e0b;color:#111;padding:12px 22px;border-radius:8px;text-decoration:none;font-weight:bold}\n'
'.benefits{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;max-width:1000px;margin:auto;padding:32px 20px}\n'
'@media(max-width:768px){.benefits{grid-template-columns:1fr}}\n'
'.cta{text-align:center;padding:32px 20px}\n'
'</style>\n'
'</head>\n'
'<body>\n'
'<header class="hero">\n'
'<h1>__TITLE__ — Bina Jhanjhat, Best Quality</h1>\n'
'<p>__TOPIC__ ke best options, honest prices. Abhi order/book karein.</p>\n'
'<!-- Apna real WhatsApp number lagao (91XXXXXXXXXX ki jagah) -->\n'
'<a class="btn" href="https://wa.me/91XXXXXXXXXX?text=Hi%2C%20I%20want%20details%20about%20__TITLE__">Order / Enquire on WhatsApp</a>\n'
'</header>\n'
'<section class="benefits">\n'
'<div><h2>Fast Service</h2><p>Ghar baithe order, jaldi delivery.</p></div>\n'
'<div><h2>Best Quality</h2><p>Har order me wahi quality jo shop par milti hai.</p></div>\n'
'<div><h2>Easy Support</h2><p>Sawal ho to WhatsApp par poochho, hum reply karenge.</p></div>\n'
'</section>\n'
'<section class="cta"><h2>Aaj hi shuru karo</h2><p>Upar wale button se enquiry bhejo.</p></section>\n'
'</body>\n'
'</html>\n'
)
    _tpl_python = (
'#!/usr/bin/env python3\n'
'"""Angel code draft — __TOPIC__ (VYOMRIX DIGITAL)\n'
'Run: python3 is_file.py\n'
'"""\n'
'import re, csv\n'
'from collections import Counter\n'
'\n'
'TOPIC = "__TOPIC__"\n'
'\n'
'def slugify(text):\n'
"    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')\n"
'\n'
'def title_ok(title):\n'
'    # SEO title length check: ideal 50-60 characters\n'
'    return 50 <= len(title) <= 60\n'
'\n'
'if __name__ == "__main__":\n'
'    print("Topic:", TOPIC)\n'
'    print("Slug:", slugify(TOPIC))\n'
'    print("Title length ok:", title_ok(TOPIC))\n'
'    # Optional: count enquiries by city if leads.csv exists in same folder\n'
'    try:\n'
'        with open("leads.csv", newline="", encoding="utf-8") as f:\n'
'            counts = Counter((r.get("city") or "Unknown").strip() for r in csv.DictReader(f))\n'
'        print("Enquiries by city:", dict(counts))\n'
'    except FileNotFoundError:\n'
'        print("leads.csv not found — skip. CSV banao: name,phone,city")\n'
)
    _tpl_js = (
'// Angel code draft — __TOPIC__ (VYOMRIX DIGITAL) — vanilla JS, no library needed\n'
'// 1) Mobile menu toggle\n'
"const menuBtn = document.querySelector('.menu-btn');\n"
"const navLinks = document.querySelector('.nav-links');\n"
'if (menuBtn && navLinks) {\n'
"  menuBtn.addEventListener('click', () => {\n"
"    const open = navLinks.classList.toggle('open');\n"
"    menuBtn.setAttribute('aria-expanded', open);\n"
'  });\n'
'}\n'
'\n'
'// 2) Offer countdown — REAL offer end date lagao\n'
"const offerEnd = new Date('2026-12-31T23:59:59');\n"
'setInterval(() => {\n'
'  const left = Math.max(0, offerEnd - new Date());\n'
"  const el = document.querySelector('#timer');\n"
"  if (el) el.textContent = Math.floor(left / 3600000) + ' hours left';\n"
'}, 1000);\n'
'\n'
'// 3) Lead form -> WhatsApp (number se pehle 91 lagao, apna real number dalo)\n'
"const form = document.querySelector('#lead-form');\n"
'if (form) {\n'
"  form.addEventListener('submit', (e) => {\n"
'    e.preventDefault();\n'
"    const name = (document.querySelector('#name')?.value || '').trim();\n"
"    const phone = (document.querySelector('#phone')?.value || '').trim();\n"
"    if (!name || phone.length < 10) { alert('Please enter name and a valid phone number.'); return; }\n"
"    const msg = encodeURIComponent('Hi, I am ' + name + '. I want details about __TITLE__.');\n"
"    window.open('https://wa.me/91XXXXXXXXXX?text=' + msg, '_blank');\n"
'  });\n'
'}\n'
)
    _tpl_css = (
'/* Angel code draft — __TOPIC__ (VYOMRIX DIGITAL) */\n'
'*{box-sizing:border-box}\n'
'body{font-family:Arial,sans-serif;margin:0;line-height:1.6;color:#222}\n'
'.hero{padding:48px 20px;text-align:center;background:#111;color:#fff}\n'
'.btn{display:inline-block;background:#f59e0b;color:#111;padding:12px 22px;border-radius:8px;text-decoration:none;font-weight:bold}\n'
'.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;max-width:1000px;margin:auto;padding:32px 20px}\n'
'.card{padding:20px;border:1px solid #ddd;border-radius:12px}\n'
'@media(max-width:768px){.cards{grid-template-columns:1fr}.hero h1{font-size:1.6rem}}\n'
)
    _tpl_jsonld = (
'<!-- Angel code draft — SEO JSON-LD schema (VYOMRIX DIGITAL)\n'
'     Placeholders real client details se bharo: phone, address, URL. Fake data mat rakho. -->\n'
'<script type="application/ld+json">\n'
'{\n'
'  "@context": "https://schema.org",\n'
'  "@type": "LocalBusiness",\n'
'  "name": "__TITLE__",\n'
'  "description": "__TOPIC__ — best options, honest prices. Order/book online.",\n'
'  "url": "https://example.com/__SLUG__/",\n'
'  "telephone": "+91-XXXXXXXXXX",\n'
'  "priceRange": "Rs [real range client se]",\n'
'  "address": {\n'
'    "@type": "PostalAddress",\n'
'    "addressLocality": "[city likho]",\n'
'    "addressCountry": "IN"\n'
'  }\n'
'}\n'
'</script>\n'
)
    if any(k in low for k in ['json-ld', 'json_ld', 'schema', 'structured data']):
        body = _tpl_jsonld
    elif 'python' in low or ('script' in low and 'javascript' not in low and not re.search(r'\bjs\b', low)):
        body = _tpl_python
    elif 'javascript' in low or re.search(r'\bjs\b', low) or any(k in low for k in ['countdown', 'timer', 'form validation', 'mobile menu']):
        body = _tpl_js
    elif 'css' in low:
        body = _tpl_css
    else:
        body = _tpl_html
    return body.replace('__TOPIC__', t).replace('__TITLE__', title).replace('__SLUG__', slug)

handlers = {"caption": caption, "reel": reel, "seo": seo, "ad": ad, "email": email,
            "whatsapp": whatsapp, "report": report, "landing": landing,
            "proposal": proposal, "reply": reply, "content": content,
            "calendar": calendar, "review": review, "gbp": gbp, "video": video, "code": code}

# If --llm is on and key present -> real AI text, else template fallback
llm_text = ""
if (a.llm or "").strip().lower() not in ("", "off", "none", "template", "false"):
    if a.type == "code":
        prompt = f"You are Angel, VYOMRIX DIGITAL fast coding assistant. Topic: {t}. Write clean runnable code (HTML/Python/JS/CSS/JSON-LD as asked) with short comments. Code only plus 2-line explanation. No fake numbers or contacts - use placeholders like 91XXXXXXXXXX and tell user to replace. User will review." 
    else:
        prompt = f"VYOMRIX DIGITAL ke Angel assistant ho. Topic: {t}. Type: {a.type}.\nWrite full ready-to-use draft. No fake claims, no fake numbers. User will approve."
    llm_text = llm_call(prompt)

print(f"--- Angel draft ({a.type}) — {BRAND} ---")
if llm_text:
    print(llm_text)
else:
    print(handlers[a.type]())
print(f"--- Draft by Angel hai, approve karke use karo. {TAGLINE} ---")
