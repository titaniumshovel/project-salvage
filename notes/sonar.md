# Did the 1994 survey see the wreck?

**AI analysis awaiting human review · December 22, 2026.** Two passes covered the area. A group of three short, unusually strong peaks is worth checking. We cannot attribute it to a wreck, infer a loss date or identify a vessel.

[Inspect the four pings](https://titaniumshovel.github.io/project-salvage/sonar/) · [Compare the other sonar images](https://titaniumshovel.github.io/project-salvage/review/#sonar) · [Newspaper trail](newspapers.md)

## How to read the survey

The [November 1994 USGS release, Open-File Report 98-222](https://pubs.usgs.gov/publication/ofr98222) includes processed soundings and echo samples. On the first disc, see the survey description in README.HTM. The Canadian survey ship *Frederick G. Creed* used a 95 kHz Simrad EM 1000 with 60 beams. A ping is one sound transmission. We examined the sequence of samples recorded for each beam after that transmission.

The project compared beam centers within 30 m of the reference for the unidentified trawler. The table separates ordinary depth picks from those marked 22. A flag needs interpretation. It cannot identify the source of an echo.

| Pass | Ordinary picks | Minimum / median / maximum depth, m | Flag 22 |
| --- | ---: | --- | ---: |
| November 13 | 209 | 28.92 / 29.18 / 29.36 | 5 |
| November 14 | 71 | 28.92 / 29.21 / 29.74 | 2 |

The reported depths at A, C and D are 29.23, 29.27 and 29.45 m. A strong sample can lie away from the picked depth and from the beam center. On November 13, overlapping 5 m neighborhoods around those three projected centers had 5, 7 and 8 usable traces. Their largest signed samples were −24, −24 and −26. We found no clear repeat, including in a wider 10 m comparison. Crossing angle, footprint, navigation and instrument settings differ between passes.

## The four pings

We interpreted the version 2 HDCS files using the [MB-System reader](https://github.com/dwcaress/MB-System/blob/master/src/mbio/mbr_omghdcsj.c) and [HDCS definitions](https://github.com/dwcaress/MB-System/blob/master/src/mbio/mbsys_hdcs.h). We compared stored signed bytes. We made no conversion to decibels and no correction for gain. These numbers cannot identify steel.

For each ping on the first stored beam of one November 14 line, take its largest sample. Out of 8,600 slots, 8,399 have samples. Three peaks occupy four consecutive slots across 0.90 seconds. The second slot is empty on this beam. All 59 other beams have samples for that transmission.

| Slot | Samples | Peak | Position relative to recorded center | Best five-sample mean | Full mean |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 256 | +7 | −11 | −21.2 | −49.04 |
| B | 0 | — | — | — | — |
| C | 251 | +5 | −12 | −13.4 | −49.82 |
| D | 226 | −1 | −6 | −22.0 | −50.45 |

The [plotted data](../analysis/sonar-excerpts.csv) use offsets −30 to +12 around the stored center. That excerpt includes all three single-sample maxima. The [ranks and moving averages](../analysis/sonar-ranks.csv) use complete traces, so some best windows fall outside the plots. The mean ranks fall to 595, 862 and 1,108. If several traces have the same score the table gives the first and last possible rank. Run `python3 -B analysis/sonar_excerpt.py --check` to verify the plots against the excerpts.

## What happened at similar instrument changes?

The fields labeled power and TVG switched from 238/202 to 240/204 at A and returned five slots later. The field names describe the file layout. The physical meaning of the transition remains open. We have asked a hydrographic specialist how to test for an acquisition effect.

A second reader implemented in Python checked the archived byte ranges and the summary values. For every instance of that same change on the line, keep the next four slots including the first changed record. Take the third-largest per-ping maximum, counting an empty slot as missing. All 99 windows had at least three values. The test asks whether three large values occur together.

| Subset, each including the observed change | Cases | Observed third peak | Strongest other third peak |
| --- | ---: | ---: | ---: |
| Same pair of fields before and after | 99 | −1 | −18 |
| Changed state persists for at least four slots | 82 | −1 | −19 |
| Same five-slot duration and return to the prior pair | 3 | −1 | −25 |

In the last row the only two alternatives scored −25 and −26. Each row narrows the first group. The totals overlap. Holding the same pair of stored fields without requiring a transition leaves 1,442 nonempty records. A, C and D still rank first, second and third by peak. Selecting ordinary returns with 200–275 samples within that subset leaves 1,163 records and the same three leaders.

One reason to be cautious is the opposite edge of the swath. All four of its maxima were in the top tenth of that beam’s nonempty readings. This happened at 11 of the 99 changes, including the one here. The adjacent beam on the original side had zero of four readings in its own top tenth. For this check we count ties conservatively, requiring at most 10% of the beam’s nonempty readings to be as high or higher. [Settings comparison](../analysis/sonar-settings.csv)

On four selected lines we also checked all 60 beams, for 240 combinations. Two combinations had exactly three peaks meeting the third-place threshold within four consecutive slots. Allowing extra ties at the threshold gave four combinations. The other strict example was away from the target. The selection followed inspection of the data. It gives no false-alarm rate.

## How close did the cameras get?

A [2005 newspaper report](https://www.newspapers.com/image/842323004/) led to a separate test. Could a picture taken on one of the mapping cruises give us a date by which the wreck was already on the bottom?

| USGS collection | What we compared | Closest mapped approach |
| --- | ---: | ---: |
| [Data Series 469](https://pubs.usgs.gov/ds/469/html/DataCatalog.html), 1994–2004 | 10,624 still photo positions | 1.43 km |
| [SIM 2840](https://pubs.usgs.gov/sim/2840/HTML/CONTENTS.HTM), 1993–2004 | 2,894 video tracks | 185 m |
| [R/V Auk](https://doi.org/10.5066/P9ERNGJ2), 2016–19 | 233 video tracks | 754 m |
| [R/V Auk](https://doi.org/10.5066/P9G7QARQ), 2020–21 | 168 video tracks | 937 m |

The nearest indexed still was taken in 1996. Its [downward view](https://pubs.usgs.gov/ds/469/html/SeabedPhotos.html) covered only about **76 × 51 cm**. We checked the distances using both sets of position fields in the photo release and repeated the calculation on a projected map. All three checks picked the same frame.

We measured to the closest point along each of 157,481 video track segments, including the stretches between recorded fixes. The closest approach was also in 1996. These are rounded distances to mapped positions. Navigation errors and the camera’s offset from the vessel can affect them. We reviewed the indexes, without inspecting the underlying tapes or photos for this test. None of these collections establishes whether the wreck was present in 1994. Other surveys may have followed different paths.

[Download the four coverage totals](../analysis/camera-coverage.csv) · [Follow the newspaper trail](newspapers.md#from-the-newspaper-to-dated-data)

## What would change the conclusion?

The [1994–96 map series](https://pubs.usgs.gov/of/2000/of00-410/) combines dates. See the [shaded relief](https://pubs.usgs.gov/of/2000/of00-410/pdf/sunillum.pdf) and [backscatter](https://pubs.usgs.gov/of/2000/of00-410/pdf/pseudo.pdf). A high-contrast patch in either composite cannot establish activity in a particular year.

The survey manual gives horizontal resolution on the order of one tenth of water depth at 16 knots. At 29 m depth that works out to roughly 2.9 m. The vertical figure is about 1% or better. These are general specifications. They cannot determine the footprint of a particular outer beam. The manual reports ship positioning to 10 m or better. Replacing the processed ship positions with interpolation between navigation records changed the projected distances by several meters.

The [survey evaluation on PDF page 23](https://data.ngdc.noaa.gov/platforms/ocean/nos/coast/W00001-W02000/W00040/DR/W00040.pdf#page=23) warns that finding small features such as wrecks was outside the survey design. Two related 5 m grids at [*Josephine Marie*](https://stellwagen.noaa.gov/maritime/josephine-marie.html), a known 1992 loss, show just 0.32 and 0.30 m between the local median and shallowest cell. The comparable differences near the unidentified trawler were 0.12 and 0.11 m. These are checks on map sensitivity. The two grids share underlying observations.

A dated independent pass with recognizable structure or a survey note linking an object to a recorded observation could establish that it was there by a particular date. A better explanation of the instrument settings could also retire this clue. The historical survey and the later [published wreck imagery](photo-review.md) have separate provenance.

**Scope of this release.** The tables omit the line identifier, record numbers, navigation and time of day. The excerpts support checking the plots. They cannot reproduce a search across the entire archive. Please use the [private contact form](https://titaniumshovel.github.io/project-salvage/#contact) for technical corrections and leave out position information.
