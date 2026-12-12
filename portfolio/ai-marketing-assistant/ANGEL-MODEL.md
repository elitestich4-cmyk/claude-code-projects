# Angel — VYOMRIX DIGITAL Model Card

**Official model name: Angel**
**Version: Angel v2 — fast + coding + marketing** (naya fast coding AI add ho gaya hai, marketing kaam pehle jaisa hi hai)
**Agency: VYOMRIX DIGITAL**
Agency ka brand hamesha sirf VYOMRIX DIGITAL rahega, koi personal naam nahi. Model ka apna naam Angel hai, agency ka nahi.

## Unique angle
**"Chota budget, bada growth — Angel se Reel + Ads ready"**

VYOMRIX DIGITAL ka focus yahi hai: chota budget dene wale local businesses — local shops, cafes, coaching — apne liye Reel banwa sake aur Ads run karwa sake, aur Angel model woh kaam karke de. Website ke bade packages ke alawa ek chota-budget **Starter entry flow** isiliye rakha hai taaki pehla client aasani se shuru kare.

**Low-budget Starter flow:**
1. **Client details** — client apna business, city, offer aur audience details deta hai (form / chat / WhatsApp).
2. **Angel Reel + Ads draft** — Angel client details se Reel script + caption + ad copy banayega. Training examples me Reel aur Ads ko sabse zyada weight diya gaya hai, taaki Angel in do kaam me sabse strong ho.
3. **Approve** — tum draft padh ke edit karte ho. **Angel kabhi khud post ya ad run nahi karega.**
4. **Post / Ads run** — tum approved Reel post karte ho aur approved Ads run karte ho. Package ka charge agency (VYOMRIX DIGITAL) se lagta hai, model se nahi.

> **Starter entry price:** Placeholder — `Rs [final price user dega]`. Website packages ke alawa ye chota-budget entry price final tum apne hisab se likhoge. Tab tak Angel/photos me price claim mat karo.

Reel + Ads hi VYOMRIX DIGITAL ka pehla product hai: local shop/cafe/coaching ko bina bade budget ke online customers laane ka starter. SEO, content, reporting aur baaki services iske baad same Angel flow se aate hain.

## Base model
- **Base:** `Qwen/Qwen2.5-Coder-1.5B-Instruct` (Hugging Face)
- **Technique:** LoRA fine-tune (peft, 4-bit quantization for free GPU)
- **Adapter name:** `angel-vyomrix-fast-adapter`
- **Training hardware:** Google Colab free T4 GPU (16 GB VRAM)
- **Data:** `data/training-example.jsonl` — 30 demo examples, Angel/Vyomrix branding, Reel + Ads heavy (Reel + Ads examples sabse zyada, baaki 13 services cover)

> Sach ye hai: 30 demo examples se Angel generic marketing draft banana seekhega. Tumhara "real style" tab aayega jab tumhare 20–50 real captions / ads / posts usi format me daaloge. Tabhi woh client ke liye unique VYOMRIX DIGITAL style dega, generic ChatGPT-style nahi.

## Kaam ka flow (client-details → draft → approve → deliver)
1. **Client details** — client apna business, city, offer aur audience details deta hai (form / chat / WhatsApp).
2. **Angel draft** — tum `train.ipynb` se fine-tuned Angel ya `scripts/generate.py` se draft banate ho. Angel Reel script, caption, ad copy, SEO title, email, WhatsApp message, proposal, report — jo bhi chahiye.
3. **Approve** — tum draft padh ke edit karte ho. **Angel kabhi khud post / send nahi karega.**
4. **Deliver** — approved draft client ko deliver hota hai. Package ka charge agency (VYOMRIX DIGITAL monthly packages + Starter entry) se lagta hai, model se nahi.

## 15 services (website ke hisab se)
1. SEO — titles, keywords, headings, blog outlines
2. Local SEO + Google Business Profile — profile posts, review replies
3. Google Ads — headline + description set
4. Meta Ads — primary text, headline, CTA
5. Social Media Management — captions, 30-day calendar
6. Reels / Video Content — hook, shot list, caption, hashtags
7. Content Marketing & Copywriting — blogs, product descriptions
8. Email Marketing — subject + body draft
9. WhatsApp Marketing / CRM — broadcast, follow-up, cart recovery
10. Influencer Marketing — outreach DM, collab brief
11. Branding & Creative — tagline, bio, brand voice lines
12. Web Development & Software — hero copy, service page text
13. Analytics & Monthly Reporting — monthly summary draft (numbers hamesha client ke real data se)
14. Reputation / Review Management — review reply drafts
15. Landing Pages & CRO — headline, section order, CTA suggestion


