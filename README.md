# TMPDI achievement journal

A standalone, responsive checklist for all 217 supplied DayZ achievements in twelve categories. “Admin photos” lists “All FOG Admins” first, followed by the other photos alphabetically. “FOG Teddybears” contains 33 illustrated entries. “Eat it all” contains five subcategories. “Hunter” tracks kills of 20 animal types, and “Unfriendly” tracks kills of five friendly animal types. Uses the supplied artwork, plain HTML/CSS/JavaScript, and browser `localStorage`. There are no runtime dependencies, external requests, accounts, or build steps.

## Run

Open `index.html` in a browser. Keep it alongside `styles.css`, `achievements.js`, `app.js`, the banner/background PNGs, and the `icons/` directory.

For a consistent storage address, serve the directory with any static web server, for example:

```sh
python3 -m http.server 8000
```

Then visit `http://localhost:8000`. You can also upload the same files to any static web host. The icon sheet is the original artwork reference; individual category images are used in the interface.

## FOG teddybear icons

The category icon, `icons/fog-teddybears.png`, uses the same weathered, hand-painted survival-game style as the existing category artwork: muted colors, distressed fabric, a charcoal background, and an aged ivory frame. It was generated with the built-in image generation tool using the existing category icons and FOG bear crops as references. The full prompt and reference list are saved in `tools/prompts/fog-teddybears.txt`.

The 33 icons in `icons/fog-teddybears/` are direct 240 × 240 pixel crops of the enlarged product previews in `fog_teddybears/`. Colors and patterns are descriptive labels for identification, rather than official item names. The entries are alphabetized and use permanent IDs `ach-158` through `ach-190`.

`icons/fog-teddybears/sources.json` maps each permanent ID to its original screenshot and records the crop rectangle. To regenerate the icons, run `python3 tools/crop_fog_teddybears.py` with Pillow installed. This is an optional asset maintenance tool; the website itself needs only the cropped icons, not Python, Pillow, or the original screenshots.

## Using the journal

- Select a category and check off completed achievements.
- Search matches names, categories, and food subcategories across the entire journal. Press `/` to focus search.
- Filter by all, remaining, or completed achievements.
- Export a JSON backup to keep a copy or move progress between browsers/devices. Import validates the file and asks before replacing progress.
- Reset asks for confirmation. Escape cancels dialogs.

Progress is personal to the browser profile and address (origin). It does not sync with the server or an account. Private browsing, clearing site data, changing the address/port, or moving a directly opened file can lose access to saved progress. Browser handling of `localStorage` for `file://` pages varies; use a static server for predictable persistence. Export regular backups. When storage is blocked or full, the checklist works in memory and displays a warning to export before closing. Unreadable existing data is left untouched until an explicit import or reset.

## Editing achievements

Checklist additions preserve existing progress: all existing achievement IDs, the version 2 storage key, and the backup format remain the same. Newly added entries start unchecked. Imports of existing version 2 backups restore their checked IDs and leave new entries unchecked. The Hunter/Unfriendly update adds IDs `ach-191` through `ach-217`, including a separate Stryder entry in both admin categories.

Update `achievements.js`. Every achievement has an explicit, permanent ID separate from its display name:

```js
{id: 'ach-001', name: 'Albright'}
```

Correct spelling or rename an achievement by editing only `name`. Reordering items or moving an item to another category/subcategory also preserves progress because its ID stays the same. Never change an existing ID or reuse a deleted item's ID for something else. Give new achievements new, unique IDs; the next available ID is noted at the top of `achievements.js`. Counts are calculated from the data.

Completed IDs for items absent from the current checklist are preserved in saves and backups, but do not count toward current totals. If the same ID is added back later, its checked state returns. A single absent item no longer invalidates the entire save.

`localStorage` key: `tmpd.achievements.v2`. Saved data and backup JSON share the format:

```json
{
  "app": "tmpd-achievements",
  "version": 2,
  "updatedAt": "2026-11-23T12:00:00.000Z",
  "completed": ["ach-001"]
}
```

The original transition to version 2 started a fresh journal for the server wipe. Subsequent checklist updates reuse that same version 2 storage and preserve progress. Version 1 browser saves are not loaded, and version 1 backups cannot be imported; no migration is provided. JSON remains the backup format; permanent IDs make renaming safe.

Multiple tabs on the same origin update each other when storage changes. If two tabs change progress simultaneously, the last save wins.

## Generated category artwork

`icons/hunter.png` and `icons/unfriendly.png` were made with the built-in image generation tool, using the existing category icons as style references. They match the weathered painted textures, earthy colors, charcoal background, and aged ivory border. The full generation prompts are saved in `tools/prompts/hunter.txt` and `tools/prompts/unfriendly.txt`.
