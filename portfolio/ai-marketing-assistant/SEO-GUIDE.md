# SEO-GUIDE — VYOMRIX DIGITAL

Angel SEO system — how Vyomrix Digital ranks local clients and reports to them.
Tagline: Your business, growing online every day.

## 1) What Angel SEO does
Angel (scripts/generate.py --type seo) now outputs a full SEO plan per topic:
Meta title, meta description, keyword cluster, URL, H1–H3 headings, 150-word intro,
FAQ 5, internal linking, GBP checklist, 30-day checklist. Template mode works
today without API key. With --llm groq/openai + key, the same prompt goes to a
free LLM and returns real AI text, else template fallback.

## 2) Keywords
- Primary: {topic}, best {topic}
- Long-tail: best {topic} near me, {topic} price/cost, {topic} online order,
  affordable {topic} in [city]
- Local: {topic} near me, {topic} in [city], top rated {topic}
- Vyomrix Digital keywords: digital marketing agency, SEO service, [city] agency,
  small business SEO, local SEO, Google Ads, Meta Ads, Reel marketing.
- Never use copied competitor text. Every page: 1 primary + variations.
- Numbers/prices/rankings: only client real data. Model never invents them.

## 3) On-page checklist (Angel SEO plan)
- [ ] Title 55–60 chars: {Topic} — Best Options & Prices | VYOMRIX DIGITAL
- [ ] Description 150–160 chars with CTA
- [ ] URL: /{topic-slug}/ short and clean
- [ ] H1 = primary keyword; H2 = benefits, options, price, reviews, FAQ; H3 = steps
- [ ] 150-word intro: problem -> solution -> proof -> CTA
- [ ] FAQ 5 with same phrasing users ask search engine
- [ ] Schema: LocalBusiness + FAQPage (JSON-LD) where applicable
- [ ] Images: compressed, alt = {topic}, real shop/product photos only
- [ ] Speed: mobile fast, no heavy sliders

## 4) Google Business Profile (GBP)
- [ ] Profile claimed + verified, category correct
- [ ] 10+ real photos (shop/product/logo/cover), updated monthly
- [ ] Timings, phone, WhatsApp, address correct
- [ ] Weekly 1 post (offer + CTA "Abhi call karo")
- [ ] Every review replied within 24 hours (Angel --type review)
- [ ] Q&A section up to date, services list filled

## 5) Content engine (30-day cycle)
- Week 1: On-page fix + GBP setup (Angel seo plan)
- Week 2: 2 blogs (--type content) + 4 Reels (--type reel/video) on {topic} keywords
- Week 3: Review request flow (--type whatsapp) + citations + outreach
- Week 4: GA4 + Search Console review, rank tracking, monthly report (--type report)

## 6) Monthly report to client
- Impressions, clicks, calls, directions, enquiries — real data only.
- Best performer + next month plan. Angel --type report gives template; fill real numbers.
- Never guarantee rank #1. Show trend, not fake promises.

## 7) Command AI (Angel works on command now)
- python3 scripts/generate.py --command "seo likho bakery ke liye"
- python3 scripts/generate.py --command "reel banao coaching ke liye"
- python3 scripts/generate.py --topic "bakery in Lucknow" --type seo
- With LLM: set GROQ_API_KEY (free) then add --llm groq. OpenAI: OPENAI_API_KEY + --llm openai.
  Generic openai-compatible: LLM_API_KEY + LLM_BASE_URL + --llm <provider>.
  No key = template fallback, still works.

## 8) Vyomrix Digital delivery promise
Draft by Angel, approve karke use karo. No post/send without owner approval.
No fake reviews, no fake ranks, no fake prices.