**Pehla trial free:** Client apne business ki details dega (business, city, offer), Angel draft dega (Reel script + caption + ad copy), tum approve karke post/ads run karoge. Trial demo dekho: `TRIAL-DEMO.md`. Colab GPU training abhi user karega — trial local free test hai, bina API key.


## Video flow (Image-to-Video) — Super Fast Free Models
Angel script banayega -> Hailuo se video banega -> client ko delivery (approve ke baad).

1. **Angel images + prompts:** `python3 scripts/generate.py --topic "biscuits making" --type video` se 3 image prompts + 3 motion prompts milenge. Image gen tool se photos banao (Mixing / Baking / Packing).
2. **Image-to-Video (Hailuo/Luma):** Hailuo (MiniMax) primary — sabse fast, free credits. Luma Dream Machine, Pika, Kling backup. Image upload karo, motion prompt paste karo, 9:16 ratio, 5-10 sec, generate. 1-3 min me video ready.
3. **Join + Deliver:** CapCut free me teeno clips join karo + text lagao + client ko bhejo. Pehla trial free, bad me VYOMRIX DIGITAL Starter package.

Full guide: `VIDEO-GUIDE.md`



## Angel v2 — Fast Coding AI (naya)

Angel ab marketing ke saath **fast coding** bhi karta hai. Base model badal diya hai taaki ek hi chhota model dono kaam jaldi kare.

**Base model kyun: `Qwen/Qwen2.5-Coder-1.5B-Instruct`**
- **Fast:** 1.5B size, 4-bit quantization me free Colab T4 (16 GB) par jaldi load/train hota hai. Bade 7B+ model free me slow honge.
- **Coding-focused:** Ye Qwen ka code-specialist base hai (HTML, Python, JavaScript, CSS, JSON-LD jaise kaam iske liye bane hain), isliye wahi 1.5B size me aam chat model se better code draft deta hai.
- **Marketing bhi chalega:** Instruction format same rakha hai, marketing examples (Reel/Ads/SEO) training data me pehle jaise hi hain — coding examples add kiye hain, marketing hataya nahi hai.
- **Free:** Hugging Face par public hai, Colab T4 free tier par LoRA fine-tune ho jata hai. Adapter naam: `angel-vyomrix-fast-adapter`.

**Angel v2 se kya banega (code draft):** bakery/coaching landing page HTML, hero/product-card/contact-form sections, chhota Python script (CSV leads count, slug/SEO helper), JS mobile menu / FAQ accordion / countdown / WhatsApp form, CSS responsive grid, SEO JSON-LD schema.

**Abhi bina GPU/API ke chalao:**
```bash
python3 scripts/generate.py --topic "bakery landing page HTML code" --type code
python3 scripts/generate.py --command "landing page code banao bakery ke liye"
python3 scripts/generate.py --topic "bakery in Lucknow" --type reel   # marketing pehle jaisa
```
`--llm groq` / `--llm openai` flag lagao to real AI se code banega (API key env me honi chahiye), bina key ke template code fallback aayega.

**Colab T4 steps (summary, poora guide: `TRAINING-GUIDE.md` + `CODING-GUIDE.md`):** Colab kholo > Runtime > T4 GPU > `train.ipynb` cells top-to-bottom > data GitHub se auto-download (45 rows) > 40 steps LoRA train > 2 coding + 2 marketing test prompts chalenge > adapter `angel-vyomrix-fast-adapter` turant Drive me upload karo.

> Honest limit: Ye chhota free model hai, bada Claude/GPT jaisa nahi. Code draft dega — **human review zaroori hai**, bina check kiye live site par mat lagao. Poori detail: `CODING-GUIDE.md`.



## Talk System — customer baat karke kaam karwayega

Angel ab **baat karke** bhi kaam karta hai. Customer Hinglish/English me likhega, Angel intent samjhega aur usi type ka draft dega:

