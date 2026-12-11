# Vyomrix Digital Model — complete agency assistant

## Purpose
Vyomrix Digital ke liye AI assistant jo website ki saari services ka content aur plan banaye,
taaki ek chhoti team bhi full-service agency jaisa output de sake.

## Kya kar sakta hai (15 services, website ke hisab se)
1. SEO — titles, keywords, headings, blog outlines
2. Local SEO + Google Business Profile — profile posts, review replies
3. Google Ads — headline + description set
4. Meta Ads — primary text, headline, CTA
5. Social Media — captions, calendar ideas
6. Reels/Video — hook, shot list, caption, hashtags
7. Content & Copywriting — blogs, product descriptions
8. Email Marketing — subject + body draft
9. WhatsApp/CRM — broadcast message, follow-up
10. Influencer Marketing — outreach DM, brief
11. Branding — tagline, bio, brand voice lines
12. Web/Software — hero copy, service page text
13. Analytics & Reporting — monthly summary draft (numbers tum doge)
14. Reputation — review reply drafts
15. Landing Pages/CRO — headline, section order, CTA suggestion

## Kya nahi karega (limits)
- Post/send nahi karega — har draft human approval ke baad jayega.
- Fake results, fake testimonials, guaranteed ranking/ROI claim nahi karega.
- Photo/video shoot nahi karega — real client media use hoga.
- Ad account, payment ya contract terna iske kaam nahi.
- Numbers (sales, ROAS) humesha client ke real data se aayenge.

## Aaj kaise use karein
1. Template version: `python3 scripts/generate.py --topic "client topic" --type caption` (types: caption, reel, seo, ad, email, whatsapp, report, landing, proposal, reply, content, calendar)
2. Fine-tune version: Colab me `train.ipynb` chalao (T4 GPU), data = `data/training-example.jsonl`
3. Roz ka flow: `DAILY-WORK.md` follow karo

## Demo data honesty
Training file me demo examples hain — real style tabhi aayega jab tumhare 20-50 real captions/posts/ads daaloge.
Model abhi "Vyomrix Digital ka kaam karne wala assistant" hai, "tumhare client ka style seekha hua model" nahi.
