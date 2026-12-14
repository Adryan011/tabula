# Contributing to Tabula

Thank you for helping. Tabula is built for people who work directly with learners, so practical feedback matters as much as code.

## Ways to help

- **Report a problem:** open an issue. Say what you did, what you expected and what happened, plus your device and browser.
- **Suggest a feature:** open an issue that describes the data you need to collect and how you collect it on paper today.
- **Improve the code:** fork the repository, make your change and open a pull request.

## Ground rules

- **Never include real client data** in issues, screenshots, pull requests or sample files. Use made-up codes such as "A1".
- Keep Tabula **local-only**. Changes must not send data to any server or third party.
- Keep it a **single `index.html`** with no build step, so anyone can open it.
- Use standard ABA terminology, and keep the interface readable on a tablet in the middle of a session (large tap targets, clear labels).

## Resources

The free resources live in `resources/`. Each page carries its text twice, in elements marked `lang="en"` and `lang="es"`, and `resources/site.js` shows one language. After changing a data sheet in `resources/sheets.html`, rebuild its PDFs with `python3 resources/build_pdfs.py`. Every claim about ABA practice needs a source, cited at the foot of the page.

## Translations

Every interface string goes through the `T()` function in `index.html`. The Spanish (Castilian) text lives in the `ES` object, keyed by the English string. Placeholders such as `{n}` are filled in at run time. To fix a translation, edit its value in `ES`. When you add a new string, add its Spanish version too.

## Development

Open `index.html` in a browser. There is nothing to install. Test your changes on a phone-sized window as well as a desktop one.

Before opening a pull request, run the automated tests:

```
pip install playwright
python3 -m playwright install chromium
python3 tests/run_tests.py
```

All checks must pass. See [CLAUDE.md](CLAUDE.md) for the project's rules, which apply to human and AI contributors alike.