- **CLI Talk:** `python3 scripts/talk.py` — loop chat, commands `help` / `demo` / `exit`. Intents: reel/caption, SEO, code, ad, whatsapp/reply, price/package, demo booking. Draft `scripts/generate.py` logic se aata hai. `--llm groq` lagao to real AI ki koshish, bina key ke template fallback.
- **Web Talk Demo:** `angel-talk-demo.html` — website me embed karne layak chat widget, bina server ke browser JS se demo jawab. Browser support kare to mic/voice button, warna text se chalega. Koi jaruri dependency nahi.
- **Training:** `data/training-example.jsonl` me talk QA examples bhi hain (customer price pucche → jawab, reel banao → draft, code banao → code draft).
- **Wapzen se fark:** ye website/CLI talk hai, WhatsApp connected nahi. Wapzen WhatsApp number connect karke 24/7 jawab deta hai — dono alag, dono ek saath chal sakte hain.
- Poora guide: `TALK-GUIDE.md`.

> Honest limit: Talk abhi template fallback demo hai — ajeeb sawal par examples dega. Real smart jawab ke liye Colab fine-tune adapter ya API key (env me) lagegi. Angel booking/payment/deploy khud nahi karta, draft dekar tumhe approve karwana hota hai.



## Automation — ek command, poora din ka plan

Angel automation `scripts/automation.py` se chalta hai: ek command me caption, reel script, SEO tip/keyword, mini calendar (`--days`, default 5), WhatsApp reply draft aur ad line — sab `generate.py` logic reuse karke. Bina API key template fallback; `--llm groq/openai` se real AI ki koshish, fail ho to fallback. Roz khud chalane ke liye cron/GitHub Actions setup chahiye — poora guide aur honest limits: `AUTOMATION-GUIDE.md`.

## Lead Finder - local business WhatsApp leads

Angel ab local businesses dhundhne me bhi madad karta hai: `scripts/find_leads.py` raw leads (naam, category, area/city, public phone, rating, Google Maps link, website) se clean prospect sheet banata hai - CSV + Markdown, `wa.me` link sirf public phone ho tab, har lead ke liye personalized Hinglish outreach draft, aur `status` column (`new/approved/sent/replied/no`).

- **website_status / offer_type:** Listing me website link mila to `has_website` + `offer_type=reel-seo` (reel/SEO/ad offer). Listing me website link nahi mila to `no_website_found_in_listing` + `offer_type=website` (kam price website offer + free trial reel/ad demo; price placeholder tum bharoge, script rakam invent nahi karta). `no_website_found_in_listing` pakka claim nahi hai ki website hai hi nahi - listing adhoori ho sakti hai. Bina website-link wale leads sheet me pehle aate hain, inko pehle approach karna sahi rahega.
- **Asal list ke liye city + niche tum doge** (jaise cafe in Kanpur, coaching in Indore). Test sample `bakery in Lucknow` ke 5 real leads hai, DEMO nahi.
- Poora flow, commands aur safety limits: `LEAD-FINDER-GUIDE.md`. Script khud WhatsApp nahi bhejta - har draft tum approve karke khud apne WhatsApp se bhejoge, sirf public business numbers par, bulk spam nahi, mana karne wale ko dobara nahi.

## Limits (yeh Angel nahi karega)
- Post ya send nahi karega — har draft human approval ke baad jayega.
- Ad account me khud paisa nahi lagayega — ads run karna tumhara kaam hai.
- Fake results, fake testimonials, guaranteed ranking / ROI claim nahi karega.
- Photo / video shoot nahi karega — real client media hi use hoga.
- Sales / ROAS / views ke numbers humesha client ke real data se aayenge, model khud nahi bharega.

## Aaj kaise chalao
```bash
# Bina API key, bina GPU — template draft (Starter focus: Reel + Ads)
python3 scripts/generate.py --topic "bakery in Lucknow" --type reel
python3 scripts/generate.py --topic "coaching leads" --type ad
python3 scripts/generate.py --topic "monthly performance" --type report
```
Types: caption, reel, seo, ad, email, whatsapp, report, landing, proposal, reply, content, calendar, review, gbp, video, code

Fine-tune ke liye: `train.ipynb` Colab me (step-by-step: `TRAINING-GUIDE.md`). Adapter save naam: `angel-vyomrix-fast-adapter`.

## Files
- `train.ipynb` — Colab fine-tune notebook (Qwen2.5-Coder-1.5B-Instruct + LoRA, Angel v2 fast)
- `data/training-example.jsonl` — 45 Angel/Vyomrix training examples (30 marketing Reel+Ads heavy + 15 coding)
- `scripts/generate.py` — bina API ke draft generator
- `TRAINING-GUIDE.md` — Colab T4 step-by-step
- `BRANDING.md` — VYOMRIX DIGITAL branding + Starter positioning
