# AI Marketing Assistant — Complete Digital Marketing System

One project covering complete digital marketing for a small business like Super Amal.

## Modules
1. Content: captions, reels scripts, post ideas
2. SEO: keywords, blog outlines, product descriptions
3. Social calendar: 30-day plan, hooks, CTAs
4. Customer replies: shop enquiries, WhatsApp/DM templates
5. Analytics: weekly tracker, what to post next

## How "training" works here (realistic)
We do NOT train a giant model from scratch. We use a ready model + your examples:
- Tiny data: your best captions, ads, replies (20-50 examples)
- Fine-tune small model OR use prompt templates with your brand voice
- Test on laptop / free Colab, save code here for portfolio

## Run it now (no API key)
```bash
python3 scripts/generate.py --topic "fresh dough" --type caption
python3 scripts/generate.py --topic "tea time biscuits" --type reel
python3 scripts/generate.py --topic "Super Amal biscuits" --type seo
```

## Folder
- `data/training-example.jsonl` — format for your real data
- `prompt-templates.md` — Hinglish/English brand templates
- `scripts/generate.py` — works today, upgrade to API later
- `TRAINING-GUIDE.md` — Colab fine-tune steps

## Next: add your data
Paste 20-50 of YOUR captions/posts/ads into data/. That is the training data.

## Demo data note
`data/training-example.jsonl` me 30 demo examples hain (Super Amal style) taaki kaam shuru ho sake.
Yeh tumhara real data nahi hai — real captions daaloge to model behtar hoga. Seedha Colab me `train.ipynb` run karo.
