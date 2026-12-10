#!/usr/bin/env python3
"""Template generator — works today without API. Upgrade to model API later."""
import argparse, json
p=argparse.ArgumentParser()
p.add_argument("--topic", required=True)
p.add_argument("--type", choices=["caption","reel","seo","reply"], default="caption")
a=p.parse_args()
t=a.topic.strip()
if a.type=="caption":
    print(f"Yeh {t} 4 baje subah se fresh ban raha hai. Taste ka first step yahin se shuru hota hai. Fresh, daily. Super Amal. CTA: Save this for your tea-time. #SuperAmal #MadeFreshDaily")
elif a.type=="reel":
    print(f"Hook: Yeh {t} subah-subah taiyaar hai\n0-3s close-up | 3-8s making (sound on) | 8-12s final result\nCaption: {t} — fresh aur daily. Super Amal.\nCTA: Save karo. Hashtags: #SuperAmal #FactoryTour #MadeFreshDaily")
elif a.type=="seo":
    print(f"Title: {t} — Fresh Daily | Super Amal\nKeywords: {t}, fresh biscuits daily, tea time biscuits\nHeadings: 1) Freshness 2) Making 3) Packing 4) Shop Enquiry 5) FAQ")
else:
    print(f"Namaste! {t} ke baare me jaankari chahiye to message karein, hum reply karenge. Super Amal.")
