# Which openings appear in both views?

> **AI analysis only. No human has verified these interpretations.** The [extended review](photo-review.md) tests the pairings after removing entire groups of matches and examines the reel, stern and sonar.

**Two pairings are well supported. A third is tentative.** A fish partly obscures the first opening in the wide view. The two photographs alone cannot establish a total window count or give the dimensions of the house.

[Use the marked comparison](https://titaniumshovel.github.io/project-salvage/#evidence) · [Wide original](../images/wheelhouse.jpg) · [Close original](../images/detail.jpg)

| Wide view | Closer view |
| --- | --- |
| ![The wheelhouse from farther away](../images/wheelhouse.jpg) | ![An oblique view of three openings](../images/detail.jpg) |

Both photographs and the [net reel control](../images/net-reel.jpg) are by [NOAA / Stellwagen Bank National Marine Sanctuary](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html). Each original file is unchanged. The colored outlines in the guide sit on a separate layer. The [source manifest](../images/sources.json) gives the full attribution, direct URL and SHA-256 checksum of each file. See [the sanctuary’s photography page](https://stellwagen.noaa.gov/pgallery/photography.html).

## A test away from the windows

We marked the approximate corners and averaged each group of four to obtain a center. A separate search compared patches of texture on the house under several tilts, scales and stretches. Patch matching did not use the window numbers. We then used those matches to predict where the centers in the close view would fall on the wide photograph.

We repeated the fit with patches that could touch an opening removed. Coordinates below are rounded pixels from the top left in the 1,000 × 564 image.

| Opening in the close view | Marked center in the wide view | Full fit | Fit away from openings | Assessment |
| --- | --- | --- | --- | --- |
| No reliable counterpart | 1 at 210, 177 | — | — | Too little support |
| Left | 2 at 386, 177 | 390, 179 | 393, 179 | Stable |
| Middle | 3 at 527, 195 | 535, 197 | 533, 198 | Stable |
| Right | 4 at 639, 223 | 636, 223 | 670, 214 | Tentative |

The first two predictions each moved about 2.3 pixels between fits. The third moved about 36 pixels and falls outside the region supported by matched points in the stricter fit. Repeating the search across five distance-ratio thresholds, 0.70 through 0.80, and testing a quadratic fit preserved the first two pairings.

## Limits of the method

Each pair had to be the best match in both directions. We compared its distance with the next alternative at least nine pixels away. At the main threshold of 0.75, the full fit used 112 candidate pairs. The stricter fit used 59. We spaced the pairs separately in each fit. The texture comparison against the reel produced no pairs at 0.75 and two at 0.80. These counts are sensitive to choices of threshold.

A robust cubic fit estimates the change of viewpoint in two dimensions. Median errors when leaving out one pair at a time were 1.51 and 1.14 pixels. The worst errors were about 181 and 11 pixels, respectively. Nearby texture can produce correlated matches. The images helped us choose the model. These are exploratory results. They supply neither a probability of identification nor a calibrated 3D reconstruction. A dated photograph of an intact boat or additional overlapping video would let us test more features.

## Repeat the calculation

From the repository root, with Python, NumPy, SciPy and the `djpeg` executable from libjpeg-turbo available, choose a new or empty output directory and run

```sh
python3 analysis/compare.py comparison-output --controls
```

The [program](../analysis/compare.py) reads the three bundled photographs locally and checks their hashes. It requires no account or network connection. The [point table](../analysis/Pilothouse-points.csv) includes the matched pixels, patch transforms and forward residuals. The [reference results](../analysis/Pilothouse.json) include the software versions, corner coordinates, both directions of fit, sensitivity runs and the reel control. Floating point results may vary slightly between systems.

[Return to the project](../README.md) · [Share an independent reading](https://github.com/titaniumshovel/project-salvage/issues/new?template=evidence.md)
