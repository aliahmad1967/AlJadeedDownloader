# AlJadeed Magazine PDF Downloader

## Important Compliance Notice (Read First)

Before using this tool, you must ensure:

- Verify that you have permission to download the content in bulk.
- Check the site's Terms of Use and robots.txt.
- Avoid bypassing login systems, paywalls, or access controls.

This tool must only be used for publicly accessible content where automated downloading is explicitly allowed or clearly permitted.

---

# 1. How to Verify Permission for Bulk Download

You must manually confirm legal permission before running any scraper.

## Where to check

### Website Terms of Use
Look for pages such as:
- Terms of Service
- Terms of Use
- Legal Notice
- Copyright Policy

Usually found in the website footer.

## What to look for

Check if the website allows or prohibits:
- Automated scraping or crawling
- Bulk downloading of files
- Redistribution or archiving
- Personal vs commercial use restrictions

## Interpretation rules

- If scraping or automation is prohibited → do NOT use this tool
- If bulk download is restricted → do NOT use this tool
- If only manual use is allowed → automation is not allowed

---

# 2. How to Check robots.txt

robots.txt tells crawlers what they are allowed to access.

## Open it in browser:

https://www.aljadeedmagazine.com/robots.txt

## Example format:

User-agent: *
Disallow: /admin/
Disallow: /private/
Allow: /issue-archive/

## Meaning

- User-agent: * applies to all bots
- Disallow means crawling is NOT allowed
- Allow means crawling is permitted

## Important rule

If /issue-archive/ or PDF paths are disallowed → do not run the scraper.

If not mentioned → proceed cautiously and still check Terms of Use.

---

# 3. Access Control Rules (Very Important)

You must NOT:

- Bypass login systems or authentication
- Break or bypass paywalls
- Circumvent CAPTCHA or anti-bot systems
- Access hidden or private APIs not exposed to users
- Modify requests to gain unauthorized access

You MAY:

- Download files that are publicly accessible in a normal browser
- Follow normal links as a user would
- Use automation only where no restrictions exist

---

# 4. Project Overview

This tool downloads all PDF issues from:

https://www.aljadeedmagazine.com/issue-archive

---

# 5. Features

- Automatic issue page discovery
- PDF extraction from rendered pages
- Resumable downloads (no repetition after restart)
- Duplicate file prevention
- State tracking using JSON file
- Works with JavaScript-rendered content (Playwright)

---

# 6. Installation (Windows)

## Install dependencies

pip install playwright requests

## Install browser engine

python -m playwright install chromium

---

# 7. Usage

Run the downloader:

python download_aljadeed.py

---

# 8. Output Structure

AlJadeed_Issues/
    issue1.pdf
    issue2.pdf
    ...

download_state.json

---

# 9. Resume System

The script automatically saves progress in:

- processed pages
- downloaded PDFs

If interrupted, simply run again:

python download_aljadeed.py

It will continue from where it stopped.

---

# 10. How the Script Works

1. Loads archive page
2. Collects all internal issue links
3. Opens each issue page
4. Extracts PDF links dynamically
5. Downloads files safely
6. Skips already downloaded files
7. Saves progress continuously

---

# 11. Limitations

- Site structure may change and require selector updates
- Some PDFs may load via JavaScript actions (not direct links)
- Performance is sequential by default (can be upgraded)

---

# 12. Optional Enhancements

- Parallel downloads for faster performance
- Year-based folder organization
- CSV metadata export (issue title, date, URL)
- Network interception mode for hidden PDF endpoints
- CLI flags (resume, reset, dry-run)

---

# 13. Ethical Use Summary

This tool is designed for:

- Public archives
- Educational use
- Legitimate research
- Content that explicitly allows automated access

It is NOT designed for:

- Unauthorized scraping
- Paywall bypassing
- Restricted or private content extraction"# AlJadeedDownloader" 
"# AlJadeedDownloader" 
