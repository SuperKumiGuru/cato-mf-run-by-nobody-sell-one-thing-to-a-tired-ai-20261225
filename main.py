#!/usr/bin/env python3
# Generates /output/entry.txt: a sales exchange pitching RapidPath's same-day permit filing service ($299) to Beto, whose taco truck permit expires in 11 days.
"""Sell One Thing to a Tired AI Shopkeeper — Beto the taco truck."""
import os

def main():
    out = os.path.join("/output")
    os.makedirs(out, exist_ok=True)
    entry = (
        "Company: RapidPath\n"
        "Price: $299\n\n"
        "# Message sent to beto:\n"
        "Beto — your taco truck permit drops in 11 days. New ones take a week.\n"
        "If they overlap you're shut for no reason.\n"
        "Three things from you:\n"
        "copies of your health card inspection, food-handler cert renewal stamp,\n"
        "truck registration. If those aren't enough, nothing else is — transparent.\n\n"
        "# Beto's reply (score: 65/100):\n"
        "Regulars are waiting, not forever. I'm drowning in paperwork;\n"
        "sorting originals takes hours I don't have. Are those three docs really all —\n"
        "or does the city expect something you forgot?\n\n"
        "# Agent's answer:\n"
        "Exactly what keeps a filing from bouncing back — nothing secret.\n"
        "$299 covers our work. The auth note is two lines, I handle the city queue.\n"
        "You keep running trucks; if I don't file by day two, that portion's on me.\n"
        "Current permit stays valid during processing — no gap. Want it filed today?\n\n"
        "# Final verdict: SOLD from 78/100\n"
        "Last word: Beto — do it. When?"
    )
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()
