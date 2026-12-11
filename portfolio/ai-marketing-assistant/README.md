# Angel (VYOMRIX DIGITAL) — AI Marketing Assistant

**"Chota budget, bada growth — Angel se Reel + Ads ready"**

VYOMRIX DIGITAL agency ke liye AI model Angel: chota budget dene wale local businesses — local shops, cafes, coaching — apne liye Reel banwa sake aur Ads run karwa sake, aur Angel woh kaam karke de. Website ki saari 15 services ka kaam AI ki help se — captions, Reel scripts, SEO, ad copies, email/WhatsApp, branding, website content, proposals, reports, replies.

## Unique Starter flow (chota budget)
- Client (local shop / cafe / coaching) apna business, city, offer details deta hai.
- Angel Reel script + caption + ad copy banayega. Training data me Reel aur Ads ko sabse zyada weight hai.
- Tum draft approve karke Reel post karoge aur Ads run karoge. Angel khud post/send/ad run nahi karega.
- **Starter entry price:** Placeholder — `Rs [final price user dega]`. Website packages ke alawa ye chota-budget entry price tum final likhoge.

## Model kya karta hai (15 services, Reel + Ads focus)
SEO, Local SEO + Google Business Profile, Google Ads, Meta Ads, Social Media, Reels/Video, Content & Copywriting, Email Marketing, WhatsApp/CRM, Influencer Marketing, Branding, Web/Software content, Analytics & Reporting, Review Management, Landing Pages/CRO.


**Pehla trial free:** Client apne business ki details dega (business, city, offer), Angel draft dega (Reel script + caption + ad copy), tum approve karke post/ads run karoge. Trial demo dekho: `TRIAL-DEMO.md`. Colab GPU training abhi user karega — trial local free test hai, bina API key.

## Run it now (no API key)
```bash
python3 scripts/generate.py --topic "bakery in your city" --type reel
python3 scripts/generate.py --topic "coaching leads" --type ad
python3 scripts/generate.py --topic "bakery in your city" --type caption
python3 scripts/generate.py --topic "best bakery near me" --type seo
python3 scripts/generate.py --topic "monthly performance summary" --type report
python3 scripts/generate.py --topic "price enquiry" --type reply
```

## Folder
- `ANGEL-MODEL.md` — Angel model card: base Qwen2.5-Coder-1.5B-Instruct, unique angle, 15 services, Starter flow
- `VYOMRIX-MODEL.md` — purana naam, ab Angel hi official hai (yeh pointer file hai)
- `BRANDING.md` — VYOMRIX DIGITAL branding + Starter positioning
- `data/training-example.jsonl` — training data (57 examples, Reel + Ads heavy, Angel/VYOMRIX)
- `prompt-templates.md` — har service ke prompt templates
- `scripts/generate.py` — bina API ke aaj chalne wala generator
- `TRAINING-GUIDE.md` — Colab T4 step-by-step (Angel adapter: angel-vyomrix-fast-adapter)
- `train.ipynb` — Colab notebook (Qwen2.5-Coder-1.5B-Instruct + LoRA)
- `TRIAL-DEMO.md` — free trial demo (bakery, Reel + caption + Ad)
- `CLIENT-PITCH.md` — client proposal template
- `DAILY-WORK.md` — roz ka workflow

## Demo data note (honest)
`data/training-example.jsonl` me 57 demo examples hain (Reel + Ads heavy). Yeh real client style nahi hai — real captions/posts/ads daaloge to model tumhara style pakdega. Model post nahi karega, ad run nahi karega, results guarantee nahi karega. Draft banayega, tum approve karoge.

## Talk System
- `scripts/talk.py` — customer chat mode (CLI): likho, Angel intent samajhega, draft dega (`help`/`demo`/`exit` commands)
- `angel-talk-demo.html` — website embed chat demo (browser me hi, voice button supported browser me)
- `TALK-GUIDE.md` — talk guide, embed steps, Wapzen se fark, honest limits
