# Scope, tests and exceptions

**AI analysis awaiting human review.** [Results](README.md) · [Priority histories](Findings.md) · [Table index](Guide.md)

## Interpreting a record

**C** means confirmed as read in the cited record. A record can itself be mistaken. **R** means reported, typically by a single source. **I** marks interpretation, including all dispositions, comparisons, next steps and fields ending in _I. A blank indicates a field without a retained value. Dates can refer to occurrence, report, activity start, document issue, publication or closure. Use the field named in the table. Agency links identify the source or query method. The profile, record and activity numbers provide the lookup keys.

The six characters in each [gap record](Gap-register.csv) follow these tests in order.

1. Does the reported event position agree with the wreck area? A port or reporting office cannot place an event.
2. Is the reported water depth near 105–110 feet? A hull depth describes the vessel itself.
3. Does the record support steel construction?
4. Is a measured or reported length compatible with 55–75 feet? The [2009 dive newsletter, p. 8](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=8) derives about 55 feet from beam. Both [NOAA](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html) and the [dive team's wreck page](https://northernatlanticdive.com/shipwrecks/unidentified-trawler/) give about 65 feet. Their independence is unknown. Registered, overall and Convention lengths differ. The new comparison allows partial agreement from 50 to 80 feet outside the central band. Earlier decisions and documented measurement conflicts remain.
5. Is chronology compatible with a loss estimated around 1970–90, allowing about 1995? Dated later physical activity on the same hull weighs against identity. Administrative activity alone does not.
6. Does a separate known wreck explain the vessel? A reported sinking alone cannot establish a permanent wreck.

The symbols are `=` compatible, `~` partial or uncertain, `!` contrary, `?` missing and `-` inapplicable. They are filters. A separate casualty can conflict with the target even when a subsequent refloat is possible. Rig, age and size estimates are approximate. A dated positive identification would require evidence tying the hull to this wreck.

## Primary test

The [fixed list](Original-records.csv) has 113 New England and 362 additional regional or national records. Original entry used at least one listed length of 55–80 feet, evidence of steel fishing service, a broad regional connection and a distinct usable number. Construction years through 2008 and eight missing years were admitted. The source ID locates a comparison record. For example, `blount:84` identifies a source row, while the builder number 84 belongs to the separate NARRAGANSETT entry. Preserve the raw yard label alongside the numbered profile. The [original comparison](https://titaniumshovel.github.io/project-salvage/hulls/) has limited coverage of earlier losses.

The public [Coast Guard service](https://cgmix.uscg.mil/xml/PSIXData.asmx) was checked from saved responses. Require the chosen vessel ID to match a U.S. summary or the December 2026 register. Particulars must return the identical U.S. official number, U.S. identifier type and country. In 1,657 usable profiles, 981 had both anchors, 492 summary alone and 184 register alone. No verified direct U.S. profile was retained for 197 others. The two initially tested foreign profiles were 508287 and 935092. The historical check also located 600117 under a Dominican profile. None of these three exact December register matches provides a qualifying later event under that alternate identity.

Cases were queried from 1 January 1977 through **21 December 2026**. The [boarding decision](Later-boardings.csv) uses the start date from **1 September 2009** inclusive, type Boarding, process Closed, and the verified vessel ID. Dates are the returned calendar dates. No adjustment for time zone is implied. The single rejected row is documented in the results. Status labels, permit continuity, historical vessel types, aliases and the absence of a later response cannot substitute for this test.

## Overlaps and alternate identifiers

- [Routes](Comparison-routes.csv) record 2,072 earlier entries on 1,858 distinct strings, including 12 state entries and one reserved for the separate 504715 review. Eleven distinct Gulf strings were added as a separate test. [Route totals](Route-totals.csv) show 22 later and 15 remaining in the 37 shorter records, and 18 later with 90 remaining among 108 other-service entries.
- [Membership totals](Membership-totals.csv) reconcile 2,570 strings across the three principal groups and the enumerated state and yard comparisons. This is an index of identifiers, including hypotheses. The comparison tables overlap the primary count by 65 activity rows. Outside the three groups, 325 rows are attached to their own comparison sets. Among 625 state strings, 26 priority, 49 nearby and four previously blank comparisons have event checks. The remaining 546 have no event test in those groups. Zero retained rows there does not mean a successful negative request. The [state register](State-mark-register.csv) records the separate decisions.
- The [2015 vessel release](Archived-vessel-comparisons.csv) contains 1,346,643 rows. One 67-column row at 1,174,915 failed the 66-column definition. The 1,086 primary comparisons include 1,032 gap numbers and 54 external controls. Five special histories were reserved or held from that pass, 585098, 507185, 517000, 617966 and 622586. Of the 1,032, 905 had matching official and primary number fields. The 141 new material readings were 50 steel, 44 wood, 41 fiberglass, three aluminum, two plastic and one concrete. [Stern indications](Archived-stern-indications.csv) include 14 paired vessel and event records, six vessel records alone, five event rows alone and 21 duplicate labels alone. A duplicate label is a lead.
- Of 199 primary numbers without a usable direct profile, [86 archived pairs](Historical-key-results.csv) supplied profile IDs and 113 did not. Of those 86, 27 have 139 later closed rows on changed or empty current identities. The 121 rows on 19 of the 24 [incident-linked IDs](Uncredited-identifiers.csv) are inside the 139. Fifteen archived roster probes yield five additional rows on two keys outside the primary groups. [All 144](Historical-key-boardings.csv) remain uncredited. A separate yard check has one more historical-only row. Seek the number actually used on each date and the transfer or flag history.
- The [archived damage control](Archived-damage-control.csv) paired 817 of 819 accepted numbers and IDs. The two absent were 1265462 and 1276352. A loss code can precede salvage or follow a last accepted boarding. The [damage flags](Archived-loss-flags.csv) retain these as chronology checks.

## Incident and inspection checks

The [60 export files](Incident-files.csv) use the source index and one-based worksheet row in [1,946 number/activity pairs](Incident-locators.csv). There are 8,008 distinct row references within those pairs and 8,016 participant mentions. BARBARA JOAN 632550 carries two roles in case 269081, activity 2549870, across eight exports. Worksheet column AC includes role and flag. The [73 service comparisons](Role-checks.csv) supply MISLE vessel IDs. The two views of the Coast Guard record do not count as independent witnesses.

[Workbook readings](Workbook-readings.csv) contribute 90 qualifying rows. The [later](Later-role-readings.csv) and [special](Special-case-readings.csv) comparisons add 67, and [inspection details](Inspection-checks.csv) add ten. Of the resulting 167, 122 report operation, 35 presence and ten inspection evidence. STORMY ELIZABETH 6819717 is limited to offshore presence. LINDA 4449803 returned under its own power. The brief gives 23 September and the case starts 22 September 2012. Inspection 8515191 concerns ATLAS 667434. An inspection label alone cannot establish attendance.

[Role reconciliation](Role-reconciliation.csv) compares 35 historical-ID readings and 21 prior holds, with two overlaps. The resulting 54 comprise 19 already counted, five new numbered participant records with a matching name in the brief, 11 title or limited roles, 13 holds, five outside the three groups and one earlier event. The 515191 participant in 7426199 conflicts with 515919 in the text. Activity 7626457 separately names 515191. [These decisions](Held-role-decisions.csv) retain the six earlier special questions.

| Number | Limit |
|---|---|
| 645230 | QUENAMES was nearby in 4505277. Separate 7860937 describes a later event. |
| 583332 | CATHERINE QUIGG is in transit in 4779570. The KODIAK role in 6097842 cannot establish a tow. |
| 1222160 | SOMETHING ABOUT MARY shares 3700661. The sinking concerns SIOUX. |
| 514457 | The caption and brief in 4592465 use SOUTHERN CRUSADER II. Compare the 1038917 namesake before transferring that activity. |
| 614078 | DEAN REINAUER is named in the title of 3775874. The brief alone lacks that name. Verify the flag change. |
| 536600 | LIVELY LADY has inspection 4705832 in the same case. The operator says TOO in text and II in its list. Keep the 1940 job separate. |

## Historic and yard coverage

[Source coverage](Yard-source-coverage.csv) shows 82 regional tables and 395 of 397 selected national tables retained. The regional and national sets can overlap. Two national links returned 404. The alternatives were already represented. Another 14 listed later openings were outside the initial selection. Across 55 yard questions, 133 Atlantic Marine and 177 Gulf entries, the 198 proposed number links and 167 unresolved-at-entry routes account for every row. The 167 include 16 yard, 76 Atlantic and 75 Gulf records. The [later review](Yard-final-review.csv) gives an assessment and next record per job.

Gladding-Hearn 105 is a probable ferry lengthening. [PROSPECT 263955](Yard-background.csv) changes from 62.1 to 81.6 ft with beam held at 29.5 ft. The 1966 work order and remeasurement remain missing. Gamage 112 and 115 cannot be uniquely assigned to 265664 or 281713. Job 132 likely became SACRED HEART 246614 after a planned VITO AND ANTHONY name. The 1944 press supports the name change. The 75 and 85 ft reports differ from 69.8 registered ft. The reports give 250 hp and the register gives 180. The 70 ft Derecktor 116 job remains anonymous.

[Published fleet entries](Published-fleet-citations.csv) contain 151 initial and 12 additional readings on 62 numbers. The [57 gear questions](Gear-coverage.csv) use 126 entries on 50 numbers, 46 with at least one otter-trawl reading and four with other gear. Seven lack a checked entry. Bottom otter trawl does not specify side versus stern. Set gillnets, dredges and set longlines are distinct uses. Year is the listing year.

[Older casualty codes](Early-gear.csv) give 699 fishing entries, including 142 trawl indications on 106 keys. [Thirty-nine earlier loss flags](Early-losses.csv) include four non-fishing services. [Later legacy records](Legacy-records.csv) total 2,192 on 904 numbers. Of [169 selected outcomes](Legacy-outcomes.csv), only the already excluded wood MARIA ROSA 251125 lies within the 15 nautical mile band. A distance band describes an event. It cannot identify a final wreck position. [Published Delaware reef guide readings](Delaware-guide-discrepancy.csv) for FRIEDA MARIE conflict on longitude, even within the 2023–24 edition. None is suitable for navigation. These concern another state's artificial reef.

## Paper trails and source limits

The [source inventory](Series-sources.csv) covers 90,400 Y6380 and 68,595 Y8091 records, the 397,821-row December register and selected fields from 169,430 annual permit rows, FY1994–2026. Annual locators include the header as row one. The register uses logical records without a header. FY2026 is the 20 December 2026 freeze of 3,942 rows. A separate December 29 check of 3,946 entries found no changed target number or associated permit in the three groups.

[91 grant actions](Project-actions.csv) identify intended projects. [110 comparison numbers](Project-permit-checks.csv) use separate dated permit evidence. Of [46 matching radio cards](Project-radio-checks.csv), 36 have printed dates spanning the action and ten begin later. A grant, license, cancellation or auction announcement cannot establish delivery, payment, dismantling or a trip. See [reef evidence](Reef-reconciliation.csv) for separately sourced disposal leads and inferred number links. The [718 archival locators](Archival-pointers.csv) address 425 numbers. They describe catalogue entries with no digital objects in the retained extract. Access and use statements are recorded separately.

The publication includes factual readings, source URLs and record keys. Some historical images, print scans, catalogue files and government endpoints require provider access, have changed or were unavailable. Linked records can be checked by the printed identifiers even if a particular link expires. The tables intentionally preserve conflicting facts. No absence test is evidence of sinking.
