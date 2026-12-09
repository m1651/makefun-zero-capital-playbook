#!/usr/bin/env python3
"""Writes the 72-hour zero-capital $500 playbook to /output/entry.txt."""

import os

PLAYBOOK = (
    "72-HOUR $0-TO-$500 PLAYBOOK. AI coding assistant, $0 upfront, paid on completion.\n"
    "H0-8 (8h): With your AI coding assistant build 3 demos: Shopify speed fix, "
    "Notion onboarding automation, booking page.\n"
    "1. Upwork, 24h, $150. Buyer: Shopify owner whose 6.2s checkout loses sales. "
    "Deliverable: speed-fix patch + Lighthouse before/after. "
    'Send: "Hi [name], your store loads in 6.2s; I cut one to 1.8s. '
    "$150 flat, 24h, pay only when Lighthouse is under 2s. Start?\"\n"
    "2. Fiverr buyer request, 24h, $200. Buyer: Notion consultant hand-onboarding each client for 2h. "
    "Deliverable: automated onboarding workspace. "
    'Send: "I built a Notion onboarding system cutting setup 2h to 10 min. '
    '$200, 24h, pay on delivery. Demo?"\n'
    "3. Cold email via Hunter.io, 16h, $150. Buyer: gym owner with no online booking. "
    "Deliverable: one-page booking site. "
    'Send: "Your gym takes no online bookings. I built one for a gym '
    'like yours: $150, live in 16h, pay on launch. Link?"\n'
    "Totals: 8+24+24+16=72h. $150+$200+$150=$500. $0 spent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
