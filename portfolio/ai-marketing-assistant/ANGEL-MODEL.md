# Angel — VYOMRIX DIGITAL Model Card

**Official model name: Angel**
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
- **Base:** `Qwen/Qwen2.5-1.5B-Instruct` (Hugging Face)
- **Technique:** LoRA fine-tune (peft, 4-bit quantization for free GPU)
- **Adapter name:** `angel-vyomrix-adapter`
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
Types: caption, reel, seo, ad, email, whatsapp, report, landing, proposal, reply, content, calendar, review, gbp

Fine-tune ke liye: `train.ipynb` Colab me (step-by-step: `TRAINING-GUIDE.md`). Adapter save naam: `angel-vyomrix-adapter`.

## Files
- `train.ipynb` — Colab fine-tune notebook (Qwen2.5-1.5B-Instruct + LoRA)
- `data/training-example.jsonl` — 30 Angel/Vyomrix training examples (Reel + Ads heavy)
- `scripts/generate.py` — bina API ke draft generator
- `TRAINING-GUIDE.md` — Colab T4 step-by-step
- `BRANDING.md` — VYOMRIX DIGITAL branding + Starter positioning
