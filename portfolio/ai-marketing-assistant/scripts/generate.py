#!/usr/bin/env python3
"""Angel (VYOMRIX DIGITAL) template generator — works today without API key.
Angel draft banata hai, tum approve karo. Fine-tune ke liye train.ipynb dekho. Base: Qwen/Qwen2.5-1.5B-Instruct, adapter angel-vyomrix-adapter.
"""
import argparse

p = argparse.ArgumentParser(description="Vyomrix Digital content generator (template draft)")
p.add_argument("--topic", required=True, help="client/business topic, e.g. 'bakery in Lucknow'")
p.add_argument("--type", default="caption", choices=[
    "caption", "reel", "seo", "ad", "email", "whatsapp", "report",
    "landing", "proposal", "reply", "content", "calendar", "review", "gbp", "video",
], help="draft type")
a = p.parse_args()
t = a.topic.strip()
BRAND = "VYOMRIX DIGITAL"
MODEL = "Angel"
TAGLINE = "Your business, growing online every day."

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
    return (f"Title: {t} — Best Options & Prices | {BRAND}\n"
            f"Keywords: {t}, best {t}, {t} near me\n"
            f"Headings: 1) Overview 2) Why choose us 3) Services 4) Prices 5) FAQ\n"
            f"Intro outline (150 words): customer problem -> our solution -> proof -> CTA. No fake claims.")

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

print(f"--- Angel draft ({a.type}) — {BRAND} ---")
print(handlers[a.type]())
print(f"--- Draft by Angel hai, approve karke use karo. {TAGLINE} ---")
