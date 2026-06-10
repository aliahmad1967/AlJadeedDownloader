import os, re, json, time
import requests
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.aljadeedmagazine.com"
ARCHIVE_URL = f"{BASE_URL}/issue-archive"
BASE_DIR = "AlJadeed_Issues"
STATE_FILE = "download_state.json"

os.makedirs(BASE_DIR, exist_ok=True)

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return {
            "downloaded_pdfs": data.get("downloaded_pdfs", []),
            "visited_issues": data.get("visited_issues", data.get("processed_pages", [])),
        }
    return {"downloaded_pdfs": [], "visited_issues": []}

def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

def safe_name(name):
    name = unquote(name)
    name = re.sub(r'[<>:"/\\|?*]', "_", name)
    return name.strip().strip("._")

def normalize_name(name):
    return re.sub(r'[^a-zA-Z0-9]', "", name).lower()

existing_files = {}
for fname in os.listdir(BASE_DIR):
    if fname.lower().endswith(".pdf"):
        key = normalize_name(fname)
        existing_files[key] = fname

def already_downloaded(pdf_url, state):
    pdf_norm = pdf_url.split("?")[0].rstrip("/")
    if pdf_norm in state["downloaded_pdfs"]:
        return True
    raw_name = safe_name(pdf_norm.split("/")[-1])
    key = normalize_name(raw_name)
    if key in existing_files:
        state["downloaded_pdfs"].append(pdf_norm)
        save_state(state)
        return True
    return False

def download_pdf(pdf_url, state, retries=3):
    pdf_norm = pdf_url.split("?")[0].rstrip("/")
    if already_downloaded(pdf_url, state):
        return

    raw_name = safe_name(pdf_norm.split("/")[-1])
    if not raw_name.endswith(".pdf"):
        raw_name += ".pdf"
    path = os.path.join(BASE_DIR, raw_name)

    counter = 1
    while os.path.exists(path):
        name, ext = os.path.splitext(raw_name)
        path = os.path.join(BASE_DIR, f"{name}_{counter}{ext}")
        counter += 1

    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(pdf_url, timeout=120, stream=True)
            if resp.status_code == 200:
                with open(path, "wb") as f:
                    for chunk in resp.iter_content(chunk_size=65536):
                        if chunk:
                            f.write(chunk)
                state["downloaded_pdfs"].append(pdf_norm)
                save_state(state)
                print(f"  Saved: {os.path.basename(path)}")
                return
            else:
                print(f"  HTTP {resp.status_code}: {pdf_url}")
        except requests.RequestException as e:
            print(f"  Attempt {attempt}/{retries} failed: {e}")
            if attempt < retries:
                time.sleep(3)
    print(f"  Failed after {retries} attempts: {pdf_url}")

state = load_state()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.set_default_timeout(30000)

    total_issues = 0
    archive_page_num = 0

    while True:
        url = f"{ARCHIVE_URL}?field_issue_date_value[min]=&field_issue_date_value[max]=&page={archive_page_num}"
        print(f"\n=== Archive page {archive_page_num} ===")
        page.goto(url, wait_until="domcontentloaded")
        page.wait_for_timeout(3000)

        links = page.locator("div.views-field-field-issue-cover-image a").evaluate_all(
            "els => els.map(e => e.href)"
        )

        issue_urls = sorted(set(
            l for l in links
            if l and l.startswith(BASE_URL) and "#" not in l
            and "%D8%A7%D9%84%D8%B9%D8%AF%D8%AF" in l
        ))

        if not issue_urls:
            print("No more issues found, stopping.")
            break

        print(f"Found {len(issue_urls)} issue(s)")
        total_issues += len(issue_urls)

        for issue_url in issue_urls:
            slug = issue_url.rstrip("/").split("/")[-1]

            if issue_url in state["visited_issues"]:
                print(f"  Already visited: {unquote(slug)}")
                continue

            print(f"  Opening: {unquote(slug)}")
            try:
                page.goto(issue_url, wait_until="domcontentloaded")
                page.wait_for_timeout(3000)
            except Exception as e:
                print(f"  Error loading page: {e}")
                continue

            pdf_links = page.locator("div.views-field-field-pdf a")
            count = pdf_links.count()
            if count > 0:
                pdf_href = pdf_links.first.get_attribute("href")
                if pdf_href:
                    if not pdf_href.startswith("http"):
                        pdf_href = BASE_URL + pdf_href
                    download_pdf(pdf_href, state)
            else:
                print("  No PDF link found on this page")

            state["visited_issues"].append(issue_url)
            save_state(state)

        archive_page_num += 1

    browser.close()

print(f"\nDONE — processed {total_issues} issues across {archive_page_num} archive page(s)")
