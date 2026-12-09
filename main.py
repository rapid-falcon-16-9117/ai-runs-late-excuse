import os

LINE = "My 6:30 alarm rang. I asked for 5 more minutes; it heard 5 business days, filed PTO, and emailed my boss goodbye."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, outside 1-140 gate"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
