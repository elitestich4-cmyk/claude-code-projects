# Training Guide — Angel (VYOMRIX DIGITAL model, free Colab path)

**Model:** Angel | **Agency:** VYOMRIX DIGITAL | **Base:** Qwen/Qwen2.5-Coder-1.5B-Instruct | **Adapter:** angel-vyomrix-fast-adapter
**Unique angle:** "Chota budget, bada growth — Angel se Reel + Ads ready" — local shops/cafes/coaching ke liye low-budget Starter flow.

## Starter flow (kaam kaise kare)
1. Client details deta hai — business, city, offer.
2. Angel Reel script + caption + ad copy banayega (Reel + Ads training me heavy weight).
3. Tum approve karke Reel post aur Ads run karoge. Angel khud post/ad run nahi karega.
4. **Starter entry price:** Placeholder — `Rs [final price user dega]`. Final tum likhoge.

## Step 1: Notebook kholo
1. Colab kholo: https://colab.research.google.com/github/elitestich4-cmyk/claude-code-projects/blob/main/portfolio/ai-marketing-assistant/train.ipynb
2. Upar menu: **Runtime > Change runtime type**
3. Hardware accelerator: **T4 GPU** select karo > Save
4. **GPU check:** Pehla cell chalao — `GPU available: True` aur `Tesla T4` dikhna chahiye.

## Step 2: Cells top-to-bottom chalao
1. **Cell 1 (setup):** `!pip install ...` chalao.
2. **Cell 2 (HuggingFace login):** `notebook_login()` chalao. 401/403 aaye to https://huggingface.co/settings/tokens se read token banao.
3. **Cell 3 (data):** GitHub se `data/training-example.jsonl` download hoga. `rows: 45` dikhna chahiye (Reel + Ads heavy).
4. **Cell 4 (model load):** `Qwen/Qwen2.5-Coder-1.5B-Instruct` 4-bit me load hoga. `Angel base loaded:` aana chahiye.
5. **Cell 5 (LoRA train):** LoRA r=16, alpha=32, ~40 steps. 10–20 minute lagege.
6. **Cell 6 (test):** 3 Angel prompts — Reel caption, Meta Ad, monthly report. Output padho.

## Step 3: Adapter save karo
1. **Cell 7 chalao:** Adapter `./angel-vyomrix-fast-adapter` me save hoga.
2. Colab files ephemeral hain — turant download karo:
   - Files panel se folder download karo
   - Ya: `!zip -r angel-vyomrix-fast-adapter.zip angel-vyomrix-fast-adapter` fir zip download karo
3. GitHub upload: `portfolio/ai-marketing-assistant/angel-vyomrix-fast-adapter/` me daalo.

## Step 4: Apna style daalo (real training)
1. Format: `{"instruction": "...", "output": "..."}`
2. Apne 20–50 real Reel scripts / ad copies ko is format me likho. Instruction me: "You are Angel, VYOMRIX DIGITAL assistant. ..." rakho.
3. Upload karke Cell 4–7 dobara chalao. Tabhi Angel tumhara style pakdega.

## Step 5: Roz ka kaam
Client details → Angel draft → tum approve karo → post / ads run karo → track karo.
