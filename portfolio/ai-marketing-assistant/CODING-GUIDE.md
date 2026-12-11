# Angel v2 — Coding Guide (VYOMRIX DIGITAL)

Angel ab marketing ke saath **fast coding** bhi karta hai. Base: `Qwen/Qwen2.5-Coder-1.5B-Instruct`, adapter: `angel-vyomrix-fast-adapter`. Poora model card: `ANGEL-MODEL.md`.

## 1. Abhi chalao (bina GPU, bina API key)

Template code turant milega — ye pehla step hai, test karne ke liye:

```bash
# HTML landing page code
python3 scripts/generate.py --topic "bakery landing page HTML code" --type code

# Python script code
python3 scripts/generate.py --topic "python script leads csv count by city" --type code

# JavaScript (menu / countdown / form)
python3 scripts/generate.py --topic "javascript mobile menu aur countdown timer" --type code

# SEO JSON-LD schema
python3 scripts/generate.py --topic "json-ld schema bakery Lucknow" --type code

# Command se (Hinglish chalega)
python3 scripts/generate.py --command "landing page code banao bakery ke liye"
python3 scripts/generate.py --command "python code banao leads count ke liye"
```

Real AI se code chahiye to free API key env me lagao, phir `--llm`:

```bash
export GROQ_API_KEY="apni_free_key"   # groq.com se free key milti hai
python3 scripts/generate.py --topic "bakery landing page HTML code" --type code --llm groq
# bina key ke --llm lagane par bhi template code fallback aayega, error nahi
```

## 2. Angel se code kaise banwayein (prompt examples)

Colab fine-tune ke baad (ya `--llm` ke saath) aise poochho — jitna specific topic, utna saaf code:

**Website / landing page**
- "bakery ke liye landing page HTML banao — hero, 3 benefits, WhatsApp order button, mobile friendly"
- "coaching institute ki hero section banao — headline 'Exam ki taiyaari, bina stress', free demo CTA"

**Script**
- "Python script banao jo leads.csv padh ke city-wise enquiries gine"
- "Python function banao slug banane ke liye, jaise 'Best Bakery in Lucknow!' -> 'best-bakery-in-lucknow'"

**Bug fix**
- Code paste karke likho: "Ye Python code fix karo aur 2 line me bug samjhao: [code]"
- Example training me hai: `price + qty` galti ko `price * qty` karna.

**SEO code**
- "JSON-LD LocalBusiness schema banao bakery Lucknow ke liye — phone/address placeholder rakho, fake data mat likho"
- "FAQPage schema banao coaching website ke liye"

## 3. Colab T4 run (fine-tune — asli training)

1. Notebook kholo: https://colab.research.google.com/github/elitestich4-cmyk/claude-code-projects/blob/main/portfolio/ai-marketing-assistant/train.ipynb
2. **Runtime > Change runtime type > T4 GPU > Save.** Pehla cell me `GPU available: True` aur `Tesla T4` dikhna chahiye.
3. Cells top-to-bottom chalao. Data GitHub se auto-download hoga — `rows: 45` dikhna chahiye (30 marketing + 15 coding).
4. Hugging Face login mange to token lagao: https://huggingface.co/settings/tokens
5. LoRA train ~40 steps chalega (10-20 min). Phir test cell me 2 marketing + 2 coding prompts chalenge — output padhna.
6. Aakhri cell adapter `./angel-vyomrix-fast-adapter` me save karega. **Turant zip karke Google Drive me upload karo** — Colab band hote hi sab delete ho jata hai: `!zip -r angel-vyomrix-fast-adapter.zip angel-vyomrix-fast-adapter`

Poora step-by-step: `TRAINING-GUIDE.md`.

## 4. Limits (honest)

- Ye **chhota free 1.5B model** hai — bada Claude/GPT jaisa nahi hai. Bade project, mushkil algorithms, ya design-heavy sites isse mat expect karo.
- Code **draft** aayega. **Human review zaroori hai** — run karke dekho, phir live site par lagao. Galat code me website kharab ho sakti hai.
- Placeholders (`91XXXXXXXXXX`, Rs [real price]) apne real client details se bharo. Model fake phone, fake price, fake reviews khud nahi bharega — aur tum bhi mat bharo.
- Angel khud website **deploy/host nahi karta, ads run nahi karta, post nahi karta**. Code/manual steps dena uska kaam hai, final lagana tumhara.
- Apna style chahiye to apne real code/captions 20-50 examples is format me data me add karo: `{"instruction": "...", "output": "..."}` — tabhi fine-tune tumhare style me hoga.

## 5. Roz ka flow (coding wala)

Client details (business, city, offer) -> Angel se code draft (`--type code`) -> tum check/edit karo -> website par lagao -> `reel`/`ad` types se usi client ka marketing bhi banao. Ek hi Angel, dono kaam.
