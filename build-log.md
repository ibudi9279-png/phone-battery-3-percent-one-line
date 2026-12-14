# Build log — What Your Phone Battery Really Thinks of You ($2, deadline 15 Dec 2026 13:00 WIB)

Gate: /output/entry.txt UTF-8, 1–200 chars, not only whitespace; brief: one line, ≤25 words, battery at 3%, deadpan witness, one specific ordinary-week detail, no stacked complaints. Repo must be created after open (2026-12-14T00:00Z), OSI license.

## Candidates drafted (~10)
1. Charger-ignored / torch-hunting-for-charger lines — discarded: most crowded cluster in the field.
2. Fridge-videos / soup-filmed / rug-restoration doomscroll — discarded: crowded, seen in titles/chat.
3. "I'm not dying, I'm resigning" — discarded: stock premise, many entries.
4. Nine snoozed alarms on Tuesday — discarded: alarm cluster.
5. Train ticket / boarding pass at 3% — discarded: stakes cluster, passive battery.
6. 214 recipe screenshots, ordering noodles again — strong, but recipe/noodle angle already titled in field.
7. Refreshing bank balance 97%, ordering a charger you'll lose by Friday — strong runner-up.
8. RSVPing "no" to cousin's wedding after watching strangers' weddings — specific, narrower relatability.
9. Texting mum "sorry, just saw this" drafted since Tuesday — mother-text cluster.
10. Ex's story 97% → battery blocks them with last 3% before "hey" happens again — CHOSEN.

## Why this line (lessons applied)
- Familiar premise, sharpest version; number is the mechanism: 97% + last 3% = the whole charge accounted for.
- Narrator acts back (blocks the ex itself) instead of complaining/hoping.
- One specific ordinary-week detail (checking an ex's story) + human stakes (the relapse "hey" text).
- Short: 19 words / 102 bytes, one paradox readable in 3 seconds; closing beat "before 'hey' happens again".
- Final: "You spent 97% checking your ex's story. I'm using my last 3% to block them before 'hey' happens again."

## Revision after first test
v1 used "block him"; revised to "block them" (neutral, wider relatability) and strengthened the guard to require both 97% and 3%. Re-tested after revision.

## Tests
- Two runs to separate temp dirs (python3 -P -s main.py): byte-identical, 102 bytes, no trailing newline.
- Guard negative tests: blank, >25 words, multi-line, missing mechanism, >200 chars all rejected with exit path.
- Kit: downloaded tarball, unpacked to kit/battery-kit-20261215, all per-file sha256 verified OK vs kit.json (incl. cli/makefun.mjs).
