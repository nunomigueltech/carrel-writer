---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Collect research with sources

## Goal
Make Carrel a research tool: web pages, quotes, images and PDFs the author gathers are kept together in her world, and each remembers where it came from. Research today ends up in browser tabs and stray documents, and the source is lost by the time she needs it again.

## Scope
**In scope:**

- A Research list in the World, next to the entries, with tags.
- Item kinds:
  - a web page: title, address, date saved, and a readable text copy saved on the device so it survives the page disappearing;
  - a quote: the text plus its source (address, book and page, or the PDF and page it came from);
  - an image, with its source address when it has one;
  - a PDF, viewed in the app, where selecting text makes a quote that remembers the page.
- Adding research from the share extension (intent 036 gains a "Research" destination), by drag and drop on Mac, and by pasting an address.
- A private note on any research item, in the notes-mode editor.
- Linking a research item to entries, and seeing its links on the entry page.
- Text copied from a research item into a chapter carries the `pasted.external` origin (intent 008).
- Research files sync as content-addressed files (intent 016) and are included in the archive (intent 012).

**Out of scope:**

Searching inside research (intent 079); keeping research open beside the chapter (intent 078); bibliographies or citation styles; AI summaries of research; saving full web pages with their layout.

## Acceptance criteria
- [ ] Sharing a web page from Safari on iPhone saves it to Research with its title, address and a readable text copy.
- [ ] Selecting a sentence in a saved PDF and choosing "Save as quote" makes a quote item showing the PDF's name and page, and opening it jumps to that page.
- [ ] A saved web page still shows its text when the device is offline.
- [ ] Every research item shows its source in one line, and the address opens in the browser.
- [ ] Research added on the Mac appears on the iPhone after sync, including PDFs.

## Notes
- Research lives in the World, not the work. Reason: a series sharing a World (intent 055) shares its research too.
- The readable text copy is made on the device. Reason: the server never fetches or reads the author's material.
- Only the readable text is kept, not scripts, styles or adverts. Reason: small, safe and readable offline.
- Tier: core.
- Depends on: intent 021, intent 016, intent 036.
