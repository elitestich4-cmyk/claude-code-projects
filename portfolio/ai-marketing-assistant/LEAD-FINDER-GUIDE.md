# Lead Finder Guide — VYOMRIX DIGITAL / Angel

Local business ko WhatsApp se reach karke kaam lene ke liye Angel ka lead finder: pehle Google listing se real businesses dhundo, sheet banao, har draft tum approve karo, phir tum khud apne WhatsApp se bhejo.

**Script khud WhatsApp message nahi bhejta.** Ye sirf sheet + draft + `wa.me` link banata hai.

## Test sample (REAL, DEMO nahi)

- Date: 2026-12-12
- Search: Google Places se `bakery in Lucknow`
- Total leads sheet me: **5 real businesses** (naam, area, rating, public phone, Google Maps link, website — sab listing me jaisa dikha, waisa hi liya; koi number/URL invent nahi kiya)
- `has_website`: **3** — Buttercup Bungalow, The Hazelnut Factory - Cafe in Lucknow, Easy Celebrations
- `no_website_found_in_listing`: **2** — Garden Bakery, The Cherry Tree Cafe
- Files: `lead-data/bakery-lucknow.csv` (input), `lead-output/bakery-lucknow-prospects.csv` + `lead-output/bakery-lucknow-prospects.md` (output sheet)
- Ye sheet test hai — **kisi ko koi message bheja nahi gaya hai.** Bhejna tumhara kaam hai, approve karke.

## Pehle ye samjho: asal list ke liye city + niche tum doge

Is baar test ke liye sirf hamara purana example `bakery in Lucknow` use hua hai. Asal kaam ke liye tumhe city + niche dena hoga, jaise:

- `cafe in Kanpur`
- `coaching in Indore`
- `bakery in Lucknow`

Bina city+niche ke list mat banao — galat sheher/niche ke leads par time aur bharosa dono waste hoga.

## Step 1 — Google Maps / Places me search karo

1. Wabi chat me bolo: `"<niche> in <city>"`, ya Google Maps me khud search karo. Example: `bakery in Lucknow`.
2. Har business ke listing se sirf ye lo jo wahan dikhe:
   - naam (business name)
   - category (bakery / cafe / coaching aadi)
   - area aur city (address se)
   - rating (agar listing me dikhe)
   - Google Maps link (listing wala link)
   - public business phone (sirf agar listing me diya ho)
   - website link (sirf agar listing me diya ho)
3. **Number ya website invent mat karo.** Phone na dikhe to phone khaali rakho. Website link na dikhe to website khaali rakho — script usko `no_website_found_in_listing` mark karega (matlab: listing me website link nahi mila; pakka ye nahi ki website hai hi nahi, listing adhoori ho sakti hai).

## Step 2 — Raw input banao (CSV ya JSON)

Ek CSV file banao, header exactly ye rakho (order chalta hai, naam zaroori hai):

```csv
name,category,area,city,phone_public,rating,google_maps_url,website
Garden Bakery,bakery,Indira Nagar,Lucknow,+91 70077 98381,4.2,https://www.google.com/maps/search/?api=1&..., 
```

Fields:

- `name` — business ka naam (zaroori)
- `category` — niche/type, jaise `bakery`, `cafe`, `coaching`
- `area`, `city` — address se area aur sheher
- `phone_public` — sirf public business number, jaise listing me dikha. Personal/private number kabhi mat likho.
- `rating` — listing wali rating, na ho to khaali
- `google_maps_url` — listing ka Google Maps link
- `website` — listing me website link dikhe to wahi URL, warna khaali

JSON bhi chalega: list of objects, ya `{"leads": [...]}`. Wahi field naam rakho.

## Step 3 — Script chalao (prospect sheet banao)

```bash
python3 scripts/find_leads.py --input lead-data/bakery-lucknow.csv --city Lucknow --niche bakery --output lead-output/bakery-lucknow-prospects.csv --source-note "REAL test: Google Places search 'bakery in Lucknow' on 2026-12-12"
```

Asal list ke liye apna file/city/niche daal do:

```bash
python3 scripts/find_leads.py --input lead-data/<your-file>.csv --city "<city>" --niche "<niche>" --output lead-output/
```

Flags:

- `--input` — raw leads CSV/JSON (zaroori)
- `--city` — input me city khaali ho to ye bhar dega
- `--niche` — input me category khaali ho to ye bhar dega
- `--output` — output folder, ya `.csv` file path. `.csv` doge to usi naam ki `.md` bhi side me banegi. Folder doge to `prospect-sheet.csv` + `prospect-sheet.md` banegi.
- `--source-note` — optional, sheet ke upar source/date likhne ke liye

Output me milega:

