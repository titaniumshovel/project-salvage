# How to read the exclusion map

[Open the interactive map](https://titaniumshovel.github.io/project-salvage/map/) · [Public research log](https://stellwagen-salvage.keen-box-7386.chatgpt.site/)

The map covers two specific samples within **15 nautical miles** of [NOAA’s reference for the unidentified trawler](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html). We use that circle to describe the records we checked. A tow, an imprecise report or a missing position could put the right vessel outside it.

The [newspaper follow-up](newspapers.md) checks three existing records. We kept the original recorded values and the plotted samples unchanged. The [1994 echo samples](sonar.md) do not establish that the trawler was present during either reporting period.

The map displays a reported position. A rescue, a distress call and a sinking can happen in different places. The offsets on this map are for historical comparison only. Do not use them for navigation.

## Two different units

| Source | Nearby records | Positions | Flagged records |
| --- | ---: | ---: | ---: |
| [National Archives, 1980–91](https://catalog.archives.gov/id/1900012) | 144 vessel rows | 129 | 18 |
| [Coast Guard closed investigations](https://cgmix.uscg.mil/IIR/IIRSearch.aspx) | 18 activities | 18 | 7 |
| Combined | 162 records | 146 distinct | 25 |

A position can recur in both sets. The 25 flagged records share 24 distinct positions. None of these counts is a count of wrecks.

### Vessel rows

We reviewed the `RG026.VSCAS.Y8091` file using the [field definitions](https://catalog.archives.gov/medialz/electronic-records/rg-026/CASMAIN/322.2DP.pdf#page=7). Of 68,595 rows, 34,098 lacked a usable distance under a strict reading of the coordinates. That includes one zero pair and one irregular minute field the original parser accepted. The 144 nearby rows represent 136 case and date pairs. Twelve rows carry the total-loss code and 17 carry the foundering code. Eleven have both, giving **18 rows in 17 cases**.

### Limits of the radius

In the 1980–91 file, none of the 31 steel fishing-vessel entries placed within 15 nautical miles is coded as a loss. Three vessels are coded lost between 15 and 20 miles. About half the file has no usable distance, and it has little before late 1980. This does not rule out any vessel.

Of the 68,595 source lines, 33,976 have neither field, 79 have only one, 42 fail strict degree/minute checks and one has two zero values. That leaves 34,497 distances. The 31 local entries represent 25 distinct recorded identifiers. The outer band, beyond 15 and through 20 nautical miles, contains four total-loss entries for three steel fishing vessels. Source lines 845 and 48,881 are separate vessels. Lines 50,992 and 51,146 share an identifier at the same reported position, about 15.24 nautical miles away. This is distance to a reported point. It cannot locate a loss precisely.

The [position review](../analysis/position-review.csv) separates ten unplaceable reports from five more with readable coordinates inconsistent with the regional screen. We used cases or units coded Boston, Portland or Providence, or waterways beginning 01, with the same fishing and steel tests and either loss flag. The five are outside a deliberately broad regional rectangle, 38 to 46 degrees north and 64 to 72.6 degrees west. A conflict could reflect the reporting office, waterway or position. We did not relocate these cases or add them as candidates. One of them, line 5572, also appears in the [separate histories](boardings.md#a-second-check-on-eleven-other-boats).

We counted a fishing classification in either the service or use field. The 31 nearby steel fishing rows have neither flag. The only two flagged steel rows concern the tug *Mary A* and barge *Mary P* in the same case. The flags by themselves cannot tell us how many hulls remained on the seabed.

### Investigations

Eight Northeast searches in the [Coast Guard export tool](https://cgmix.uscg.mil/XML/IIRExportSearch.aspx) for 2002–09 yielded 9,077 rows and 3,372 distinct investigation activities. Some reports concern earlier incidents. The 18 nearby activities span 1992–2009. This leaves gaps in coverage of the 1990s. We could not plot 246 activities with a zero coordinate using that field.

The investigation flags describe three actual and four constructive total losses. A constructive loss can involve a boat that stayed afloat. Assisting vessels can also appear in a case. Read the individual account before associating a flag with a hull.

## Inspect and export

1. Choose **All records**, **Steel fishing**, or **Loss or foundering**. The steel fishing filter refers to the earlier vessel rows.
2. Filter by source, year, name or number. Select a symbol or use the list to reach individual entries sharing a position.
3. Use **Export selection** to save a CSV. The `reference` beginning with R marks a source line, and I marks an investigation activity. Use the `source_locator` field to find the original. The `review` field contains our interpretation.

The downloadable fields include WGS84 geodesic distances from the published reference and relative offsets in nautical miles calculated from initial bearings. One nautical mile is 1,852 metres. The land outline is simplified from [MassGIS state outlines](https://www.mass.gov/info-details/massgis-data-state-outlines). The static preview groups records at exactly equal reported offsets. The map and export reflect the review of December 21, 2026.

[Return to the project](../README.md)
