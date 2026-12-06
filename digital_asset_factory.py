#!/usr/bin/env python3
"""
Digital Asset Factory - Autonomous Micro-Niche Product Generator
Generates high-value digital assets, guides, and monetizable CSV datasets from scratch.
"""

import os
import sys
import json
import csv
from datetime import datetime
from pathlib import Path

NICHE_TEMPLATES = {
    "solopreneur_ai": {
        "title": "The $10k/Month Solopreneur AI Stack & Prompt Vault",
        "description": "Exhaustive playbook and 50+ battle-tested prompts for automating marketing, sales, and product delivery.",
        "assets": [
            {"category": "Marketing", "title": "Viral Twitter Thread Generator", "prompt": "Act as a growth marketer. Write a 5-tweet thread about [TOPIC] that hooks readers in the first line, uses data points, and ends with a strong CTA."},
            {"category": "Sales", "title": "High-Converting Cold Email Sequence", "prompt": "Write a 3-part cold email sequence for B2B SaaS targeting [ROLE]. Emphasize pain point [PAIN] and offer a low-friction 15-min audit."},
            {"category": "Product", "title": "Micro-SaaS Feature Specifier", "prompt": "Draft a lean PRD for a single-feature micro-SaaS solving [PROBLEM]. Include user story, acceptance criteria, and monetization model."},
            {"category": "Operations", "title": "Customer Support Auto-Triage", "prompt": "Create a classification prompt for incoming support tickets into Bug, Feature Request, Billing, and General Inquiry with priority scores."}
        ]
    },
    "indie_hacker_growth": {
        "title": "Indie Hacker Zero-Dollar Launch Playbook",
        "description": "Step-by-step framework to launch on Product Hunt, Hacker News, and Reddit without spending a dime on ads.",
        "assets": [
            {"category": "Launch", "title": "Product Hunt First-Comment Hook", "prompt": "Write an authentic, founder-story first comment for Product Hunt launching [PRODUCT]. Keep it humble, highlight the core problem, and invite feedback."},
            {"category": "Community", "title": "Reddit Value-First Post", "prompt": "Write a detailed case study post for r/SaaS detailing how you built [PRODUCT] to $1K MRR, sharing exact metrics, tech stack, and mistakes made."},
            {"category": "PR", "title": "Cold Pitch to Newsletter Curators", "prompt": "Draft a 60-word pitch to a newsletter curator featuring your new tool [PRODUCT] with a focus on reader value and exclusive discount."}
        ]
    }
}

def generate_digital_asset(niche_key: str):
    if niche_key not in NICHE_TEMPLATES:
        niche_key = "solopreneur_ai"
    
    template = NICHE_TEMPLATES[niche_key]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    print(f"[*] Initializing Digital Asset Factory for niche: {niche_key}")
    print(f"[*] Generating product: {template['title']}")
    
    # 1. Create Markdown Guide
    md_filename = f"asset_{niche_key}_{timestamp}.md"
    md_content = f"""# {template['title']}
*Generated autonomously by Digital Asset Factory*
*Date: {datetime.now().strftime('%Y-%m-%d')}*

## Overview
{template['description']}

## Included Assets & Prompt Vault
"""
    for i, asset in enumerate(template['assets'], 1):
        md_content += f"""
### {i}. [{asset['category']}] {asset['title']}
**Prompt Template:**
```text
{asset['prompt']}
```
"""

    md_content += """
---
## Monetization & Distribution Plan
1. **Gumroad / Pay-What-You-Want:** List this markdown file as a digital product ($0+ minimum price).
2. **Twitter/X Distribution:** Share asset #1 as a free thread preview with a link to download the full vault.
3. **Reddit / IndieHackers:** Post asset #2 summary to build authority and drive organic traffic.
"""
    
    with open(md_filename, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[+] Successfully generated Markdown product: {md_filename}")

    # 2. Create CSV Dataset (Data Arbitrage)
    csv_filename = f"dataset_{niche_key}_{timestamp}.csv"
    csv_fields = ["Category", "Asset Title", "Prompt Template", "Suggested Price", "Monetization Channel"]
    
    with open(csv_filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=csv_fields)
        writer.writeheader()
        for asset in template['assets']:
            writer.writerow({
                "Category": asset["category"],
                "Asset Title": asset["title"],
                "Prompt Template": asset["prompt"],
                "Suggested Price": "$9.00",
                "Monetization Channel": "Gumroad / LemonSqueezy"
            })
    print(f"[+] Successfully generated CSV dataset: {csv_filename}")
    
    print(f"\n🎉 DIGITAL ASSET READY FOR MONETIZATION!")
    print(f"    - Product File: {md_filename}")
    print(f"    - CSV Arbitrage File: {csv_filename}")
    return md_filename, csv_filename

if __name__ == "__main__":
    niche = sys.argv[1] if len(sys.argv) > 1 else "solopreneur_ai"
    generate_digital_asset(niche)
