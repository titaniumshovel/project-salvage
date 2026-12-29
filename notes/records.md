# How to read the exclusion map

[Open the interactive map](https://titaniumshovel.github.io/project-salvage/map/) · [Public research log](https://stellwagen-salvage.keen-box-7386.chatgpt.site/)

The sanctuary publishes the [wreck position](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html) as **42° 18.73056′ N, 70° 17.8425′ W**. NOAA writes this as `N 42-18.73056 W 70-17.8425`. In decimal degrees, the same point is 42.312176, −70.297375 (latitude, longitude). The conversion preserves the published digits. They do not tell us the survey uncertainty.

The map covers two specific samples within **15 nautical miles** of [NOAA’s reference for the unidentified trawler](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html). We use that circle to describe the records we checked. A tow, an imprecise report or a missing position could put the right vessel outside it.

**A separate check by vessel number · December 29, 2026.** We matched the wider comparison to [2,192 entries from the 1980–91 file](../analysis/census/Legacy-records.csv). Among [169 flagged rows](../analysis/census/Legacy-outcomes.csv), 15 had no usable position. Only one of the other 154 fell within 15 nautical miles, the wooden *Maria Rosa* (251125), line 59905 of [Y8091](https://catalog.archives.gov/id/1900012). This test starts from a selected set of numbers. The 144 nearby entries on the map start from location. The two searches overlap and cannot be added together. Neither rules out a steel vessel outside the sample or a report with an inaccurate position.

The [newspaper follow-up](newspapers.md) compares early reports with later discoveries. The [December 27 archive check](#what-the-older-coast-guard-tables-add) covers a separate export. We kept the original recorded values and the plotted samples unchanged. The [1994 echo samples](sonar.md) do not establish that the trawler was present during either reporting period.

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

## What the older Coast Guard tables add

**December 27, 2026 · AI analysis awaiting human review.** The trawler remains unidentified. An older Coast Guard export supplied missing information for **44 existing investigations**. We kept the original map intact so readers can compare the two sources.

**Confirmed in the files.** The [2015 Coast Guard release and guide](https://web.archive.org/web/20220623200755id_/https://homeport.uscg.mil/Lists/Content/Attachments/211/MISLE%20DATA.zip) (ZIP, about 83 MiB) contains ten tables. All ten row counts match the guide, including 106,642 activities and 132,717 vessel events. The [public description](https://data.gov/maritime/safety-at-sea-us-coast-guard-marine-casualty-and-pollution-data-for-researchers/) explains the coverage. A single activity can describe events on several vessels.

Of the 3,372 investigations in the eight Northeast workbooks, 279 have incident dates in 1992–2001. We found the same activity ID and incident date for 167 in the older release. Its case number agrees in 37 and is blank in 130. Only 136 of the 167 have vessel events in that release.

| What the earlier release adds | Distinct activities |
| --- | ---: |
| Event position where the workbook had a zero latitude or longitude | 26 |
| Vessel identifier where the workbook had no usable participant number | 27 |
| Both kinds of information | 9 |
| Either kind, counting each activity once | **44** |

[Check the 44 activity IDs and dates](../analysis/record-gaps.csv). Each “yes” in the two added fields means the comparison filled that gap. A “no” means we made no addition in that field. The last two columns apply only to the 26 added positions. The file omits coordinates. To repeat the comparison, match the workbook activity ID and incident day to the activity table. Follow the activity ID to vessel events, then the vessel key to the vessel table. Count each activity once. The vessel table can reflect a later name, and an identifier can belong to another participant.

**Position check.** None of the 26 additional positions falls within 15 nautical miles. The closest is 24.7 nautical miles away. Two east longitudes warrant review. Testing west longitudes for those two also produced no nearby point. Three activities carry loss flags, with event positions 47.9, 82.3 and 168.2 nautical miles away. An event can mark a rescue or a fire. Its location alone cannot establish where a vessel sank.

### Why two dates matter

**Confirmed in the files.** A separate nationwide check found 2,165 archived activities dated 1992–2001. Only 58 fall in 1992–99. Of the 2,165, 1,373 have a recorded vessel event with a nonzero position. One activity inside the 15-mile circle, **1623132**, is absent from the eight workbooks. It carries an incident date of September 13, 2001. Both vessel events carry May 29, 2002. A search by event date instead of incident date gives zero nearby results for 1992–2001.

The event rows describe a collision involving *Fugitive* (damaged) and *Josephine* (undamaged). Neither records a sinking or contact with a submerged object. This case gives us no date for the wreck.

### Which position fits the account?

**Confirmed in the files.** For *Sailor’s Choice* (activity 1623222), the investigation point lies about 877 metres inland on the [Massachusetts outline](https://www.mass.gov/info-details/massgis-data-state-outlines). The archived event point is 29.46 nautical miles away from that point. It falls 18.4 nautical miles from the study site and 30.2 statute miles from the nearest [mapped Massachusetts coast](https://www.mass.gov/info-details/massgis-data-coastline-125000). The [Gloucester Daily Times, December 5, 2001, p. 1](https://sawyer.historyarchives.online/viewer?i=f&d=01012001-12312002&e=Sea%20Trek&m=between&ord=e1&fn=gloucester_daily_times_usa_massachusetts_gloucester_20011205_english_1&df=1&dt=3&cid=3196) reported about 31 miles offshore without specifying the starting point or units.

**Inferred.** The offshore point fits the account better. The sinking location remains uncertain. The archived vessel record for 294030 gives a wood hull, so the earlier exclusion stands.

### Why we count losses by vessel

**Confirmed calculation.** In the [1980–91 vessel file](https://catalog.archives.gov/id/1900012), 14,121 rows record US fishing vessels in 1981–91. Of those, 2,730 have their own [total loss code A](https://catalog.archives.gov/medialz/electronic-records/rg-026/CASMAIN/322.2DP.pdf#page=27). Assigning that code to every fishing vessel in a case where any vessel was lost would give 2,798. That would add 68 rows across 66 cases. The map already uses the code on each vessel’s own row.

**Still missing.** We are looking for the historical Marine Safety Information System (MSIS) files underlying 1992–2001 casualty reports. The [National Archives catalog](https://catalog.archives.gov/id/3478075) describes the series. The 2015 export comes from the successor system, MISLE. Its sparse early coverage leaves most of the 1990s unresolved. [Published research, p. 410, note 8](https://www.whoi.edu/science/MPC/dept/meetings/Luce_presentations/TRD%202001%20Paper.pdf#page=6) names the earlier tables CIRT, CIVT and VIDT. A dated file inventory, field dictionary or accession reference would help us check the link between a case and each vessel. [Send a public reference](https://titaniumshovel.github.io/project-salvage/#contact) without personal contact information.

## Inspect and export

1. Choose **All records**, **Steel fishing**, or **Loss or foundering**. The steel fishing filter refers to the earlier vessel rows.
2. Filter by source, year, name or number. Select a symbol or use the list to reach individual entries sharing a position.
3. Use **Export selection** to save a CSV. The `reference` beginning with R marks a source line, and I marks an investigation activity. Use the `source_locator` field to find the original. The `review` field contains our interpretation.

The downloadable fields include WGS84 geodesic distances from the published reference and relative offsets in nautical miles calculated from initial bearings. One nautical mile is 1,852 metres. The land outline is simplified from [MassGIS state outlines](https://www.mass.gov/info-details/massgis-data-state-outlines). The static preview groups records at exactly equal reported offsets. The map and export reflect the review of December 21, 2026.

[Return to the project](../README.md)
