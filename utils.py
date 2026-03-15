import re
import easyocr

reader = easyocr.Reader(["en"], gpu=False)

PHONE_RE = re.compile(r'(\+?\d[\d\s\-()]{8,}\d)')
EMAIL_RE = re.compile(r'[\w\.-]+@[\w\.-]+\.\w+')
WEB_RE = re.compile(r'(https?://\S+|www\.\S+|\b[a-zA-Z0-9\-]+\.(com|in|org|net|io|co)\b)')

DESIGNATION_WORDS = [
    "manager", "engineer", "developer", "director", "ceo", "cto", "founder",
    "chairman", "president", "analyst", "consultant", "specialist"
]

def ocr_image(image_path: str) -> str:
    lines = reader.readtext(image_path, detail=0)
    return "\n".join(lines)

def clean_phone(p: str) -> str:
    return re.sub(r"[^\d+]", "", p)

def guess_name(lines):
    for line in lines:
        l = line.strip()
        if not l:
            continue
        if EMAIL_RE.search(l) or WEB_RE.search(l):
            continue
        if any(ch.isalpha() for ch in l) and len(l.split()) <= 4:
            return l
    return ""

def guess_designation(lines):
    for line in lines:
        low = line.strip().lower()
        if any(word in low for word in DESIGNATION_WORDS):
            return line.strip()
    return ""

def guess_address(lines):
    addr = []
    for line in lines:
        l = line.strip()
        if not l:
            continue
        if EMAIL_RE.search(l) or WEB_RE.search(l) or PHONE_RE.search(l):
            continue
        if any(ch.isdigit() for ch in l) or "," in l:
            addr.append(l)

    if not addr:
        return ""
    addr.sort(key=len, reverse=True)
    return "\n".join(addr[:2])

def extract_fields(text: str) -> dict:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]

    phones = [clean_phone(m.group()) for m in PHONE_RE.finditer(text)]
    phones = list(dict.fromkeys([p for p in phones if len(re.sub(r"\D", "", p)) >= 10]))

    emails = list(dict.fromkeys(EMAIL_RE.findall(text)))

    websites = []
    for m in WEB_RE.finditer(text):
        websites.append(m.group().strip().strip(","))
    websites = list(dict.fromkeys(websites))
    website = websites[0] if websites else ""

    name = guess_name(lines)
    designation = guess_designation(lines)
    address = guess_address(lines)

    parts = []
    if name:
        parts.append(f"This card belongs to {name}.")
    if designation:
        parts.append(f"They are {designation}.")
    if address:
        parts.append(f"Address: {address.replace(chr(10), ', ')}")
    summary = " ".join(parts).strip()

    return {
        "raw_text": text,
        "name": name,
        "designation": designation,
        "phone_numbers": ", ".join(phones),
        "emails": ", ".join(emails),
        "website": website,
        "address": address,
        "summary": summary,
    }
    