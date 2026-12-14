"""Rebuild the printable PDFs in resources/pdf/ from resources/sheets.html.

Run after changing a data sheet:
    python3 resources/build_pdfs.py
Needs Playwright with Chromium (see CONTRIBUTING.md).
"""
import pathlib, re
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
PAGE = 'file://' + str(HERE / 'sheets.html')
IDS = re.findall(r"\{id:'([a-z]+)'", (HERE / 'sheets.html').read_text(encoding='utf-8'))

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for lang in ['en', 'es']:
        out = HERE / 'pdf' / lang
        out.mkdir(parents=True, exist_ok=True)
        page = browser.new_page()
        page.goto(PAGE)
        page.evaluate('l => localStorage.setItem("tabula.lang", l)', lang)
        for sid in IDS:
            page.goto(PAGE + '#' + sid)
            page.evaluate('l => window.tabulaSetLang(l)', lang)
            page.wait_for_timeout(400)
            page.emulate_media(media='print')
            page.pdf(path=str(out / f'{sid}.pdf'), format='Letter', print_background=True,
                     margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
            print('wrote', out / f'{sid}.pdf')
        page.close()
    browser.close()
