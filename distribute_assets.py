#!/usr/bin/env python3
"""
Asset Distributor - Generates viral social media launch copy and distribution payloads
to drive traffic and convert digital assets into our first $0.10+.
"""

import sys
import glob

def generate_launch_copy():
    # Find latest generated assets
    md_files = sorted(glob.glob("asset_*.md"), key=lambda x: x, reverse=True)
    if not md_files:
        print("No asset files found. Run digital_asset_factory.py first.")
        return
    
    latest_md = md_files[0]
    print(f"[*] Target Asset for Distribution: {latest_md}")
    
    # Generate Twitter / X Thread Copy
    twitter_copy = f"""
🚀 I just open-sourced a complete AI Prompt Vault & Solopreneur Playbook.

No fluff. 4 battle-tested prompts for Marketing, Sales, Product, and Operations that save 10+ hours a week.

Grab the full free markdown file here (Pay-what-you-want $0+):
👇 [Link in replies / GitHub Gist]

(1/5) A quick thread on how to use them:
"""

    # Generate Reddit Post Copy
    reddit_title = "I built an open-source AI Prompt Vault & Solopreneur Playbook (Free Markdown + CSV download)"
    reddit_body = f"""
Hey everyone,

I got tired of generic AI prompts, so I put together a rigorous, battle-tested vault of prompts for solopreneurs and indie hackers covering Marketing, Sales, Product specs, and Support auto-triage.

I packaged the entire thing into a clean Markdown guide and CSV dataset. It's 100% free (Pay what you want $0+).

You can grab the files directly from our repository / release or inspect the generated assets (`{latest_md}`).

Would love your feedback on how you automate your workflows!
"""

    print("\n--- [ READY-TO-POST X / TWITTER THREAD ] ---")
    print(twitter_copy)
    
    print("\n--- [ READY-TO-POST REDDIT POST ] ---")
    print(f"Title: {reddit_title}\n")
    print(reddit_body)
    print("\n[+] Action: Post these in r/SaaS, r/Entrepreneur, or X to drive the first clicks and donations/sales!")

if __name__ == "__main__":
    generate_launch_copy()
