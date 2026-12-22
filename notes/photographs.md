# Which openings appear in both views?

> **A viewer supplied the reading of 1 and 4 in B. The AI measurements and model remain unverified.** The [extended review](photo-review.md) tests the pairings after removing entire groups of matches and examines the reel, stern and sonar.

**Read from left to right in A and keep those numbers in B.** In A, a fish crosses the top of opening 1. In B, the three clear openings are 2, 3 and 4. On December 22, 2026, a viewer pointed out the narrow dark edge just left of 2 in B and identified it as 1. The arrow points to this feature near pixel (160, 109) in the 600 × 338 original. The visible strip is too narrow to mark four corners. These photos leave the full window count and the dimensions of the house open.

[Use the marked comparison](https://titaniumshovel.github.io/project-salvage/#evidence) · [Wide original](../images/wheelhouse.jpg) · [Close original](../images/detail.jpg)

| Wide view | Closer view |
| --- | --- |
| ![The wheelhouse from farther away](../images/wheelhouse.jpg) | ![Oblique view with a partly hidden opening on the left and three clear openings](../images/detail.jpg) |

Both photographs and the [net reel control](../images/net-reel.jpg) are by [NOAA / Stellwagen Bank National Marine Sanctuary](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html). The [February 2015 guide, p. 1](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/library/pdfs/sb_lib_mhr_diving.pdf#page=1) credits the wide view to Matthew Lawrence, SBNMS. Each original file is unchanged. The colored outlines in the guide sit on a separate layer. The [source manifest](../images/sources.json) gives the full attribution, direct URL and SHA-256 checksum of each file. See [the sanctuary’s photography page](https://stellwagen.noaa.gov/pgallery/photography.html).

## A test away from the windows

We marked the approximate corners of the four visible openings in A and the three clear openings in B, then averaged each group of four corners to obtain a center. The saved B indices 1–3 refer to those three sets of corners, corresponding to guide labels 2–4. A separate search compared patches of texture on the house under several tilts, scales and stretches. Patch matching did not use the window numbers. We then used those matches to predict where the centers in the close view would fall on the wide photograph.

We repeated the fit with patches that could touch an opening removed. Coordinates below are rounded pixels from the top left in the 1,000 × 564 image.

| Opening in the close view | Marked center in the wide view | Full fit | Fit away from openings | Assessment |
| --- | --- | --- | --- | --- |
| 1 · Far-left sliver | 1 at 210, 177 | — | — | Visual reading only. No center marked in B |
| 2 · Left of the three clear openings | 2 at 386, 177 | 390, 179 | 393, 179 | Stable |
| 3 · Middle | 3 at 527, 195 | 535, 197 | 533, 198 | Stable |
| 4 · Right | 4 at 639, 223 | 636, 223 | 670, 214 | Clear by position. Texture fit less stable |

The predicted centers of 2 and 3 each moved about 2.3 pixels between fits. The prediction for 4 moved about 36 pixels and falls outside the region supported by matched points in the stricter fit. That sensitivity explains the earlier question mark on 4. Repeating the search across five distance-ratio thresholds, 0.70 through 0.80, and testing a quadratic fit preserved the first two pairings.

## Why so little of 1 would show

We used the [existing model shapes](reconstruction.md#checking-the-roof) to test the viewing angle in B. We fitted the camera first to 2 and 3, then to 2, 3 and 4, at three assumed focal lengths each. None of these fits used a mark on 1 in B.

In the revised model, opening 1 projects almost edge-on. Its predicted span across the projected centerline is **0.4–4.1 pixels**, compared with **48–54 pixels** for 2. The predicted center ranges from x = 153 to 166 and y = 114 to 118. These are model predictions in the source image, not measured dimensions of the sliver. The initial model reverses the corner order in all six fits, putting the face of 1 on the far side of the curve. The result depends on the assumed shape. Neither version simulates the thickness of the frame or checks what blocks the view.

The revised shape is consistent with a narrow glimpse of 1. The model was developed from these same photos, so the projection cannot independently identify the dark edge.

## Limits of the method

Each pair had to be the best match in both directions. We compared its distance with the next alternative at least nine pixels away. At the main threshold of 0.75, the full fit used 112 candidate pairs. The stricter fit used 59. We spaced the pairs separately in each fit. The texture comparison against the reel produced no pairs at 0.75 and two at 0.80. These counts are sensitive to choices of threshold.

A robust cubic fit estimates the change of viewpoint in two dimensions. Median errors when leaving out one pair at a time were 1.51 and 1.14 pixels. The worst errors were about 181 and 11 pixels, respectively. Nearby texture can produce correlated matches. The images helped us choose the model. These are exploratory results. They supply neither a probability of identification nor a calibrated 3D reconstruction. A dated photograph of an intact boat or additional overlapping video would let us test more features.

## Repeat the calculation

From the repository root, with Python, NumPy, SciPy and the `djpeg` executable from libjpeg-turbo available, choose a new or empty output directory and run

```sh
python3 analysis/compare.py comparison-output --controls
```

To repeat just the angle check, run `python3 analysis/window_edge.py` with NumPy and SciPy. The [script](../analysis/window_edge.py) prints all twelve fits. Negative widths indicate reversed corner order. The reported error for 4 measures the distance between its projected and marked centers in B. Only the camera fits using 2 and 3 omit 4.

The [program](../analysis/compare.py) reads the three bundled photographs locally and checks their hashes. It requires no account or network connection. The [point table](../analysis/Pilothouse-points.csv) includes the matched pixels, patch transforms and forward residuals. The [reference results](../analysis/Pilothouse.json) include the software versions, corner coordinates, both directions of fit, sensitivity runs and the reel control. Floating point results may vary slightly between systems.

[Return to the project](../README.md) · [Share an independent reading](https://github.com/titaniumshovel/project-salvage/issues/new?template=evidence.md)