- Prospect sheet CSV + readable Markdown
- Har lead ke liye `https://wa.me/<sirf digits>` WhatsApp link — **sirf jab public phone diya ho.** Phone na ho to link khaali rehta hai, script number guess nahi karta.
- Har lead ke liye personalized Hinglish outreach draft (do variants, neeche dekho)
- `website_status` aur `offer_type` column
- `status` column: `new` se shuru (`new / approved / sent / replied / no`)

## website_status aur offer_type (sheet ka sabse important hissa)

| website_status | offer_type | Matlab | Draft me offer |
|---|---|---|---|
| `no_website_found_in_listing` | `website` | Listing/input me website link nahi mila (pakka claim nahi ki website hai hi nahi) | Kam price website + free trial reel/ad demo |
| `has_website` | `reel-seo` | Listing me website link mila | Reel / SEO / ad starter + free trial demo (website wala offer nahi) |

Sheet me `offer_type=website` wale leads upar pehle aate hain. **In bina-website-link wale leads ko pehle approach karna zyada sahi rahega** — website offer unke liye seedha pain point hai. `offer_type` se filter karke pehle unki list alag dekho.

## Bina website wale business = kam price website offer

1. Listing me website link dekho. Na dikhe to lead ko `no_website_found_in_listing` rakho — draft me script khud likhta hai "listing me website link nahi mila, ho sakta hai listing adhoori ho" — is wording ko mat badlo, taaki galat pakka claim na ho.
2. Un leads ke liye draft website wala rakho: kam price me simple mobile-friendly website + saath me free trial reel/ad demo.
3. **Price ki specific rakam draft me nahi hoti.** Wahan placeholder rehta hai: `[kam price yahan bharo - bhejne se pehle tum khud confirm karoge]`. Bhej­ne se pehle **tum apni kam price khud bharo/confirm karo.** Script koi price invent nahi karta, koi fake promise nahi deta.
4. Sheet me `status` ko `approved` karo, phir khud apne WhatsApp se bhejo.
5. `has_website` walo ko website offer mat bhejo — unke liye reel/SEO/ad wala draft hi sahi hai.

## Step 4 — Sheet padho aur approve karo

1. `lead-output/*.md` kholo, har lead ka draft padho.
2. Naam/area/rating galat lage to pehle input fix karke script dobara chalao.
3. Jis lead ko bhej­na hai, uska `status` badlo: `new` -> `approved`.
4. Website wale draft me price placeholder **zaroor bharo** (Step "Bina website wale business" dekho), warna draft adhoora jayega.

## Step 5 — Khud WhatsApp se bhejo

1. Lead ka `wa.me` link kholo (phone public ho tabhi hoga). Na ho to us lead ko abhi skip karo — number guess mat karo.
2. Approved draft copy karke apne WhatsApp se bhejo. Ek-ek karke, personal tareeke se.
3. Bhej­ne ke baad `status` = `sent`. Reply aaye to `replied`. Mana kare ya `NO` bole to `status` = `no` — **use dobara kabhi mat bhejo.**
4. Baat aage bade to free trial reel/ad demo banao, dikhao, pasand aaye tabhi kaam/price ki baat pakki karo.

## Saaf limits (ye rules kabhi mat todo)

- Script khud WhatsApp message **nahi** bhejta. Bhejna hamesha tum karoge, apne number se.
- Sirf **public business numbers** use karo. Personal/private number guess karna, kharidna ya bina ijazat lena — bilkul nahi.
- **Bulk spam nahi.** Blast/broadcast wale tareeke mat apnao; har message personal, approve karke bhejo. Zyada tez bhejne se number ban ho sakta hai aur bharosa kharab hota hai.
- Jisne **mana kar diya (`no`), use dobara nahi** bhejna. Reply na aaye to bhi baar-baar peeche mat pado.
- Koi **fake price, fake result, fake client, guarantee** mat likho. Website ka price placeholder tum khud confirm karke bharoge.
- `no_website_found_in_listing` ka matlab pakka "website nahi hai" **nahi** hai — sirf ye ki listing me website link nahi mila. Draft ki wording isi hisab se hai, waisi hi bhejo.
- Ye sheet sirf test/asli leads ki list hai — kisi business ne reply kiya ya kaam diya, ye tabhi likho jab sach me hua ho.

## Troubleshooting

- **WhatsApp link khaali hai:** Input me `phone_public` nahi diya, ya number bohot chhota/galat format hai. Listing dobara dekho; public number dikhe tabhi bharo, warna lead skip rakho.
- **Galat website_status:** Input me `website` column check karo. URL diya hai to `has_website`, khaali hai to `no_website_found_in_listing`. Tum chaaho to input me `website_status` seedha bhi de sakte ho (`has_website` / `no_website_found_in_listing`).
- **Draft me galat naam/area:** Input CSV fix karo aur script dobara chalao — draft hamesha input se banta hai.
- **CSV khule na:** Sheet spreadsheet me UTF-8 me kholo; draft me newlines hain isliye CSV rows lambi dikhengi, ye normal hai.
