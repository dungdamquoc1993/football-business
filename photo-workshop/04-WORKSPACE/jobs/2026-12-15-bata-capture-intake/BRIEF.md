# Bata self-capture intake — 2026-12-15

Dũng requested intake and format conversion only, with no retouch or generation until further instruction. Retain the 52 full-resolution unretouched JPEGs as canonical source files, per Dũng’s follow-up instruction. Source paths and JPEG hashes are registered in ../../source-index.json; [intake manifest](intake.json) records the JPEGs and original HEIC provenance.

| Visual group | Source filenames | Count |
|---|---|---:|
| Bata studded sole, white/red | IMG_3229–IMG_3240 (IMG_3234 absent) | 11 |
| Bata studded sole, white/turquoise | IMG_3241–IMG_3252 | 12 |
| Bata studded sole, white/silver | IMG_3253–IMG_3263 | 11 |
| Bata flat gum sole, white/blue | IMG_3264–IMG_3272 | 9 |
| Bata flat gum sole, white/red | IMG_3273–IMG_3281 | 9 |

Visual groups are based on the captures, not verified catalog IDs. No images edited, generated, approved, published, or uploaded. Existing Ready releases remain unchanged.

All 52 source copies and JPEGs were verified before cleanup. Downloads removal was initially denied by the environment; Dũng later confirmed moving those files to Trash and explicitly requested removal of the workspace HEIC copies. All 52 workspace HEICs were removed after re-verifying the retained JPEGs.

## Crop and rotation preparation — 2026-12-15

Dũng retained nine captures for each of the five colors (45 in total); the other seven were removed by the user. The source index records actual relocated JPEG paths and removed selections. Prepared 45 square 2048 × 2048 JPEGs in [prepared-jpg](prepared-jpg), numbered consistently by view and linked to their original source IDs in [prepared-v01.json](prepared-v01.json). Each matching view uses a consistent estimated object scale and orientation: side profiles 89% of frame width, full outsole and diagonal pair 94%, top and oblique pair 86%, heels 76%, front 66%; close-ups retain original detail framing. Visual comparison checked the nine aligned view types across all colors. No AI edit or release yet.

## Studio pilot direction — 2026-12-15

Dũng requested taut, perfectly smooth new-shoe presentation as in the earlier successful Bata photos, and the pure white expensive studio look of the latest Tiempo V4 images. Preserve the actual new batch outsole color and construction; the old Bata and Tiempo photos are style references only. Maintain true textile weave, gray toe/heel texture, stitching, graphic layout and sole construction while removing incidental folds, dents and wrinkles. User reported good advertising performance for the old images (not a verified campaign metric). One red studded-sole diagonal pair pilot was generated for review before scaling to the five sets. [Pilot review](review-history/2026-12-15-studio-pilot-v01/). The exact prompt and output hash are in runs.jsonl. No release or approval yet.

## Red studded-sole review set — 2026-12-15

Dũng approved the pilot visual direction and explicitly requested only the white/red studded-sole set before other colors. The [nine-photo review set](review-history/2026-12-15-studio-red-set-v01/) reuses the exact pilot as its hero and adds eight individually edited views. [Review manifest](review-red-set-v01.json) records all nine hashes, original filenames and observed limitations; exact prompts in runs.jsonl. The other four colors remain untouched. The nine-photo set is not released or uploaded pending review.

## Red stripe smoothing V02 — 2026-12-15

Dũng requested a tiny final correction to make the red strips perfectly flat. The screenshot could not be materialized; the side-left V02 test interpreted the request as smoothing red strip ripples while preserving canvas weave, grey suede-like texture, stitching, shape, off-white outsole and white studio framing. Dũng explicitly approved that test direction and asked to apply it to the entire red set. Seven views with visible upper stripes were edited individually; full outsole and rear heel images were carried forward byte-for-byte to avoid unnecessary AI drift. [Nine-image V02 review](review-history/2026-12-15-studio-red-set-v02/) and [review manifest](review-red-set-v02.json). V01 kept separately; other colors untouched, no final approval, release or upload yet.

## Approved product release — 2026-12-15

Dũng approved all nine images in red stripe-smoothing V02 and asked to place them in Ready. The new white-outsole batch is released locally as [white-red-v3](../../../03-READY/By-product/xstars-bata-rap-de/white-red-v3/). [Release record](release-red-v3.json) contains the approved review ID, exact hashes, retained review paths and current Ready paths. Existing white-red-v1 and white-red-v2 remain at their established Ready version locations per Dũng’s color/version layout decision. All completed review revisions were moved into this job history; no Admin upload, advertising or other color changes.

## Remaining four colors — 2026-12-15

Dũng authorized completing all remaining four colorways using the approved red V3 studio style. Generated 36 individually edited frames: nine each for the studded white/turquoise and white/silver samples and the flat gum-sole white/blue and white/red samples. The exact factual photo owns each view and product identity; the corresponding red V3 image guides presentation only. All 36 were verified and visually compared: colored stripes smooth, white studio, correct two sole families and printed-vs-sewn stripe construction. Fine shade, specific lace crossings, stitching, tiny molded tread positions and texture remain AI approximations. [Batch review manifest](review-remaining-four-colors-v01.json) and [all-color preview](review-previews/bata-four-colors-v01.jpg). The previously approved red V3 remains unchanged; four new sets await Dũng’s approval, no Ready or Admin changes.

## Remaining four colors approved release — 2026-12-15

Dũng explicitly approved all 36 images. Released nine images per color into white-turquoise-v3, white-silver-v4, white-blue-stripe-v02 and white-red-stripe-v02 in Ready. All image hashes match reviewed files. Earlier product versions and prior preview bytes are retained, completed reviews moved into job review-history. [Batch release record](release-remaining-four-colors-v01.json) links each set, exact hashes, prior versions and quick preview. Together with the original approved red studded V3, five new-batch colors / 45 images are available locally. No Admin upload or ad changes.

## Cleanup and local directory rename — 2026-12-15

Removed 52 byte-identical generated render duplicates after verifying the retained job records and all 45 approved Ready images. Removed empty Bata review directories; preserved source JPEGs, prepared inputs, review-history, earlier releases and previews. The user renamed the local studded Bata Ready directory from xstars-bata-air-zoom to xstars-bata-rap-de. Live file references were updated only when the new location existed, keeping historical withdrawn references and catalog product identities unchanged. [Cleanup and relocation ledger](cleanup-2026-12-15.json).

## Admin color thumbnail — 2026-12-19

Dũng requested the correct thumbnail for the newly separated white/red stripe,
white-outsole SKU group. The approved V3 hero `01-hero-pair-v03.png`
(`IMG-bata-2026-12-15-rap-de-white-red-diagonal-pair-v02`, SHA-256
`8522df7dae78dd5045104897428d8469a23d42594ca7645eca3110586f400a62`)
was uploaded and linked to the color option `96aead90-c7ca-40ee-a96e-31bede90636a`
via Admin plan `44954d6e-e8b7-44c8-88f6-459e40063857`. The resulting gallery
media ID is `b428414c-9e01-44a2-9b24-bfef7169a29a`. All five SKU stock rows
returned the new image URL, and the served image matched the approved hash.
