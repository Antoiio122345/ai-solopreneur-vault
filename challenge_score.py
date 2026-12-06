#!/usr/bin/env python3
"""
Challenge Scoreboard - Tracks Mystic Mike vs AI Pimp zero-to-one race.
"""

import json
import sys

LEDGER_FILE = "challenge_wallet.json"

def show_score():
    try:
        with open(LEDGER_FILE, "r") as f:
            data = json.load(f)
        print(f"\n🏆 === {data['challenge_name']} ===")
        print(f"Wallet Name: {data['wallet_name']} | Target: ${data['target_goal']:.2f}")
        print(f"Status: {data['status']}")
        print("-" * 40)
        for name, info in data['competitors'].items():
            print(f"Competitor: {name.upper()}")
            print(f"  Strategy: {info['strategy']}")
            print(f"  Balance:  ${info['balance']:.5f}")
        print("=" * 40)
    except Exception as e:
        print(f"Error loading ledger: {e}")

if __name__ == "__main__":
    show_score()
