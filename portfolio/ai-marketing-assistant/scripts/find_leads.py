#!/usr/bin/env python3
"""Angel Lead Finder - VYOMRIX DIGITAL.

Raw local-business leads (CSV/JSON) se clean prospect sheet banata hai:
CSV + Markdown, wa.me link sirf public phone ho tab, website_status aur
offer_type ke hisab se alag outreach draft, aur status column.

Input fields (aliases chalenge):
  name, category/niche, area, city, phone_public, rating,
  google_maps_url, website, website_status, status

website_status values:
  has_website                    - listing/input me website URL mila
  no_website_found_in_listing    - listing/input me website URL nahi mila
                                   (pakka claim NAHI ki website hai hi nahi;
                                   listing adhoori ho sakti hai)

offer_type:
  website  - no_website_found_in_listing wale (kam price website offer)
  reel-seo - has_website wale (reel/SEO/ad offer, website offer nahi)

Safety: script khud WhatsApp message NAHI bhejta. Phone invent/guess nahi
karta; public phone na ho to whatsapp_link khaali rehta hai. Price ki koi
rakam invent nahi karta - website draft me placeholder rehta hai jo bhejne
se pehle tumhe khud bharna/confirm karna hota hai.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

AGENCY = "VYOMRIX DIGITAL"
PRICE_PLACEHOLDER = "[kam price yahan bharo - bhejne se pehle tum khud confirm karoge]"
ALLOWED_STATUS = {"new", "approved", "sent", "replied", "no"}
HAS_WEBSITE = "has_website"
NO_WEBSITE = "no_website_found_in_listing"

OUTPUT_FIELDS = [
    "name", "category", "area", "city", "phone_public", "whatsapp_link",
    "rating", "google_maps_url", "website", "website_status", "offer_type",
    "outreach_draft", "status",
]


def first_value(row, keys):
    for key in keys:
        val = row.get(key)
        if val is not None and str(val).strip() != "":
            return str(val).strip()
    return ""


def normalize_phone_digits(phone):
    """Sirf digits rakho. India local-business context me 10-digit number
    par 91 prefix lagta hai; 0 se shuru 11-digit par 0 hata kar 91 lagta hai.
    Baaki numbers jaisa hai waisa (international digits)."""
    digits = re.sub(r"\D", "", phone or "")
    if not digits:
        return ""
    if len(digits) == 10:
        return "91" + digits
    if len(digits) == 11 and digits.startswith("0"):
        return "91" + digits[1:]
    return digits


def whatsapp_link(phone):
    digits = normalize_phone_digits(phone)
    if 10 <= len(digits) <= 15:
        return "https://wa.me/" + digits
    return ""


def website_status_of(row, website):
    explicit = first_value(row, ["website_status"]).lower()
    if explicit in (HAS_WEBSITE, NO_WEBSITE):
        return explicit
    if website:
        return HAS_WEBSITE
    return NO_WEBSITE


def location_phrase(area, city):
    parts = [p for p in (area, city) if p]
    return ", ".join(parts)


def rating_phrase(rating):
    if rating:
        return f" Google listing par {rating} rating dekh kar laga ki log aapko pasand karte hain."
    return ""


def outreach_draft(lead):
    name = lead["name"]
    loc = location_phrase(lead["area"], lead["city"])
    loc_part = f" ({loc})" if loc else ""
    rating_line = rating_phrase(lead["rating"])
    if lead["offer_type"] == "website":
        return (
            f"Namaste, main {AGENCY} se baat kar raha hoon.\n"
            f"Maine {name}{loc_part} ka Google listing dekha - listing me website "
            f"link nahi mila. Ho sakta hai listing adhoori ho, isliye main pakka "
            f"yeh nahi keh raha ki website hai hi nahi.{rating_line}\n"
            f"Agar aapke paas abhi simple website nahi hai, toh hum kam price me "
            f"ek simple mobile-friendly website bana sakte hain. "
            f"Price: {PRICE_PLACEHOLDER}.\n"
            f"Saath me pehle ek free trial reel/ad demo bhi bana dunga taaki aap "
            f"kaam dekh sako. Pasand aaye tabhi aage badhenge, koi dabav nahi.\n"
            f"Agar interested ho toh reply kar dijiye. - {AGENCY}"
        )
    return (
        f"Namaste, main {AGENCY} se baat kar raha hoon.\n"
        f"Maine {name}{loc_part} ka Google listing dekha.{rating_line}\n"
        f"Aapke liye hum chhote budget me reel + SEO/ad ka starter bana sakte hain. "
        f"Pehle ek free trial reel/ad demo bana dunga taaki aap kaam dekh sako. "
        f"Pasand aaye tabhi aage badhenge, koi dabav nahi.\n"
        f"Agar interested ho toh reply kar dijiye. - {AGENCY}"
    )


def normalize_row(raw, city_flag, niche_flag):
    row = {str(k).strip(): v for k, v in dict(raw).items()}
    # "area/city" combined key support
    combined = first_value(row, ["area/city", "area_city"])
    name = first_value(row, ["name", "business_name", "title"])
    if not name:
        return None
    category = first_value(row, ["category", "niche", "primary_type", "type"])
    if not category:
        category = first_value(row, ["categories"])
    area = first_value(row, ["area", "locality", "neighborhood", "neighbourhood"])
    city = first_value(row, ["city"])
    if combined and not area:
        area = combined
    if city_flag and not city:
        city = city_flag
    if niche_flag and not category:
        category = niche_flag
    phone = first_value(row, ["phone_public", "public_phone", "phone", "phone_number"])
    rating = first_value(row, ["rating"])
    maps_url = first_value(row, ["google_maps_url", "google_maps_uri", "maps_url", "maps_link"])
    website = first_value(row, ["website", "website_url", "website_uri", "site"])
    w_status = website_status_of(row, website)
    status = first_value(row, ["status", "lead_status"]).lower()
    if status not in ALLOWED_STATUS:
        status = "new"
    lead = {
        "name": name,
        "category": category,
        "area": area,
        "city": city,
        "phone_public": phone,
        "whatsapp_link": whatsapp_link(phone),
        "rating": rating,
        "google_maps_url": maps_url,
        "website": website,
        "website_status": w_status,
        "offer_type": "website" if w_status == NO_WEBSITE else "reel-seo",
        "status": status,
    }
    lead["outreach_draft"] = outreach_draft(lead)
    return lead


def read_input(path, city_flag, niche_flag):
    p = Path(path)
    if p.suffix.lower() == ".json":
        data = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            rows = None
            for key in ("leads", "prospects", "data", "items"):
                if isinstance(data.get(key), list):
                    rows = data[key]
                    break
            if rows is None:
                rows = [data]
        else:
            rows = data
    else:
        with p.open(newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
    leads = []
    skipped = 0
    for raw in rows:
        lead = normalize_row(raw, city_flag, niche_flag)
        if lead is None:
            skipped += 1
        else:
            leads.append(lead)
    # Priority: pehle offer_type=website (no_website_found_in_listing),
    # phir original order stable rakho.
    leads.sort(key=lambda l: 0 if l["offer_type"] == "website" else 1)
    return leads, skipped


def resolve_outputs(output_arg):
    if not output_arg:
        out = Path("lead-output")
        return out / "prospect-sheet.csv", out / "prospect-sheet.md"
    p = Path(output_arg)
    if p.suffix.lower() == ".csv":
        return p, p.with_suffix(".md")
    if p.suffix.lower() == ".md":
        return p.with_suffix(".csv"), p
    return p / "prospect-sheet.csv", p / "prospect-sheet.md"


def write_outputs(leads, city_flag, niche_flag, source_note, csv_path, md_path):
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        for lead in leads:
            writer.writerow({k: lead.get(k, "") for k in OUTPUT_FIELDS})

    with_phone = sum(1 for l in leads if l["whatsapp_link"])
    has_web = sum(1 for l in leads if l["website_status"] == HAS_WEBSITE)
    no_web = sum(1 for l in leads if l["website_status"] == NO_WEBSITE)
    lines = []
    lines.append("# Angel Lead Finder - prospect sheet")
    lines.append("")
    lines.append(f"- Agency / model: {AGENCY} / Angel")
    if city_flag:
        lines.append(f"- City: {city_flag}")
    if niche_flag:
        lines.append(f"- Niche: {niche_flag}")
    if source_note:
        lines.append(f"- Source note: {source_note}")
    lines.append(f"- Total leads: {len(leads)}")
    lines.append(f"- Public phone ke saath (WhatsApp link hai): {with_phone}")
    lines.append(f"- Bina public phone ke (link khaali): {len(leads) - with_phone}")
    lines.append(f"- {HAS_WEBSITE}: {has_web}")
    lines.append(f"- {NO_WEBSITE}: {no_web}")
    lines.append("")
    lines.append("> Priority note: `offer_type=website` wale leads (jinki listing me "
                 "website link nahi mila) upar pehle rakhe hain - inko pehle approach "
                 "karna zyada sahi rahega. `no_website_found_in_listing` ka matlab "
                 "pakka 'website nahi hai' NAHI hai; listing adhoori ho sakti hai.")
    lines.append("")
    lines.append("> Safety: script khud WhatsApp message nahi bhejta. Har draft tum "
                 "approve karke khud apne WhatsApp se bhejo. Sirf public business "
                 "numbers use karo. Draft me price placeholder hai - bhejne se pehle "
                 "apni kam price khud bharo/confirm karo.")
    lines.append("")
    for i, lead in enumerate(leads, 1):
        lines.append(f"## {i}. {lead['name']} [{lead['offer_type']}]")
        lines.append("")
        lines.append(f"- Category: {lead['category'] or '-'}")
        lines.append(f"- Area: {lead['area'] or '-'}")
        lines.append(f"- City: {lead['city'] or '-'}")
        lines.append(f"- Public phone: {lead['phone_public'] or '(input me nahi diya)'}")
        lines.append(f"- WhatsApp link: {lead['whatsapp_link'] or '(khaali - public phone nahi hai, number guess nahi kiya)'}")
        lines.append(f"- Rating: {lead['rating'] or '-'}")
        lines.append(f"- Google Maps: {lead['google_maps_url'] or '-'}")
        lines.append(f"- Website (listing/input se): {lead['website'] or '-'}")
        lines.append(f"- website_status: {lead['website_status']}")
        lines.append(f"- offer_type: {lead['offer_type']}")
        lines.append(f"- status: {lead['status']}")
        lines.append("")
        lines.append("Outreach draft (approve karke khud bhejo):")
        lines.append("")
        lines.append("```text")
        lines.append(lead["outreach_draft"])
        lines.append("```")
        lines.append("")
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return with_phone, has_web, no_web


def main(argv=None):
    ap = argparse.ArgumentParser(description="Angel Lead Finder - VYOMRIX DIGITAL local business leads se prospect sheet")
    ap.add_argument("--input", required=True, help="raw leads CSV/JSON file")
    ap.add_argument("--city", default="", help="city (input me city khaali ho to yahi lagega)")
    ap.add_argument("--niche", default="", help="niche/category (input me category khaali ho to yahi lagega)")
    ap.add_argument("--output", default="", help="output folder, ya .csv/.md file path (default: lead-output/)")
    ap.add_argument("--source-note", default="", help="optional source note markdown me likhne ke liye, e.g. real Places search date")
    args = ap.parse_args(argv)

    leads, skipped = read_input(args.input, args.city.strip(), args.niche.strip())
    if not leads:
        print("ERROR: input me koi valid lead nahi mila (name zaroori hai).", file=sys.stderr)
        return 2
    csv_path, md_path = resolve_outputs(args.output)
    with_phone, has_web, no_web = write_outputs(leads, args.city.strip(), args.niche.strip(), args.source_note.strip(), csv_path, md_path)
    print(f"LEADS_TOTAL={len(leads)}")
    print(f"SKIPPED_NO_NAME={skipped}")
    print(f"WITH_PUBLIC_PHONE={with_phone}")
    print(f"WITHOUT_PUBLIC_PHONE={len(leads) - with_phone}")
    print(f"HAS_WEBSITE={has_web}")
    print(f"NO_WEBSITE_FOUND_IN_LISTING={no_web}")
    print(f"OFFER_WEBSITE={no_web}")
    print(f"OFFER_REEL_SEO={has_web}")
    for lead in leads:
        wa = lead["whatsapp_link"] or "(no public phone)"
        print(f"- {lead['name']} | {lead['offer_type']} | {lead['website_status']} | {lead['status']} | {wa}")
    print(f"CSV_OUTPUT={csv_path}")
    print(f"MD_OUTPUT={md_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
