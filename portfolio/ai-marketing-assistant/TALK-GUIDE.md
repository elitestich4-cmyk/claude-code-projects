# Angel Talk System — Guide (VYOMRIX DIGITAL)

Angel se customer **baat karke** apna kaam karwa sakta hai. Do tareeke hain — dono isi repo me hain:

| Tareeka | File | Kiske liye |
|---|---|---|
| CLI Talk (terminal chat) | `scripts/talk.py` | Tum khud test/draft banane ke liye |
| Web Talk Demo (browser chat) | `angel-talk-demo.html` | Website par customer ke liye widget |

Dono bina server/API key ke template fallback par chalte hain. Real smart jawab ke liye Colab fine-tune adapter ya API key lagegi (neeche Limits dekho).

## 1. Customer kaise baat karega (CLI)

```bash
cd portfolio/ai-marketing-assistant
python3 scripts/talk.py
```

Phir customer Hinglish/English me likhega, Angel intent samjhega:

```
Customer: bakery Lucknow ke liye reel banao
Angel: Ye raha tumhara reel draft — Hook, shots, caption + CTA...

Customer: seo karo bakery Lucknow ke liye
Angel: Ye raha tumhara seo draft — Meta title, keywords, headings, FAQ...

Customer: landing page code banao bakery ke liye
Angel: Ye raha tumhara code draft — HTML landing page...

Customer: price kya hai?
Angel: Starter Rs 14,999 ... Growth Rs 29,999 ... Scale Rs 59,999 ...

Customer: demo book karo
Angel: Business, city aur offer bata do...

Customer: exit
```

**Intents jo Angel samajhta hai:** reel/caption, SEO, code (HTML/Python/JS/JSON-LD), ad, WhatsApp/reply, email, price/package, demo booking.
**Commands:** `help` (poori list), `demo` (3 sample drafts: reel + seo + code), `exit`/`bye` (baat band).
Customer pehle apna business bata de (jaise "meri bakery hai Lucknow me") to Angel topic yaad rakhega — uske baad sirf "seo bhi karo" likhne par bhi wahi topic use hoga.

Test bina khole (pipe):
```bash
printf 'bakery ke liye reel banao\nseo karo bakery Lucknow ke liye\nlanding page code banao bakery ke liye\nexit\n' | python3 scripts/talk.py
```

**Real AI try karna ho to:**
```bash
export GROQ_API_KEY="apni_free_key"   # groq.com se free
python3 scripts/talk.py --llm groq
# bina key ke bhi chalega — template fallback, error nahi aayega
```

## 2. Website me embed (Web Demo)

`angel-talk-demo.html` ek **standalone demo page** hai — file kholo, chat chal jayega, koi server/library nahi chahiye.

Website me lagane ke liye 3 hisse copy karo (file ke andar comments me hain):
1. `<style>` se `.angel-talk-widget` wale rules
2. `<section class="angel-talk-widget">...</section>` HTML block
3. Neeche wala `<script>` block

Teeno apni site ke `<body>` me, `</body>` se pehle laga do. Bas — widget live. Chat window browser ke JS intent logic se demo jawab deti hai (reel/SEO/code/ad/price/demo ke short drafts).

**Mic/Voice button:** Browser me `SpeechRecognition` support ho (Chrome/Android par aksar hota hai) to "Boliye" button dikhega — dabao, bolo, Angel jawab dega. Support na ho to button **nahi dikhega**, text se hamesha chalega. Koi jaruri dependency nahi dali hai.

## 3. Wapzen (WhatsApp) se fark

- **Ye Talk system website/CLI hai:** customer website par ya terminal me likhega, jawab turant milega. Koi number connect nahi karna, koi QR scan nahi.
- **Wapzen alag cheez hai:** wo tumhara **WhatsApp number** connect karke (QR scan) 24/7 auto-reply + voice calls deta hai. WhatsApp par customer aayega to uska jawab milega.
- Dono ek saath chal sakte hain: website par Angel Talk (demo/draft/raasta), WhatsApp par Wapzen (real customer baatcheet). Lekin ye demo chat **WhatsApp se connected nahi hai** — isme bheja message kisi WhatsApp number par nahi jata.

## 4. Limits (honest)

- Ye chhota model setup template fallback par hai: intent samajh ke usi type ka draft deta hai, free-form smart baatcheet **nahi** karta. Ajeeb sawal par ye "saaf likho" bolkar examples dega.
- Real smart jawab ke liye: (a) Colab T4 par `train.ipynb` fine-tune karke adapter lagani hogi, ya (b) `--llm groq/openai` ke saath API key. Bina uske ye demo-level hi hai.
- Angel khud booking confirm, payment, website deploy, post ya ad run **nahi** karta. Draft banata hai — tum approve karke use karo.
- Price/package jawab repo ke website packages (14,999 / 29,999 / 59,999) se aata hai, ad spend alag hai, exact scope demo call par confirm hota hai. Fake discount/guarantee Angel nahi bolega.
- Web demo ka backend koi server nahi hai — chat history kahin save/store nahi hoti, koi CRM/leads system jude nahi hai. Leads chahiye to WhatsApp/CRM alag se connect karna hoga.

## 5. Files

- `scripts/talk.py` — CLI chat loop (generate.py logic, --llm fallback)
- `angel-talk-demo.html` — website chat widget demo (voice button supported browser me)
- `data/training-example.jsonl` — talk QA examples bhi shamil (customer price pucche → jawab, reel banao → draft, code banao → draft)
- `ANGEL-MODEL.md` — Talk System section
