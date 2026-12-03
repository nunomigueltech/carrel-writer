---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Add images and maps to the world

## Goal
Let the author keep pictures and maps with her world: several images on an entry, and maps of her places with pins that open the place entries. Many writers think visually, and today intent 021 allows only one image per entry. No AI is involved; every image is one she adds herself.

## Scope
**In scope:**

- Several images per entry, shown as a small strip on the entry page. The first one is the cover, which the peek (intent 023) shows.
- Images in any note, using the `image` node the schema already has (intent 003).
- Adding images by drag and drop, paste, Photos, Files and the share sheet.
- Maps: any entry with the kind tag `map` shows its first image as a zoomable map.
- Pins on a map: the author drops a pin and links it to an entry. Tapping a pin opens the entry, and the entry shows "On map: <map name>".
- Images are stored and synced as content-addressed files (intent 016).
- Large images are downscaled on the device to a set maximum edge before storing, keeping the original only if the author asks.

**Out of scope:**

AI-generated images (the held AI reference images proposal); drawing or editing maps inside Carrel; importing pins from other mapping tools; images in chapter prose for export beyond what intent 011 already supports.

## Acceptance criteria
- [ ] An entry with five images shows them in order, and reordering them changes the cover shown in the peek.
- [ ] A map entry with ten pins opens at full size, zooms smoothly on iPhone, and each pin opens its linked entry.
- [ ] Deleting a pinned entry removes its pin after confirmation, and undo brings both back.
- [ ] Images and pins added on the Mac appear on the iPhone after sync.
- [ ] Maps and images are included in the archive (intent 012) and restored from it.

## Notes
- A map is an entry with an image, not a new object type. Reason: no new concepts for the author, and maps get links, tags and search for free.
- Pins are stored in the World document as positions relative to the image (0–1), so they survive downscaling.
- Default maximum edge: 4,096 pixels. Reason: a sharp map on a large display without filling storage.
- The architecture's "map import with pins" item belongs to the held AI reference images question; this intent is the non-AI part only.
- Tier: later.
- Depends on: intent 021, intent 016, intent 023.
