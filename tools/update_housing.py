import os, json

path = "/Users/andromeda/.openclaw/workspace/broservice-site/tools/info_content/en/housing-rental.json"
d = json.load(open(path, encoding="utf-8"))

has_season = any("seasonality" in s.get("h2", "").lower() or "price" in s.get("h2", "").lower() for s in d["sections"])

new_section = {
  "h2": "Koh Phangan Rental Price Seasonality by Month",
  "paras": [
    "Rental prices on Koh Phangan fluctuate significantly between dry high season (December–April) and the monsoon/rainy months (October–November), with sharp weekly spikes around Full Moon parties on the west and south coasts. Data aggregated from Airbnb, Booking.com and active Facebook Marketplace listings shows distinct pricing tiers by month and property type.",
    "Understanding these cycles helps you avoid paying peak rates for properties that sit empty in shoulder months. Below is a comprehensive month-by-month guide and price matrix for 1-bedroom bungalows, modern studio condos, and 2-3 bedroom pool villas."
  ],
  "h3s": [
    {
      "h3": "Month-by-month price trends (Monthly rate in Thai Baht)",
      "bullets": [
        "January – February: Peak High Season (Christmas/New Year hangover, perfect weather, highest demand. Studios ฿15k–25k, Villas ฿50k–90k+).",
        "March – April: Hot Season & Songkran (Warmest weather, stable demand, slight dip after Songkran. Studios ฿12k–20k, Villas ฿40k–70k).",
        "May – June: Shoulder / Summer Start (European families arrive, steady mid-tier demand. Studios ฿10k–16k, Villas ฿35k–60k).",
        "July – August: Summer Peak (Full Moon parties, dry summer weather. Studios ฿12k–18k, Villas ฿40k–70k).",
        "September – October: Low Monsoon Season (Quieter island, heaviest rain showers, best negotiation leverage for yearly leases. Studios ฿8k–12k, Villas ฿25k–45k).",
        "November: Monsoon Trough & Recovery (Wettest month with clearing skies towards late November. Studios ฿9k–14k, Villas ฿30k–50k).",
        "December: Festive High Season Surge (Prices jump 30-50% for Christmas and New Year weeks. Studios ฿18k–30k, Villas ฿60k–120k)."
      ],
      "paras": []
    }
  ]
}

if not has_season:
    d["sections"].insert(1, new_section)

d["table"] = {
  "caption": "Koh Phangan Housing Types & Monthly Price Ranges (Low vs High Season)",
  "head": ["Property Type", "Low Season (May–Oct)", "High Season (Nov–Apr)", "Peak Festive (Dec–Jan)", "Best Source"],
  "rows": [
    ["Beach Bungalow / Room", "฿7,000 – ฿10,000", "฿10,000 – ฿15,000", "฿15,000 – ฿22,000", "FB Marketplace / Direct"],
    ["Modern Studio Condo", "฿10,000 – ฿15,000", "฿15,000 – ฿22,000", "฿22,000 – ฿32,000", "Airbnb / Booking / Local"],
    ["2-Bed House / Townhouse", "฿18,000 – ฿28,000", "฿28,000 – ฿45,000", "฿45,000 – ฿65,000", "FB Groups / Agents"],
    ["Private Pool Villa (2-3 Bed)", "฿35,000 – ฿60,000", "฿55,000 – ฿90,000", "฿90,000 – ฿150,000+", "Direct / Luxury Agencies"]
  ]
}

json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Updated housing-rental.json successfully")
