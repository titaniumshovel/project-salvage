# What can we tell from the trawler images?

**21 December 2026 · AI analysis awaiting human verification.** The [window labels](photographs.md) incorporate a viewer’s observation from December 22. The photographs, survey illustrations and dive accounts belong to their credited sources. AI systems proposed the markings and interpretations. AI also performed the checks below. Agreement between those systems does not count as independent confirmation.

The [1994 sonar check](sonar.md) uses separate measurements from the published wreck images below. The [film comparison](field-review.md) distinguishes repeated exposures from new angles.

[Try the unmarked image first](https://titaniumshovel.github.io/project-salvage/review/) · [Numerical results](../analysis/photo-review.json) · [Python](../analysis/photo_review.py) · [Send a correction](https://github.com/titaniumshovel/project-salvage/issues/new?template=evidence.md)

**The boat remains unidentified.** The most useful result concerns a proposed axle tip. It misses the projected axle line by a large margin in both sets of markings. The windows offer two useful pairings for comparison with a dated photograph. Neither sonar display settles the length or shows an unambiguous reel. We found no readable vessel name, permanent number or builder mark in these views.

[Six dives, 2009–2021](six-dives.md) adds 85 photo observations. Two NOAA gallery images also appear in Heather Knowles’s dated sequence. Credit her for the [interior and shaft exposures](six-dives.md#which-exposures-repeat) as well as the K photographs. The wide view in A is by [Matthew Lawrence](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/library/pdfs/sb_lib_mhr_diving.pdf#page=1) / NOAA, Stellwagen Bank National Marine Sanctuary.

## Source key

All letters here refer to images in [NOAA’s gallery](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html). Numbers 3 and 5 below refer to photographs on [page 2 of the NOAA guide](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/library/pdfs/sb_lib_unid_trawl_mooring.pdf#page=2). The guide includes a drawing. Its scale applies to that drawing alone.

| Images | What to inspect | What is missing |
| --- | --- | --- |
| [A](../images/wheelhouse.jpg) and [B](../images/detail.jpg) | Front openings, central pillar and roof fitting | Both corners in one undistorted view |
| [C](../images/aft-door.jpg) and [D](https://stellwagen.noaa.gov/media/img/20200803-unidentified-trawler-11-600.jpg) | Rounded opening, position uncertain, helm, throttle and radios | Interior beam, faceplates and lower mountings |
| [E](../images/hull-opening.jpg) and [I](../images/netting.jpg) | Plate edges, openings and ribs | A continuous view between features |
| [F](../images/rudder-post.jpg) and [H](https://stellwagen.noaa.gov/media/img/20200803-unidentified-trawler-8-600.jpg) | Post, curved member and skeg area | Both ends of the curve and their attachments |
| [G](../images/net-reel.jpg) | Drum, divider and end plates | An end-on view, maker or drive mounting |
| [J](../images/side-scan.jpg) and [K](../images/multibeam.jpg) | Three large returns on two displays | Survey identifiers, scale, acquisition geometry and a labelled mosaic |

This review page uses nine NOAA files. The repository also contains photographs © Heather Knowles in `dives/photos/`, used with permission. Some may not have been published before. Ask Heather Knowles before reusing them. The [manifest](../images/sources.json) lists both sets separately. The nine files in `images/` are credited to NOAA / Stellwagen Bank National Marine Sanctuary. The [wide view](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/library/pdfs/sb_lib_mhr_diving.pdf#page=1) is by Matthew Lawrence, SBNMS. D and H in the NOAA gallery are credited to Heather Knowles. The project has no agency endorsement. Image coordinates below are pixels measured rightward and downward from the upper left of each named image.

## Reel

The [sanctuary video at 02:52](https://www.youtube.com/watch?v=oQ1LG955zWY&t=172s) adds a view of both ends and the divider together. [Check three estimates from this pass](film.md#the-reel-in-motion). The original still-image tests below remain available.

### Does the bright spot lie on a straight axle?

The proposed tip is the bright spot at **(550, 175)** toward the upper right rim of G, a 600 × 338 image. In a pinhole camera a straight line projects to a line. We drew the line through the two proposed end centers and held both the middle mark and the bright spot out of the fit.

| AI picks on G | Left, middle, right | Middle miss | Spot miss | Expected row at x = 550 |
| --- | --- | ---: | ---: | ---: |
| First | (270,184) (363,214) (482,246) | 2.69 px | 87.23 px | 265.89 |
| Later | (255,193) (368,224) (492,260) | 0.91 px | 97.57 px | 276.40 |

Both misses are perpendicular distances. Dividing the absolute 2D cross product of the hub vector and the offset to the test point by the hub separation gives that distance. Even if each end mark and the spot can move within its own 15-pixel circle, conservative lower bounds on the spot miss are **43.85 and 55.01 pixels**. The bound covers a shift of one end, a shift of the spot and the maximum change in line direction permitted by both ends. The choice of 15 pixels is a stress test. We do not know the true marking error.

A second check uses brightness along the right barrel. In three bands, columns 399–471, 405–464 and 410–459, we calculated each column’s weighted row between 182 and 274. The weight is the positive excess of 0.25 R + 0.55 G + 0.20 B above a floor of 90, 100, 110, 120 or 130. Straight fits through these column means predict row **246–256** at x = 550. Illumination and growth can bias this approach. All 15 fits reuse the same picture.

**Call.** Retire the specific identification of that bright spot as a straight, coaxial axle tip. Lens distortion, a bent part, an off-axis fitting or hidden gear could change the interpretation. This test cannot identify the bright material or establish which side carried the drive.

### Are the two bays equal?

The apparent left-to-right span ratios are **0.793 and 0.907** using distances projected onto the two hub lines. For three points on a straight axis, write the projected coordinate as `u(t) = (a t + b) / (c t + d)` with depth `Z = c t + d`. Subtract consecutive projected coordinates and cancel the middle depth. This gives

`(u2 − u1) / (u3 − u2) = (L12 / L23) × (Z3 / Z1)`.

For equal physical bays the implied left/right depth ratios are 1.261 and 1.102. An earlier squared depth term was incorrect. No depth ratio was measured.

| Another view | Selected horizontal positions | Apparent span ratio | Move the middle mark by ±10 px |
| --- | --- | ---: | ---: |
| Guide photo 5, inherited crop marks | 195, 515, 850 | 0.955 | 0.899–1.015 |
| [2015 newsletter, p. 3](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue8_2015-5944.pdf#page=3), 638 × 425 embedded image | 210, 315, 467 | 0.691 | 0.586–0.810 |

Only the differences between the inherited crop marks enter that calculation. The original crop calibration is uncertain. The numbered guide label, sand, viewing angle and unknown correspondence between the physical ends limit comparison. The 2015 frame supplies another view of the reel and was already in the published record.

The divider looks smaller than the outer plates. In an earlier example the ratio was `(306 − 16) / (389 / (1 − f) − 16)`, where f is an assumed hidden fraction. The ratio varies from 0.777 to 0.649 as f moves from 0 to 0.16. The 16-pixel allowance and the amount buried are guesses. A precise two-thirds ratio, a particular manufacturer, fabrication method, regional design or fishing practice would all go beyond this evidence.

## Wheelhouse and hull

Number A’s visible openings 1–4 from the left. A viewer traced 1 to a sliver at the far left of B and identified the rightmost opening as 4. B has three openings with enough visible corners to compare, numbered 2, 3 and 4 in the [marked guide](https://titaniumshovel.github.io/project-salvage/#evidence). **2 and 3** have the strongest texture matches. The full window count around the house is unknown.

The [2009 film comparison](film.md#comparing-the-windows) also favors A2 and A3. Moving the estimated edges farther makes the other adjacent pairs plausible.

The [first test](photographs.md) used 112 matched texture patches, then 59 away from the openings. Repeating the fit without the window areas moved the three predicted centers by 2.33, 2.33 and 35.91 pixels in A. Nearby patches can share texture. To see whether one group dominates, we divided B into 80-pixel squares from the upper left and removed one occupied square of match centers at a time. The same robust cubic model was fitted again each time.

| B opening | Largest shift in 16 full fits | Largest shift in 9 fits away from windows | Distance to nearest retained match center in B |
| --- | ---: | ---: | ---: |
| 2 · Left | 1.56 px | 4.43 px | 58.05 px |
| 3 · Middle | 0.53 px | 4.84 px | 72.80 px |
| 4 · Right | 5.95 px | 19.51 px | 88.51 px |

The first two columns of numbers are changes from the respective full-sample prediction, measured in A. The right opening in B is outside the convex hull of the 59 match centers. Changing the polynomial from quadratic to cubic puts its predicted x at 590.2 or 670.3 in A, straddling the marked 638.75. These fits reuse the images used to develop the method. They cannot recover physical dimensions.

**Roof.** The triangular fitting’s peak appears close to the extension of the center pillar. Average the facing jambs at top and bottom, then extend their line to the height of the peak. A’s peak is about 5.5 pixels left of the projected center. In B a line through (267,100) and (248,150.5) reaches x = 302.7 at row 5. The peak near x = 294 differs by 8.7 pixels. A large apparent offset shrinks when we account for tilt. The peak alone cannot locate the fitting’s base or measure parallax.

**Door and controls.** Compare the rounded roof transition, pillar spacing, corner treatment and the tall opening in C as a group. The face of the wheelhouse it belongs to is uncertain. The internal header is obscured. Seeing green through an opening does not establish an open rear wall. D shows part of the controls. The [2009 and 2010 publications and NOAA crop](film.md) appear to reuse one exposure. A [2016 view, p. 5](https://northernatlanticdive.com/wp-content/uploads/2017/02/The-Lookout-Issue-9-2016.pdf#page=5) shows a different angle but the lower assembly is still obscured. We found no reliable serial, lettering or date.

**Hull.** E shows an elongated opening beside a raised plate edge. I shows a round dark area near two ribs and netting. A connecting sequence could establish whether they belong together. There is no demonstrated pipe run, specific weld pattern, rivet pattern or equipment function. The [divers’ description](https://northernatlanticdive.com/shipwrecks/unidentified-trawler/) mentions brass frames and ports and suggests a western rig with reservations. The steel hull does not settle what the wheelhouse was made of. Color, growth, apparent window rake and the fittings alone cannot establish a yard, build decade, service in heavy weather or a conversion.

## Stern

NOAA explicitly identifies the rope-wrapped member in F as the rudder post. The [guide’s stern account and photo 3](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/library/pdfs/sb_lib_unid_trawl_mooring.pdf#page=2) describe a break ahead of the skeg, a missing propeller and a bent propeller shaft pulled partway out of its tunnel. That makes a shaft a plausible reading of the curve in H. Neither the continuity of that curve to the housing nor the equivalence of the foreground post in H to F is clear in these views.

Five AI-selected points on H fit a circle of radius 148.3 pixels with 2.29 pixels of root mean square radial error. Omit one point at a time and the radius ranges from **122.9 to 197.9 pixels**. A smooth projected curve cannot establish the original diameter, strain, alloy, steering arrangement or direction of force. We cannot infer a particular stern shape, number of propellers, sequence of damage or cause of loss. A continuous sequence from shaft tunnel to free end would be more useful than a more detailed schematic.

## Sonar

### What aligns with the drawing?

J is a 600 × 338 published display. For each triplet of marks, try all six assignments of the three large pieces with and without reflection. Allow translation, rotation and one uniform scale. Rank by root mean square distance in J. The reel is held out. We tried both area centers of [traced outlines](../analysis/review-outlines.json) and centers of bounding boxes around dark pixels on the guide.

| Reference marks on J | Best error | Second error | Predicted reel (x, y) |
| --- | ---: | ---: | ---: |
| First marks from the earlier AI analysis | 1.88 | 11.14 | 224.0, 74.1 |
| By eye | 9.58 | 19.07 | 221.9, 38.6 |
| Whole shapes | 11.61 | 18.26 | 220.1, 36.7 |
| Lower areas | 2.09 | 10.75 | 219.8, 67.8 |
| Halfway between whole and lower | 6.23 | 16.07 | 220.0, 52.2 |
| First marks with drawing boxes instead of traces | 0.43 | 11.38 | 226.2, 76.6 |

The best order is **stern → hull → wheelhouse**, left to right. Twelve extra tests using horizontal brightness variation within three fixed regions also favor this order. They use four blur widths and three thresholds. These are variations on one display. The sketch and display may derive from related work. The close fit with three points and four adjustable parameters is weak evidence by itself.

- **Mark placement matters.** Keeping the first assignment fixed, fitting only two points misses the third by 4.0–10.8 pixels. For whole shapes that grows to 25.0–66.4. Moving each of the six whole-shape coordinates by −9, 0 or +9 pixels gives 729 combinations. The leading order wins 602 and a mirrored reversal wins 127. Squeezing the width to 80% drops the first count to 447. Widening it to 120% raises the count to 665.
- **A predicted position is not a detection.** The first five fits move the reel by over 37 pixels vertically. The box fit predicts a point 41.0 pixels from an earlier suggested patch at (202,43.5). For a square around (226,77), we averaged absolute neighbor-to-neighbor brightness changes horizontally and vertically. At least as much variation occurs in 24 of 28 same-row background squares of side 11. The counts are 29/45 at 7 and 16/20 at 15. At the earlier patch the equivalent counts vary from 2/46 to 14/21. These are exploratory controls with selected locations, not a detection test.
- **Tone is ambiguous.** Display settings, slant range, relief and shadows matter. The [USGS methods guide](https://pubs.usgs.gov/of/2010/1332/htmldocs/methods-dp.html) explains the geometric corrections. No calibrated shadow height, burial, scour direction, debris motion, sinking trajectory or breakup mechanism follows from these JPEGs.

### What changes in multibeam?

K is a 596 × 338 perspective view. From lower left to upper right the three trial marks are K1 (298,187), K2 (319,167) and K3 (343,157). Treating the four apparent corners of the displayed bottom as a rectangle lets us test possible shapes. Objects rising above that plane move differently in perspective.

Six assumed width-to-height ratios from 0.75 to 2.0 and ten choices of feature centers give **49** fits with house, hull, stern in that order and **11** mirrored reversals. The ten choices use the original picks and nine brightness-based refinements with three neighborhood sizes and three weighting rules. K2 stays between the others throughout. Holding the house-first order and drawing boxes fixed, the predicted distance to a suggested small spot at (373,170) varies from 2.4 to 25.8 pixels. A square gives 9.35 pixels. The bright patch is not an established reel.

A direct comparison of J and K, assuming a square bottom, gives an initial best error of 5.88 pixels and next-best 14.77. In 2,000 trials allowing each coordinate in both original displays to vary independently and uniformly by up to 10 pixels, K2 matched the middle return 1,983 times. The original end assignment without reflection won just 997 times. These counts depend on the perturbations chosen. A dated, scaled mosaic, original grid or labelled survey frame could test the endpoints.

## Length

See the [diver scale and full length tests](scale-check.md) for the apparent equipment sizes and the proposed 59-foot peak.

The dive team's [2009 newsletter, p. 8](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=8) estimated about 55 ft from the 19 ft beam. The team's [wreck page](https://northernatlanticdive.com/shipwrecks/unidentified-trawler/) and [NOAA](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html) both give about 65 ft. We do not know whether those two figures are independent. Nobody has measured the full length. The measurement was near the stern. Its error and the maximum beam are unknown. Adding the detached house to the hull length would double count space it occupied on deck.

### Drawing scale and a failed cross-check

On page 2 at 288 dpi, the first and last dark pixel centers along the top of the eight-foot bar are 106 pixels apart. Allowing about two pixels for the border gives **104 pixels**, about 13 pixels per foot. At 216 dpi this would be 78 pixels. An earlier 90-pixel span picked up nearby lettering. Bar thickness and rendering can shift an endpoint.

Using that convention on the sketch, nearest box corners give about 19.3 feet from stern to reel. Nearest dark pixels give 22.6. For the mooring symbol and hull the horizontal box gap gives 8.8 feet, versus 16.5 for the closest ink. Those examples show why apparent agreement with the guide’s approximate distances depends on the endpoints. Hatching, symbols and labels can enter the boxes. These are checks of a drawing only.

Scaling the drawing to the five main J fits gives **2.234–2.330 pixels per foot**. On that assumption the full 19 feet occupy **42.45–44.27 pixels**. The earlier length model assumes that a visible *part* of the same width spans **52–62 pixels**. With the first fit, the required visible fraction is 1.22–1.46. A fraction above one is impossible under those assumptions. The guide could be schematic, the display may be distorted, or the marked return may measure something else. We cannot decide which it is. We therefore treat the following scores solely as a demonstration of sensitivity.

### Why changing the assumptions changes the answer

The [slider](https://titaniumshovel.github.io/project-salvage/review/#length) varies a multiplier on the visible **hull section only**. For example, 50% extra means a factor of 1.50, equivalent to one third of the total modelled section being hidden. It does not mean half the vessel is buried.

We held the same 10,000 simulated samples for both lengths. The assumed breadth is a normal draw with mean 19 and standard deviation 1.5 feet, clipped to 16–22. Uniform inputs are a visible fraction of 0.75–1, a width of 52–62 pixels, stern span of 38–48 and hull span of 66–82. These ranges are assumptions. Dividing width in pixels by visible fraction times breadth supplies the model’s scale. Subtract the stern and adjusted hull from a proposed length to get the unaccounted portion. Calling this portion “bow” is a modelling choice. Its actual extent is unknown.

Each trial scores three quantities with trapezoids. Each score rises from zero at the first endpoint to one at the second, stays at one to the third and falls to zero at the fourth.

- Unaccounted length in feet uses (−2, 4, 40, 60).
- Its fraction of total length uses either (0.05, 0.15, 0.40, 0.55) or (0, 0.12, 0.42, 0.58).
- Length divided by breadth uses (2.2, 2.7, 3.7, 4.3).

The reported score is the average of the geometric means of those three values. We separated two changes made together in earlier AI work.

| Rule for the unaccounted fraction | Hull multiplier | 55 ft | 65 ft |
| --- | --- | ---: | ---: |
| Original | 1.00 | 0.91568 | 0.66946 |
| Original | uniform 1.00–1.65 | 0.88412 | 0.88456 |
| Changed | 1.00 | 0.94651 | 0.77530 |
| Changed | uniform 1.00–1.65 | 0.92682 | 0.92450 |

With the original rule, fixing the multiplier at **1.15** favors 55 feet (0.959 vs 0.831). At **1.50** the preference flips (0.822 vs 0.955). The first sampled hundredth that favors 65 is 1.34. It is a property of this model, with no observed threshold in the wreck. **The scores are neither probabilities nor measurements.** The result cannot support a compromise estimate, a new exclusion or a change to the [existing hull comparison](comparison.md).

## Reproduce the work

From a checkout with Python, NumPy, SciPy and `djpeg` available, the first command regenerates the main JSON from the repository files. The second is optional and recomputes the underlying [window matches](photographs.md) in a new directory.

```sh
python3 analysis/photo_review.py
python3 analysis/compare.py window-check --controls
```

- [Image manifest](../images/sources.json) · [Drawing and sonar outlines](../analysis/review-outlines.json) · [Window marks and fits](../analysis/Pilothouse.json) · [Texture pairs](../analysis/Pilothouse-points.csv)
- [Main program](../analysis/photo_review.py) · [Numerical results](../analysis/photo-review.json) · [Guide checker](../analysis/check_sheet.py) · [Drawing results](../analysis/sheet-review.json)
- For the separate drawing check use the original [two-page NOAA PDF](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/library/pdfs/sb_lib_unid_trawl_mooring.pdf) and Poppler’s `pdftoppm`. Save it as `drawing.pdf`, then run `python3 analysis/check_sheet.py drawing.pdf`. This prints the page-2 measurements. The file digest is checked first. The drawing polygons use a separate 300 dpi crop, starting at x = 1050 and y = 32, width 1464, height 1318.
- The direct J/K perturbations use NumPy seed 42. The length experiment uses seed 123 and advances past the earlier model’s unrelated draws so the two runs can be compared. Small differences in JPEG decoding, PDF rendering and numerical libraries can change the last digits.
- **What the scripts cannot reproduce automatically** is the judgment behind initial marks and outlines, the assumed burial fractions or the interpretation of fittings. The scripts use specified inputs for those. Historical AI labels and schematic reconstructions were treated as hypotheses. The calculations are newly written and the original images remain unchanged.

## What would change the conclusions?

1. **Check unmarked originals first.** Mark both hub centers on G before viewing our lines. Share a second perspective if it shows an actual connection to a drive.
2. **Trace the stern.** Look in existing footage for a continuous path from shaft tunnel to tip. A separate shot of the rudder post from the same sequence could distinguish the parts.
3. **Find a durable identifier.** A frame of a structural number, builder’s plate or legible stern lettering, together with a dated independent record, could test a name. A serial on replaceable gear needs installation history.
4. **Identify the survey.** A survey name, date, frame number or scale could resolve the ambiguous sonar assignment without anyone posting coordinates.

[Submit a public correction or reference](https://github.com/titaniumshovel/project-salvage/issues/new?template=evidence.md) with an image letter and pixel pair, source page or timecode. Use existing imagery. Omit locations, private correspondence, fishing marks and material you do not have permission to publish. Please leave the wreck undisturbed.
