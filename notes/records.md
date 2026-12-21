# How to read the exclusion map

[Open the interactive map](https://titaniumshovel.github.io/project-salvage/map/) · [Public research log](https://stellwagen-salvage.keen-box-7386.chatgpt.site/)

The map covers two specific samples within **15 nautical miles** of [NOAA’s reference for the unidentified trawler](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html). We use that circle to describe the records we checked. A tow, an imprecise report or a missing position could put the right vessel outside it.

The map displays a reported position. A rescue, a distress call and a sinking can happen in different places. The offsets on this map are for historical comparison only. Do not use them for navigation.

## Two different units

| Source | Nearby records | Positions | Flagged records |
| --- | ---: | ---: | ---: |
| [National Archives, 1980–91](https://catalog.archives.gov/id/1900012) | 144 vessel rows | 129 | 18 |
| [Coast Guard closed investigations](https://cgmix.uscg.mil/IIR/IIRSearch.aspx) | 18 activities | 18 | 7 |
| Combined | 162 records | 146 distinct | 25 |

A position can recur in both sets. The 25 flagged records share 24 distinct positions. None of these counts is a count of wrecks.

### Vessel rows

We reviewed the `RG026.VSCAS.Y8091` file using the [field definitions](https://catalog.archives.gov/medialz/electronic-records/rg-026/CASMAIN/322.2DP.pdf#page=27). Of 68,595 rows, 34,096 lacked a usable distance. The 144 nearby rows represent 136 case and date pairs. Twelve rows carry the total-loss code and 17 carry the foundering code. Eleven have both, giving **18 rows in 17 cases**.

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
