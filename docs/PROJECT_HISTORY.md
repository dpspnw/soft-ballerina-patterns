# Project history and discussion record

This is a **structured record of the conversation**, preserving its substantive requests, decisions, formulas and caveats. It is not a verbatim transcript.

## Goal and research

1. Initial request: find Python libraries for shoe patterns. The user had been exploring printable shoe patterns, Open Footwear, PyValentina, and a 150 mm ballerina prototype.
2. User clarified desired modes: **A** generate 2D patterns from foot measurements and **C** select a shoe style (ballerina, moccasin, loafer) and generate printable patterns. Mode B (3D last flattening) was not the primary goal.
3. Research identified footwear-focused projects `dnewcome/3dp-shoes`, `koustubh-dwivedy/shoeforge`, `tobiasfs/openshoedesigner`; also `jzabihi1980/PyValentina`, `maria-korosteleva/GarmentCode`, `JoshDBrooks/patternmaking`, `Piotyrius/zmanculatori`, `peterzask/freecad-shoe-last-wb`, and non-Python `FashionFreedom/Seamly2D`.
4. Conclusion: no verified mature, ready-to-install Python package was found that both takes measurements and outputs multiple style-specific, ready-to-cut patterns. General-purpose pattern engines require shoe drafting rules.

## Construction decisions (chronological)

5. Asked how to calculate a ballerina flat from measurements. Identified length, ball width, ball girth, instep girth, heel width, heel-to-ball length, toe height and heel girth as useful measurements. Foot measurements alone cannot reconstruct a unique three-dimensional shoe upper.
6. User chose **B: soft ballerina/slipper**, not conventional lasted footwear. Upper is sewn directly to a flexible sole, with no rigid shoe last.
7. Proposed a **one-piece upper** wrapping toe, sides and heel, closed by a rear heel seam. A separate sole is attached along the lower edge.
8. User requested an **Excel workbook** with only measurement inputs and formulas, plus Python to generate sole cutting pattern, one-piece upper, heel seam markings, alignment notches and 1:1 PDF.
9. Created initial Excel calculator and Python generator. The example used hypothetical values: length 150 mm, ball width 60 mm, ball girth 145 mm, instep girth 150 mm, heel width 38 mm, heel height 35 mm, toe height 20 mm, foot perimeter 370 mm. The initial generated sole stitching perimeter was approximately **355.3 mm**; this discrepancy demonstrates that the outline is not reconstructed from perimeter alone.
10. User specified **1.5 mm chrome-tanned leather**. No generic shrink/stretch factor should be assumed without testing the actual hide.
11. User chose **external visible stitching (B)** rather than inside-out construction.
12. After discussing alternatives, user chose **B2 overlapping stitching** rather than B1 edge-to-edge. Trial values discussed: 6 mm overlap, 3 mm stitch distance from sole edge, 4 mm pitch, 5 mm heel seam allowance, 5 mm topline fold allowance.
13. User then requested **both B1 and B2 as mandatory options asked and answered before pattern creation**. Implemented an Excel dropdown and a Python prompt when no choice is stored. No valid choice means no PDF.
14. User requested a GitHub-ready project package with README and all discussion history. This repository records the decisions and technical context.

## Open decisions and unresolved engineering work

- Validate B1 and B2 against real sewn leather samples.
- Determine how hole positions should be paired between upper and sole after folding/overlap, with equal hole counts and consistent seam lengths.
- Obtain a traced foot outline or calibrated foot-scan shape for realistic sole geometry.
- Establish a genuine upper drafting method for 1.5 mm leather, with stretch direction and seam bulk.
- Confirm whether a heel counter, topline reinforcement, lining and separate outsole are needed.
- Extend style templates to moccasins and loafers only after the ballerina prototype is validated.

## Public research references

- https://github.com/dnewcome/3dp-shoes
- https://github.com/koustubh-dwivedy/shoeforge
- https://github.com/tobiasfs/openshoedesigner
- https://github.com/jzabihi1980/PyValentina
- https://github.com/maria-korosteleva/GarmentCode
- https://github.com/JoshDBrooks/patternmaking
- https://github.com/Piotyrius/zmanculatori
- https://github.com/peterzask/freecad-shoe-last-wb
- https://github.com/FashionFreedom/Seamly2D
