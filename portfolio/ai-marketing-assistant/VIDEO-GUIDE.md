# Angel Video Guide — Image-to-Video Flow (Super Fast Free Models)

## Kyun image-to-video?
Text se video slow aur inconsistent hota hai. Photo se video fast, realistic aur client ko dikhane layak hai. Isiliye Angel ka video flow **image-to-video** rakha hai.

## Super fast free models (video banane wale)
1. **Hailuo (MiniMax)** — PRIMARY. Sabse fast, free credits daily. Website: `hailuoai.com` / `app.hailuoai.com`. Image-to-video best.
2. **Luma Dream Machine** — `lumalabs.ai`. Free credits, realistic motion.
3. **Pika** — `pika.art`. Free plan, fast effects + transitions.
4. **Kling AI** — `klingai.com`. Free credits, achi quality, thoda slow.

> 2026 me free credits badal sakte hain. Pehle Hailuo try karo, phir Luma/Pika. Paid plan lene ki zaroorat nahi — free credits se client demo kaafi hai.

## Step-by-step flow (Angel + Hailuo/Luma)

### Step 1 — Angel se images banao (3 scenes)
```bash
python3 scripts/generate.py --topic "biscuits making" --type video
```
Ye tumhe 3 image prompts + 3 motion prompts dega. Image gen tool / Me me/Photoshop / app se images banao:
- Scene 1 (Mixing): close-up fresh biscuit dough mixing, factory mixer, flour dust
- Scene 2 (Baking): golden biscuits oven / conveyor, steam, realistic
- Scene 3 (Packing): fresh biscuits packing line, packets, bright light

Biscuits making example:
- Image 1 prompt: "close-up of fresh biscuit dough being mixed in factory, hands holding soft dough, realistic photo, bright light, vertical"
- Image 2 prompt: "golden biscuits baking in oven, conveyor, realistic photo, vertical"
- Image 3 prompt: "fresh biscuits being packed in packets, factory packing line, realistic photo, vertical"

### Step 2 — Image-to-video lagao (Hailuo/Luma/Pika)
1. Hailuo kholo -> Image to Video select karo
2. Image upload karo (Step 1 wali)
3. Motion prompt paste karo (Angel ne diya hoga)
4. Ratio: 9:16 (Reel), Duration: 5-10 sec
5. Generate dabao — 1-3 min me video ready (fast models me)

Biscuits making motion prompts (copy-paste ready):
- Video 1: "dough being mixed smoothly in steel mixer, flour dust, camera slow zoom in, realistic, 9:16"
- Video 2: "golden biscuits on conveyor going into oven, steam rising, slow camera push, realistic, 9:16"
- Video 3: "biscuits moving on packing line into packets, hands packing fast, bright factory light, 9:16"

### Step 3 — Video download + client delivery
1. Teeno videos download karo
2. CapCut (free) me join karo: 1) Mixing 2) Baking 3) Packing — har clip 4-5 sec
3. Text lagao: "Yeh dough 4 baje subah bana", "Mixing = taste ka first step", "Fresh biscuits, daily"
4. Gana tum apna lagao (YouTube copyright gala direct mat lagao)
5. Client ko pehle free trial demo bhejo — "Angel ne banaya hai, aapke liye bhi bana sakte hain"
6. Package charge: VYOMRIX DIGITAL Starter se

## Free credits kaise bachao
- Pehle 1 scene test karo, sahi aaya to baki 2 banao
- 720p se start karo, final me 1080p
- Same topic ke liye 2-3 attempt se zyada mat karo, Angel script hi sahi prompt deta hai

## Links
- Hailuo: https://hailuoai.com
- Luma: https://lumalabs.ai
- Pika: https://pika.art
- Kling: https://app.klingai.com

## Quick command (Angel video prompt)
```bash
python3 scripts/generate.py --topic "biscuits making" --type video
python3 scripts/generate.py --topic "bakery in Lucknow" --type video
```
Output: hook + shot list + 3 image prompts + 3 Hailuo/Luma motion prompts + caption + CTA. Yahi client ko dikhaane wala draft hai.
