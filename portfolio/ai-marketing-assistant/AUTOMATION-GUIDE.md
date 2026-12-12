# Angel Automation Guide — ek command, poora din ka plan

Angel automation finished hai `scripts/automation.py` me. Repo folder: `portfolio/ai-marketing-assistant/`.
Agency: **VYOMRIX DIGITAL**, model: **Angel**.

Ek command chalao, ek hi file/output me milta hai:
1. Aaj ka **caption**
2. **Reel script** (12 sec, hook + shots + CTA)
3. **SEO tip / keyword** (meta title/description + primary & long-tail keywords, poore SEO plan se aaj ke hisse)
4. **Mini calendar** (agले `--days` din — default 5)
5. **WhatsApp reply draft**
6. **Ad line** (Google/Meta headline line)

Saare drafts existing `scripts/generate.py` se aate hain (automation.py usi ko subprocess se reuse karta hai, duplicated bada code nahi hai). Bina API key ke template fallback chalega. `--llm groq` / `--llm openai` lagao to generate.py ki tarah real API try hoga (key env me: `GROQ_API_KEY` / `OPENAI_API_KEY`), fail ho to template fallback — plan phir bhi banega.

---

## 1) Roz subah khud chalao (apne computer / server par)

Repo clone karke folder me jaao, phir:

```bash
cd portfolio/ai-marketing-assistant
python3 scripts/automation.py --topic "bakery in Lucknow" --days 5 --output automation-output/
```

- Output screen par print hoga **aur** `automation-output/daily-plan-YYYY-MM-DD.md` file me save hoga.
- Sirf print karna hai, file nahi chahiye to `--output` hata do:

```bash
python3 scripts/automation.py --topic "bakery in Lucknow" --days 5
```

- Ek khaas din se calendar shuru karna hai to `--date 2026-12-13` jod do.
- Real AI text chahiye (API key ke saath):

```bash
GROQ_API_KEY=your_key python3 scripts/automation.py --topic "bakery in Lucknow" --llm groq --output automation-output/
```

### Cron (Linux/Mac server par, roz subah 9 baje)

```bash
crontab -e
# roz 09:00 par Angel daily plan banao (topic apna likho)
0 9 * * * cd /path/to/claude-code-projects/portfolio/ai-marketing-assistant && python3 scripts/automation.py --topic "bakery in Lucknow" --days 5 --output automation-output/ >> automation.log 2>&1
```

Plan banne ke baad tum draft approve karke post/send karoge — **automation khud post/send/ad-run nahi karta.**

---

## 2) GitHub Actions cron (bina server ke, GitHub khud roz chalaye)

GitHub Actions repo ke **root** par chalta hai, isliye workflow file repo root par banni chahiye:
`.github/workflows/angel-daily-plan.yml` (repo root = `claude-code-projects/`).

Chhota example (roz 09:00 IST = 03:30 UTC):

```yaml
name: Angel Daily Plan

on:
  schedule:
    - cron: "30 3 * * *"   # 03:30 UTC = 09:00 IST
  workflow_dispatch: {}    # manual "Run workflow" button bhi milega

permissions:
  contents: write

jobs:
  daily-plan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Angel daily automation plan banao
        run: |
          python3 portfolio/ai-marketing-assistant/scripts/automation.py \
            --topic "bakery in Lucknow" --days 5 \
            --output portfolio/ai-marketing-assistant/automation-output/
      - name: Plan commit karo (agar naya bana ho)
        run: |
          git config user.name "angel-automation"
          git config user.email "angel-automation@users.noreply.github.com"
          git add portfolio/ai-marketing-assistant/automation-output/
          git diff --cached --quiet || git commit -m "Angel daily plan $(date -u +%F)"
          git push
```

Isko use karne se pehle:
- `--topic "bakery in Lucknow"` ki jagah apna client/topic likho.
- Real AI chahiye to repo Settings → Secrets me `GROQ_API_KEY` jodo aur command me `--llm groq` jod do. Bina key template plan banega.
- Workflow file banane se pehle ek baar manual "Run workflow" se test kar lena.

Ye example is guide me hai — repo me workflow file abhi commit nahi ki gayi hai, tum topic fix karke bana sakte ho.

---

## 3) Honest limits (koi fake claim nahi)

- **Ye tabhi chalega jab scheduler setup ho.** Apne computer par cron, ya GitHub par Actions workflow — bina setup ke ye khud nahi chalega.
- **Wabi / Colab band hone par ye khud nahi chalega** jab tak upar wala cron/Actions setup na ho. Wabi chat ya Colab session khula hona automation ke liye zaroori nahi hai — scheduler hi trigger hai.
- **Template fallback hai:** bina API key / bina fine-tune ke drafts ready templates se aate hain (topic badal kar). Real smart, tumhare style ki generation ke liye Colab fine-tune (`train.ipynb`, adapter Drive me save) ya API key lagegi.
- **Angel post/send/pay nahi karta:** plan sirf draft hai. Post karna, WhatsApp bhejna, ad run karna — sab tum approve karke karoge. Prices/results ke numbers hamesha client ke real data se.
- GitHub Actions free tier par schedule kabhi thoda late ho sakta hai, aur niji repo par minutes limit hoti hai — ye chhota script seconds me chal jata hai.

---

## Files
- `scripts/automation.py` — daily plan generator (generate.py reuse)
- `scripts/generate.py` — draft engine (caption/reel/seo/ad/whatsapp/code/etc., `--llm` fallback ke saath)
- `AUTOMATION-GUIDE.md` — yehi guide
- `ANGEL-MODEL.md` — Angel model card (Automation section link ke saath)
