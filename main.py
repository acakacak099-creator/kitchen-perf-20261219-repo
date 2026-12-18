import os

ENTRY = """Black Opium-inspired kitchen perfume, 30 g batch (~15% scent)
Weigh on a 0.1 g scale into a clean glass bottle:
- vanillin crystals 1.2 g (vanilla)
- coffee absolute 0.5 g (black coffee)
- jasmine absolute 0.4 g
- orange blossom absolute 0.4 g
- pear accord oil 0.3 g
- pink pepper oil 0.2 g
- patchouli oil 0.6 g
- cedarwood oil 0.8 g
- perfumer's alcohol (96% ethanol) 25.6 g
Total 30.0 g.
Steps: 1) Add alcohol to vanillin; cap and swirl in warm (not hot) water till dissolved. 2) Add coffee, patchouli, cedar; swirl. 3) Add jasmine, orange blossom, pear, pink pepper; cap and shake 1 minute. 4) Label with date; macerate 2 weeks in a cool dark cupboard, shaking daily the first week, then cure 1 more week. If cloudy, chill overnight and decant off sediment.
Safety: flammable; keep from flames and eyes; never apply undiluted oils. Patch-test one spray inside the elbow, wait 24-48 hours, stop if red or itchy; check suppliers' skin-use limits. Personal use; inspired-by, not the original."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
