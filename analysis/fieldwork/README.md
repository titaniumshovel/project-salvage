# How to check the archive research

**31 December 2026 · AI analysis awaiting human review.** The Stellwagen trawler remains unidentified. [Explore the records](https://titaniumshovel.github.io/project-salvage/fieldwork/) · [Evidence and citations](../../notes/field-records.md) · [Public sources by topic](Sources.csv)

The tables include the observations that challenge each interpretation. The source index combines references used across the checks. An item can be a catalog entry, a recollection or one of several copies of a record. The number of links is not a count of independent witnesses. Some scans require a library or newspaper subscription. The data are for historical research, not navigation.

## August and September 1991

- [Depth test](https://titaniumshovel.github.io/project-salvage/fieldwork/1991.html) · [Archive guide](../../fieldwork/1991-Archive-Guide.pdf)
- [Sample grid](Depth-neighborhoods.csv) · [Depth at the reference](Depth-anchors.csv) · [Water levels](Dive-window.csv) · [All 72 scenarios](Dive-sensitivity.csv)
- [Survey times and tide stages](Dive-clocks.csv) · [Buoy windows](Buoy-windows.csv) · [Cahoon figure estimates](Figure-1-check.csv)

Use NOAA’s published trawler position as the center. The grid uses NAD83 / UTM zone 19N. A step is 100 m. Within 30 m of each point, take the median of at least 80 valid 5 m cells, falling back to at least 20 valid 10 m cells. Use W00040 at and west of the center easting, W00041 to the east. The center is evaluated separately. Of 1,084 other points within one nautical mile, 409 use the finer layer, 654 the coarser one and 21 have insufficient coverage.

For each water-level series, use the minimum and maximum from 10 a.m. through 1 p.m. Eastern daylight time. Add these to the median depth below mean lower low water. Count a point if the resulting interval overlaps the diver’s depth plus or minus the selected allowance. Test 94 and 104 ft separately. The 72 scenarios combine two depths, four allowances, three coastal series and three radii. The chart uses the finer layer first. The table also gives an alternate count using the coarser layer first.

## March and June 2006

- [Ship lookup sheets](../../fieldwork/Survey-locator.pdf) · [Ship tracks](../../fieldwork/tracks.svg) · [15 session files with NOAA links and checksums](Target-files.csv)
- [Receiver times and distances](Tracks-relative.csv) · [Logger intervals](Cadence.csv) · [Run starts](Approach-times.csv) · [Nearest passes](Recording-windows.csv)
- [Stationary periods](Control-thresholds.csv) · [Distances between stops](Stop-separation.csv) · [Camera stations on the preceding leg](Camera-control.csv)
- [Sonar illustration comparison](Illustration-comparison.csv) · [Survey IDs in the two NOAA side-scan indexes](Side-scan-crosswalk.csv)

In the ship tracks, DE means *Delaware II* and NF means *Nancy Foster*. Distances are meters relative to NOAA’s wreck position. Join the two June receivers by ship file line. For each line, take the larger of the two ranges. The longest consecutive run at or below 100 m contains 159 paired rows spanning 79 minutes on the first receiver’s clock. Keep ship logger time separate. The passes and distances describe the ship. No towfish position, sonar image or deployment is implied.

## Fishing and vessel history

- [Four tow folders and film rolls](../../fieldwork/Albatross-IV-archive-guide.pdf) · [Archive links](Archive-reference.csv) · [Survey rows](Cruise-lookup.csv) · [Weather log comparison](Weather-check.csv)
- [Two open vessel histories](Six-tests.csv) · [Four boats in the April 2022 register](April-2022.csv) · [Registration changes](IMT-matrix.csv)
- [55 sector entries and later permits](Sector-pairs.csv) · [Eight fishing rights](Fleet-rights.csv) · [Edna Mae permit checks](Edna-continuity.csv)
- [2009 AIS files](NOAA-2009.csv) · [Boston inspection catalog matches](Boston-crosswalk.csv)

Keep leading zeros in station codes and accession identifiers. In the fishing tables, MRI identifies a fishery right, ON identifies a documented vessel and FY is fishing year. The eight rights are a comparison group. A federal certificate, permit or transfer can outlast a particular hull. The inspection catalog compares numbers as printed in folder titles. The records inside remain unexamined.

## Photograph K39

- [Inspect the photograph](https://titaniumshovel.github.io/project-salvage/fieldwork/microphone.html) · [Guide coordinates and source listings](Mic-guides.json) · [Projected positions and ranges](Reference-positions.csv)
- [Brightness profile](K39-green-profile.csv) · [Switch positions](Reference-measurements.csv) · [Fastener spacing](Reference-geometry.csv)

Photograph © Heather Knowles, August 25, 2012, used with permission. Ask the photographer before reuse. Comparison photographs remain with their publishers. The coordinates refer to the original 3,008 × 2,000 frame, measured from the top left. For each reference, align the hanger and cable exit with the two provisional points by translation, rotation and uniform scaling. To check sensitivity, shift each of the four anchor coordinates independently by −5, 0 or +5 pixels. The table gives the extreme values across those 81 trials. A projected fastener is a prediction to test against the photograph.
