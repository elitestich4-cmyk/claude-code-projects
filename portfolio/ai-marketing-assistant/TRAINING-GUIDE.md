# Training Guide — Vyomrix Digital model (Free, Beginner Path)

## Honest scope
Complete marketing = 15 services, ek chhota model sab ka draft banayega, tum approve karoge.
Big AI from zero nahi banega — ready small model ko Vyomrix examples se fine-tune karenge.

## Step 1: Data
Format har line me:
{"instruction":"...", "output":"..."}

Example (Vyomrix Digital):
{"instruction":"Write a Reel caption for a bakery client in Hinglish, brand Vyomrix Digital","output":"Subah-subah fresh bakes ki khushboo... Aaj ka special try kiya? Vyomrix Digital — Your business, growing online every day. CTA: Order karo. #VyomrixDigital"}

`data/training-example.jsonl` me demo examples hain (15 services cover). Real 20-50 examples daaloge to style pakdega.

## Step 2: Template version abhi chalao
`python3 scripts/generate.py --topic "your client topic" --type reel`
Types: caption, reel, seo, ad, email, whatsapp, report, landing, proposal, reply, content, calendar

## Step 3: Fine-tune small model (Colab, free)
1. Colab kholo: https://colab.research.google.com/github/elitestich4-cmyk/claude-code-projects/blob/main/portfolio/ai-marketing-assistant/train.ipynb
2. Runtime > T4 GPU select karo
3. Cells top-to-bottom chalao, HuggingFace login karo
4. Adapter save: `./vyomrix-digital-adapter` (Colab files ephemeral hain — Drive/GitHub me upload karo)
5. 10 prompts test karo, template version se compare karo

## Step 4: Real work me use
Draft -> edit -> approve -> post/send -> track (views, enquiries, sales) -> har mahine report me numbers likho.
