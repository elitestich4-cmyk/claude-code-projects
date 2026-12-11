# Vyomrix Digital — AI Marketing Assistant

Vyomrix Digital agency ke liye AI model: website ki saari 15 services ka kaam AI ki help se —
captions, Reel scripts, SEO content, ad copies, email/WhatsApp messages, branding copy,
website content, client proposals, monthly reports aur customer replies.

## Model kya karta hai (15 services)
SEO, Local SEO + Google Business Profile, Google Ads, Meta Ads, Social Media, Reels/Video,
Content & Copywriting, Email Marketing, WhatsApp/CRM, Influencer Marketing, Branding,
Web/Software content, Analytics & Reporting, Review Management, Landing Pages/CRO.

## Run it now (no API key)
```bash
python3 scripts/generate.py --topic "bakery in your city" --type caption
python3 scripts/generate.py --topic "bakery in your city" --type reel
python3 scripts/generate.py --topic "best bakery near me" --type seo
python3 scripts/generate.py --topic "leads for coaching institute" --type ad
python3 scripts/generate.py --topic " Diwali offer" --type email
python3 scripts/generate.py --topic "monthly performance summary" --type report
python3 scripts/generate.py --topic "new landing page for real estate" --type landing
python3 scripts/generate.py --topic "price enquiry" --type reply
```

## Folder
- `VYOMRIX-MODEL.md` — model card: scope, limits, kaise use karein
- `BRANDING.md` — Vyomrix Digital branding + 15 services
- `data/training-example.jsonl` — training data format (demo examples, honest note neeche)
- `prompt-templates.md` — har service ke prompt templates
- `scripts/generate.py` — bina API ke aaj chalne wala generator
- `TRAINING-GUIDE.md` — Colab fine-tune steps
- `train.ipynb` — Colab notebook (demo data se fine-tune)
- `CLIENT-PITCH.md` — client proposal template
- `DAILY-WORK.md` — roz ka workflow

## Demo data note (honest)
`data/training-example.jsonl` me demo examples hain taaki workflow shuru ho sake.
Yeh real client style nahi hai — real captions/posts/ads daaloge to model tumhara style pakdega.
Model post nahi karega, paise nahi lega, results guarantee nahi karega. Draft banayega, tum approve karoge.
