# Soft Ballerina Pattern Generator (experimental)

A measurement-driven **prototype** for generating a soft ballerina/slipper sole and a one-piece upper, with optional external stitching constructions **B1** (edge-to-edge) or **B2** (overlap). Built around an Excel calculator and a Python PDF generator. Designed initially for **1.5 mm chrome-tanned leather**, with a **150 mm sample foot length**.

> **Not a validated footwear CAD system.** A set of foot measurements does not uniquely determine a sole outline or upper surface. The generated curves are heuristic approximations. Stitch-hole correspondence and fit require physical verification before cutting final leather. Do not interpret the PDF as production-ready.

## Repository contents

- `templates/ballerina_pattern_calculator.xlsx` - eight measurements, Excel formulas, design constants, mandatory B1/B2 choice.
- `src/generate_ballerina.py` - generates A4 landscape, vector 1:1 PDF patterns, seam guides and nominal hole marks.
- `examples/B2_example_150mm.pdf` - **illustrative** PDF using hypothetical measurements, not a fitted design.
- `docs/PROJECT_HISTORY.md` - requirements, research, decisions, and discussion chronology.
- `docs/GEOMETRY_AND_LIMITATIONS.md` - formulas, assumptions, and known limitations.
- `requirements.txt` - Python dependencies.

## Quick start (macOS)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/generate_ballerina.py templates/ballerina_pattern_calculator.xlsx output.pdf
```

If `Stitching choice!B2` is empty, the script **asks for B1 or B2 before producing any pattern**. It rejects invalid or missing answers. Alternatively, specify `--stitch B1` or `--stitch B2` for automated runs. The explicit flag overrides the workbook's choice.

```bash
python src/generate_ballerina.py templates/ballerina_pattern_calculator.xlsx output.pdf --stitch B2
```

The generator uses **calculated Excel cells**, not a separate set of hard-coded sizing formulas. It attempts recalculation with locally installed LibreOffice; otherwise, open/save the workbook in Excel first to populate formula caches. The original workbook is never modified by the generator.

## Workbook workflow

1. Enter the **eight yellow cells** in `Measurements!B2:B9` in millimeters: foot length, ball width, ball girth, instep girth, heel width, heel height, toe height, and foot circumference at sole level.
2. In `Stitching choice!B2`, select **B1** or **B2**, or leave it blank and answer the Python prompt.
3. Review fixed assumptions in `Design constants` and stitching trial values in `Stitching choice`.
4. Run the Python generator and inspect the output PDF.
5. Print at **Actual Size / 100%**, verify the **50 mm calibration line**, and assemble the overlapping A4 upper tiles using the printed coordinate ranges.
6. Make a trial shoe from inexpensive material first, then revise the measurements and construction parameters.

## Constructions

- **B1 edge-to-edge:** the upper and sole edges meet and are externally stitched. Hole inset is a trial parameter.
- **B2 overlap:** the upper overlaps the sole; nominal defaults are **6 mm overlap**, **3 mm stitch inset**, **4 mm hole pitch**. These are *experimental*, not validated for 1.5 mm leather.

## Output

The PDF includes a sole cutting contour, sole stitching/hole guides, a one-piece upper with heel seam guides, nominal alignment notches and a 50 mm print check. The upper is tiled over multiple A4 landscape sheets at physical scale.

## Known limitations

- The sole is a smooth parametric approximation rather than a traced, asymmetric foot outline.
- The upper is a developed strip with heuristic height transitions, not a true 3D surface flattening.
- B1/B2 stitching and hole alignment is schematic; **hole counts, path lengths and matching hole pairs are not guaranteed**. Verify manually before punching leather.
- The measured footprint perimeter is used as a comparison, not to reconstruct the sole shape.
- Material stretch, direction, toe/heel fit, lining, seam bulk and leather thickness are not modeled physically.
- No right/left anatomical asymmetry or validated grading.
- A 1:1 PDF is not evidence of a properly fitting shoe.

## License and contributions

No open-source license has been selected. Add a `LICENSE` file before inviting reuse or contributions. Contributions should focus first on fit validation, geometric correctness, and paired stitching-hole placement. See `docs/GEOMETRY_AND_LIMITATIONS.md`.
