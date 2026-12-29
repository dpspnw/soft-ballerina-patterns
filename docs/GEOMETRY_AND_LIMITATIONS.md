# Geometry and formula reference

## Workbook inputs (mm)

`L` foot length; `W` ball width; `BG` ball girth; `IG` instep girth; `HW` heel width; `HH` desired rear upper height; `TH` toe height; `FC` measured foot perimeter at sole level.

## Derived quantities in Excel

- Sole length = `L + toe_length_ease` (trial 8 mm).
- Sole maximum width = `W + width_ease` (trial 3 mm total).
- Sole heel width = `HW + heel_width_ease` (trial 2 mm).
- Toe upper height = `TH + toe_upper_ease + BG * toe_coverage_fraction` (trial 2 mm + 0.12 BG).
- Side upper height = `BG * side_height_fraction + (IG-BG) * instep_coefficient` (trial 0.28 BG + 0.10 difference).
- Rear upper height = `HH`.
- Sole stitching perimeter = numerical perimeter of generated parametric outline. Compare to `FC` but do not equate them.

The toe and side height formulas are **heuristic prototype rules**, not derived from a verified shoe-drafting textbook or physical leather model.

## Sole geometry

A symmetric, varying-width oval with longitudinal coordinate `x = length*(1-cos(t))/2` and transverse coordinate `y = 0.5*local_width(x)*sin(t)`. Local width interpolates from heel to forefoot using a smoothstep function. This is a toy shape, not an anatomical tracing. The Python code discretizes the curve and computes a polygon perimeter.

## Upper geometry

The lower upper boundary is a straight developed line with length equal to the sole polygon perimeter. Upper height transitions from heel height to side height to toe height and back, with a fold allowance at the topline. This simplification does **not** conserve a real 3D surface metric or account for curvature, stretching, or left/right asymmetry.

## Stitch construction

- **B1:** Edge-to-edge. Upper and sole edges are intended to meet, with an experimental inward stitch offset.
- **B2:** Overlap. The upper cut extends below its developed lower reference by the overlap distance. The sole remains at its nominal outline. Hole offsets are experimental.
- The generator currently distributes holes independently on the upper developed line and the sole offset curve. **These paths have different lengths and may yield different hole counts**. Do not pre-punch leather from this output without manual alignment or revising the algorithm to pair holes by shared seam parameter.

## Print geometry

ReportLab uses PDF points; `1 mm = 72/25.4 points`. PDF pages are A4 landscape, with the upper split into overlapping horizontal tiles. Print at 100% and verify the 50 mm line. Check the upper tile coordinate labels when assembling.

## Validation backlog

1. Record a physical traced footprint and compare perimeter and widths with generated sole.
2. Replace toy sole with parameterized traced outline.
3. Develop actual upper from a tape shell, draping experiment or calibrated 3D foot surface.
4. Ensure one-to-one matching hole IDs, count and seam distances for both B1/B2.
5. Test with 1.5 mm chrome-tanned leather, including stretch direction, fold thickness, and heel retention.
6. Create golden-master PDF tests with a 50 mm ruler and edge/path length checks.
