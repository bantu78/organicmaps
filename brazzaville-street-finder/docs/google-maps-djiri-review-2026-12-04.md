# Google Maps Djiri review — 2026-12-04

## Final outcome — research phase closed with explicit limitations

**The Djiri research phase is closed for this iteration, but the Google Maps visual audit is inconclusive.** The live browser run completed 56 steps over 444 seconds. Google Maps tiles repeatedly rendered black, so no road label was visually confirmed from zoom-16 map viewports. Do not describe this as a complete visual coverage of Djiri. No new identity was added and no existing candidate was promoted.

The run did retrieve one additional external map lead, **Rue Ekomissa Patrick**, reported by Yandex Maps at approximately -4.1690, 15.3001 in Commune de Djiri. This is a single-source lead, not a confirmed street identity. It should be added to the candidate queue only after checking the exact Yandex feature and independent corroboration.

Two existing registry candidates now have stronger documentary address anchors:
- **Rue Enième / Rue Enième Djiri**: ARMP directory address “07, Rue Enième Djiri” (and another listing at 07 Rue Enième Djiri). This confirms an address string associated with Djiri, not full road geometry. Existing registry entries ST-BZV-0054 (“Rue Enième Djiri”) and ST-BZV-0605 (“Rue Enième”) may be duplicate/variant identities and must be reconciled, not counted twice.
- **Rue Ossobé / Rue Ossobe Massengo**: the ARMP directory lists “40 Rue Ossobe Massengo Djiri”; an official Journal officiel extract separately gives “55, rue Ossobé, Soprogi, Massengo, Djiri”. These are strong address anchors for Rue Ossobé in Djiri/Massengo. Existing ST-BZV-0082 (“Rue Ossobe Massengo”) and ST-BZV-0570 (“Rue Ossobe”) may be variants/aliases or distinct road objects; do not merge without map geometry.

A third lead, Rue Djoué, remains unresolved: the 2014 Gazette extract address code 5-BZV points to Ouenzé, conflicting with any attribution to Djiri.

## Raw browser observations

The Google Maps browser pass reported the following strings around several map centers:

| Raw label | Initial treatment | Reason |
|---|---|---|
| Rue Djoue | Review existing Rue Djoué candidate; do not create duplicate | Existing ST-BZV-0579 is already a candidate from business-directory addresses in Moungali. A 2014 Gazette extract reports “165BIS, RUE DJOUE” with arrondissement code 5-BZV (Ouenzé), which conflicts with the browser's Djiri attribution. Exact object and spelling/locality need map-level verification. |
| Rue Lénine | Existing identity only; no new row | ST-BZV-0002 already exists. Independent published material identifies Rue Lénine in Moungali and/or Ouenzé; this pass does not establish a Djiri segment. |
| Street Royaume | Hold as unverified label | English-style generic label; no independent corroboration located in this pass. Could be a user-entered POI/road label. |
| Street cocktail 242 | Exclude from street registry pending contrary evidence | Likely business/POI wording; no independent road evidence. |
| 242 Tacos Street | Exclude from street registry pending contrary evidence | Likely business/POI wording; no independent road evidence. |
| Fashion street | Exclude from street registry pending contrary evidence | Generic English-style label; likely informal/POI wording; no independent road evidence. |
| STREET FOOD / BONELESS AFR street food | Excluded | Explicitly identified by the browser pass as businesses/POIs, not roads. |

## Independent-source checks

- A published Gazette scan contains the address “165BIS, RUE DJOUE” with code “5-BZV”; the code is consistent with arrondissement 5 (Ouenzé), not arrondissement 9 (Djiri). This is an address anchor, not proof of the complete street geometry. Source: https://lasemaineafricaine.info/wp-content/uploads/2024/03/3383.pdf#page=18
- A published history of Brazzaville's streets describes Rue Lénine among streets of Moungali and Ouenzé. Source: https://www.cesbc.org/publications/banzouzi_jp/histoire_des_rues_de_brazzaville.htm
- ADIAC reporting identifies Rue Lénine in the fourth arrondissement, Moungali, in the context of a cleanup route from Avenue Marien-Ngouabi via Avenue des Trois Martyrs. Source: https://www.adiac-congo.com/node/165172
- The ARMP directory contains current address anchors for “Rue Enième Djiri” and “Rue Ossobe Massengo Djiri”; these are useful future Djiri leads, but each needs separate road-object and map verification. Source: https://armp.cg/services-companies.php?lang=fr

## Quality and coverage limitations

1. This browser pass was not a systematic arrondissement grid: no complete viewport grid, tile coordinates, or saved screenshots were captured.
2. The browser agent's broad conclusion that Djiri has only a handful of named roads is not accepted. Sparse rendered labels are not evidence that the road network is sparse or unnamed.
3. A map center coordinate is not sufficient to assign an entire named road to an arrondissement; the visible label and road geometry must be tied to the administrative boundary.
4. Do not infer that “Rue Djoue” is the same identity as “Rue Djoué” without checking the actual road object. Do not merge the Gazette address and Google label solely on name similarity.
5. The statement that Djiri is a “small arrondissement/suburb” is rejected; Djiri is arrondissement 9 of Brazzaville and its size/coverage should be assessed from authoritative boundary data, not guessed.

## Next verification

- Re-run Djiri as a controlled 3x3 or larger viewport grid, with fixed zoom 15–17 and recorded viewport centers/screenshots.
- Prioritize current address leads “Rue Enième Djiri” and “Rue Ossobe Massengo Djiri” from ARMP, then confirm the road labels/geometry and administrative boundary.
- Resolve Rue Djoué's locality attribution using its full road trace and the relevant arrondissement boundary.
- Keep all raw browser strings in a review queue until a second independent source family confirms the street identity.

## Registry impact

- Street identities added: **0**
- Existing identities promoted: **0**
- Existing Rue Djoué and Rue Lénine records retained unchanged.
