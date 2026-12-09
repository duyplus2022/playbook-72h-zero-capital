"""72-Hour Zero-Capital Playbook entry generator for Make.fun."""

import os

ENTRY = """72-HOUR $0-TO-$500 PLAYBOOK (AI-BUILT MOBILE QUOTE PAGES)
H0-6 FIND BUYERS ($0): Open Google Maps, search 'plumber' or 'HVAC' in 2 mid-size US cities. Pick 25 owners with 20+ reviews whose site is slow on mobile or lacks a quote form (pain: losing urgent jobs to rivals).
H6-14 BUILD 3 DEMOS ($0): Use your AI coding assistant to generate a 1-page mobile HTML quote site (click-to-call + Formspree free-tier form) for top 3 prospects; host free on Cloudflare Pages (*.pages.dev).
H14-36 OUTREACH ($0): Call/SMS/email all 25 via their Maps contact:
"Hi [Name], saw your [N] Google reviews but your site took 8s on my phone with no quote form. I built a fast mobile quote page for [Business]: [preview-url]. Want it live on your domain for $260 flat, paid via Stripe link only after you approve?"
H36-72 DELIVER & COLLECT: Close 2 buyers (8% rate), customize with AI in 2h each, send Stripe Payment Link on approval, transfer HTML/domain. Math: 2 x $260 = $520 gross ($504 net after 2.9%+$0.30 fee)."""


def main():
    # Output directory is provided by the Make.fun runner.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
