# Adaptive Golf Eyewear — Four Questions on Every Hole

**Won Shik Paik · Independent Researcher, New Zealand · Design paper v1.0 · 27 December 2026**

[Zenodo v1.0 · DOI 10.5281/zenodo.25679192](https://doi.org/10.5281/zenodo.25679192) · [All versions](https://doi.org/10.5281/zenodo.25679191)

[Read the illustrated 21-page paper](Adaptive_Golf_Eyewear_v1.0.pdf)

How far is left? How far did the ball travel? Where did it fly? Where should I look?
This design connects those four questions through a single shot record.
The golfer can keep the predicted search area for later review, confirm the resting ball
and get a fresh distance to the target from that location.

## What is demonstrated

The Python example implements the horizontal geometry on pages 5 and 15 with synthetic data.
It preserves the prediction and withholds the total and next distance until confirmation.
The pin is fixed at (320, 0) m and the start is (0, 0) m. The example adds a circular
search area centred at (178, 20) m with a 5 m radius and a walker at (148, 20) m.
These illustrative inputs give 25 m to the edge. The radius has no statistical calibration.

| Quantity | Example |
| --- | ---: |
| Estimated carry supplied as input | 168 m |
| Confirmed ball coordinates | (180, 20) m |
| Straight-line horizontal shot distance | 181.1 m |
| Remaining distance computed from the new location | 141.4 m |
| Voice prompt value rounded to the nearest 5 m | 140 m |

The lateral miss matters. Subtracting 181.1 m from 320 m gives 138.9 m.
The example calculates the remaining distance directly from the confirmed coordinates.

## Run locally

Use Python 3.10 or later in the extracted folder. The example and tests use only the standard library.
Tested with Python 3.12.16. On Windows, substitute py for python if needed.

```sh
python shot_demo.py
python -m unittest -v
```

Compare the printed data with [example.json](example.json). The six test cases are in
[test_shot.py](test_shot.py), with a recorded run in [tests.log](tests.log).

## Rebuild the PDF

In a Python virtual environment, run the following commands from this folder.

```sh
python -m pip install -r requirements.txt
python generate_pdf.py
```

The generator writes to build/ and leaves the published PDF intact. The bundled DejaVu
fonts are covered by [their own licence](fonts/LICENSE.txt). PDF metadata can change the
file hash. In the release check, a fresh build reproduced the released PDF byte for byte.

## Scope and verification

This is a technical disclosure and a small geometry example. Live sensing, flight tracking,
AR replay, voice output, club advice and physical eyewear remain proposed features.
No hardware accuracy, field performance or patent priority has been established.
The PDF discusses related work, optional modules and validation plans.

For this repository or the original extracted archive, run `python verify.py` to check the files listed in
SHA256SUMS. The manifest excludes itself and generated build files. Git settings that
change line endings can change checksums.

## Reading guide

- Pages 1–4 cover the abstract, design question and comparisons with published work.
- Pages 5–14 describe the shot record, recovery, optical choices and optional coaching.
- Pages 15–16 report software results, limitations and the proposed field protocol.
- Page 17 sets out future directions from v1.1 to v3.0. These are proposals.
- Pages 18–21 contain 31 annotated sources. Click any entry to open it.
  The generator reads [references.json](references.json), with each entry ordered as
  title, annotation and URL. Source types include two journal studies, seven patent
  publications, product descriptions and institutional guidance.

## Licensing

- Paper (PDF) — [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
- Original Python source code — Copyright © 2026 Won Shik Paik. All rights reserved.
- DejaVu fonts — see [fonts/LICENSE.txt](fonts/LICENSE.txt).

## Citation

**Suggested citation** — Paik, Won Shik (27 December 2026).
*Adaptive Golf Eyewear: Four Questions on Every Hole*. Engineering design paper, version 1.0. Zenodo. https://doi.org/10.5281/zenodo.25679192

See [release history](CHANGELOG.md) for the versioning policy.
