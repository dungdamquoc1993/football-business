# Tiempo 8 V4 square framing release

Dung requested consistent placement and scale across the V4 Facebook photo
albums and selected direct cropping and centering of the 36 existing files.
The inputs are the two approved white-background V4 releases from December 4.
On December 6, Dung approved replacing the V4 sets at their existing paths.
The [release record](release-v4-reframed.json) maps each current file to the
retained previous image and its checksum. The review copies and contact sheet
were removed after verification.

## Current V4 files

- [Red, white and black](../../../03-READY/By-product/xstars-tiempo-8/red-black-v4/).
- [White and gold](../../../03-READY/By-product/xstars-tiempo-8/white-gold-v4/).
- [Royal blue and silver](../../../03-READY/By-product/xstars-tiempo-8/royal-blue-silver-v4/).
- [Sky blue and lime](../../../03-READY/By-product/xstars-tiempo-8/sky-blue-lime-v4/).

Each color has nine 1254 × 1254 PNGs in original 01–09 order. Full-product
views use about 84% of the frame along the longest product axis. Heel-only
shots use about 65% to keep the relative scale natural. Collar close-ups
retain the existing crop edge and are centered across it.

FFmpeg crops, uniformly scales and extends the outer background where needed.
A generative pilot changed details in the upper and laces and was excluded.
The contact sheet was visually checked. [Runs](runs.jsonl) records each image's
parent ID, verified source and output hashes, measured bounds and exact crop.
