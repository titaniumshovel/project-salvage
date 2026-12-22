# Can we measure the boat from the divers?

[Compare the two illustrative lengths](https://titaniumshovel.github.io/project-salvage/model/) and [inspect the model assumptions](reconstruction.md). The same digital wheelhouse can sit on either hull.

**AI analysis only. No human has verified these readings.** A proposed reconstruction put the pilothouse at about 11 feet across and a net reel end plate at 4.4 feet across. We could reproduce those numbers from the proposed marks. We could also move them substantially without changing anything about the boat. Please use the shapes to compare photographs and keep these dimensions out of exclusion rules.

[Try the arithmetic](../analysis/apparent_scale.py) · [Check the hull length model](../analysis/length_test.py) · [Review the original pictures](photo-review.md#length) · [Look at the video](film.md#matching-a-patch-across-two-shots)

## What the photographs can tell us

The method takes a feature’s span in pixels, divides it by another span and multiplies by an assumed size in inches. That requires comparable distance from the camera, orientation and image scale. A hand near a plate does not put the diver’s head at that same distance. We have no measured reference object at a known orientation, camera calibration or survey control in these shots.

| View | What we could reproduce | What changes the reading |
| --- | --- | --- |
| [A · wheelhouse](../images/wheelhouse.jpg) | The 533-pixel width gives 10.24 ft from the breathing pack and 11.58 ft from the bent diver. Combining these gives 10.81 ft. | The calculation assumes a 22.5 in pack and a 74 in shoulder-to-fin span. Changing the common scale by 20% gives 8.65–12.97 ft. Neither size has been established for this diver. |
| [G · net reel](../images/net-reel.jpg) | A 170.70-pixel line across the left plate gives 4.36 ft using shoulders and 4.50 ft using the head. | Moving one proposed head endpoint by 10 pixels changes the latter to 3.38 ft. Changing it by 20 gives 2.70 ft. These are sensitivity tests. |
| [H · curved member, Heather Knowles](https://stellwagen.noaa.gov/media/img/20200803-unidentified-trawler-8-600.jpg) | A 21.54-pixel thickness divided by a 47-pixel head mark and multiplied by 9.5 inches gives 4.35 inches. Multiplying by an assumed 1.15 distance factor gives 5.01. | Taking off either 1.5 or 2 inches for growth gives 3.51 or 3.01 inches. Both amounts appear in the proposal. We have no measurement of the growth or the original diameter. See the [stern evidence](photo-review.md#stern). |
| [E · hull opening](../images/hull-opening.jpg) | The opening and the proposed tank reference span 134.63 and 134.33 pixels. The result of 26.06 inches closely repeats the 26-inch input. | The cylinder, its true endpoints and both viewing angles remain uncertain. The raised edge could have several functions. |

The pilot house’s roof mark is 38 pixels tall in A. The same arithmetic gives **9.25 inches in projection**. A proposed true height of 2–2.5 feet would need a different viewing correction. We cannot establish a height, number of supports or function from the silhouette.

In G the proposed 30-pixel head line runs from (188,42) to (188,72). Its top sits below the visible outline of the hood. Try y = 32 or 22 with the other end fixed. There is no guarantee that either line measures the full height of a head. Similarly, a 30 degree correction gives a 6.25 ft reel length, but 0 and 45 degrees give 5.41 and 7.65 ft. Neither angle nor length has been measured.

The divider appears smaller than the end plates. Its marked span divided by the mean of the other spans gives **67.9%**. Using the two ends separately gives 76.0% or 61.4%. The right plate runs off the image. This diameter comparison asks a different question from the [divider’s position along the barrel](film.md#the-reel-in-motion).

**Why agreement can mislead.** Two scales from the same diver share the target line and may share much of the distance error. One example keeps the original averaging weights and treats the distance and target errors as fully shared. The nominal spread changes from 1.24 to 1.64 feet for the wheelhouse and from 0.45 to 0.52 feet for the reel. These assumed errors have no demonstrated coverage. They cannot supply confidence limits.

The [swim past the windows](https://www.youtube.com/watch?v=oQ1LG955zWY&t=82s) does not independently calibrate A. At 01:22 the diver extends off screen. At 01:27 the legs are bent and the fins still run off the right edge. Even when both ends come into view later the diver is swimming in front of the house at an unknown distance.

## Why 59 feet is a model result

The dive team's [2009 newsletter, p. 8](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=8) estimated about 55 ft from the 19 ft beam. The team's [wreck page](https://northernatlanticdive.com/shipwrecks/unidentified-trawler/) and [NOAA](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html) both give about 65 ft. We do not know whether those two figures are independent. Nobody has measured the full length. The width near the stern does not establish the widest point. Any calculation that uses that width shares an input with the shorter estimate.

The proposed model scores lengths from 45 to 85 feet using assumed spans on a sonar display, visibility, a width distribution, the remaining length and a length-to-width rule. The wheelhouse, fitted map rotation, reel position and video supply **no independent term** in that calculation. We reproduced the proposed result using the second of the [two rules for missing length](photo-review.md#why-changing-the-assumptions-changes-the-answer). The slider on the review page uses the first rule.

| Assumed multiplier on the visible hull section | Highest score at | At least 85% of highest score | Score at 55 ft | Score at 65 ft |
| --- | ---: | ---: | ---: | ---: |
| Uniform from 1.00 to 1.65 | 59 ft | 52–69 ft | 0.927 | 0.925 |
| Fixed at 1.00 | 54 ft | 48–63 ft | 0.947 | 0.775 |
| Fixed at 1.65 | 65 ft | 57–72 ft | 0.766 | 0.959 |

The second and third rows change just one assumption. The actual hidden fraction is unknown. Keeping the first row and changing the chosen threshold from 85% to 95% narrows the band to 55–65 ft. Changing the random seed alone can swap which of the two published estimates scores higher. The scores cannot tell us which is more probable. The [drawing and sonar scales](photo-review.md#drawing-scale-and-a-failed-cross-check) also disagree under the proposed assumptions.

Run `python3 analysis/apparent_scale.py` with standard Python. Run `python3 analysis/length_test.py` with NumPy to regenerate the full sweep, vary the threshold and repeat with 40 seeds. The scripts contain the numbers used here. They do not need private material.

## One named suggestion checked again

**Cap’n Bill, official number 242428, remains excluded.** Its number is listed in the [Rockland documentation file](https://catalog.archives.gov/id/2066573). Compare the [1979 vessel entry](https://babel.hathitrust.org/cgi/pt?id=osu.32435027129659&seq=255) and [owner index](https://babel.hathitrust.org/cgi/pt?id=osu.32435027129667&seq=599). The [Coast Guard casualty series](https://catalog.archives.gov/id/1900010) includes the February 1978 record. In [the vessel file](https://catalog.archives.gov/medialz/electronic-records/rg-026/CASMAIN/RG026.VSCAS.Y6380), find serial 82410 and number 242428 at the start of the same row. Character 28, counting from one, is 2. The [codebook, scan 37](https://catalog.archives.gov/medialz/electronic-records/rg-026/CASMAIN/322.1DP.pdf#page=37) gives wood for 2 and steel for 1. This is an existing exclusion. The similar name on a separate chart report does not settle its identity or exact loss day.

**The useful next evidence** would be an original frame showing a scale or known fitting beside a structural feature, a dated builder photograph with a distinctive layout, or a legible identifier on the boat. None of these tests identifies a particular yard or narrows the loss to a single decade.
