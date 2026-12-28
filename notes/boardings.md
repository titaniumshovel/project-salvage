# Which boats were still afloat after the dive?

**369 of the 475 records have a later Coast Guard boarding that we accept.** We set aside a 2012 entry for 585098 because a rescue account describes its sinking in 1980. The other 106 include that conflict, gaps and losses elsewhere. Even an accepted boarding depends on a correct identity link.

**AI analysis awaiting human review. Updated December 28, 2026.** [Source table](../analysis/boardings.csv) · [Final batch of activities](../analysis/last-109-events.csv) · [Offline recount](../analysis/boardings.py) · [Compare the hulls](https://titaniumshovel.github.io/project-salvage/hulls/)

## The time test

The [divers’ account, pp. 7–8](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=7) places the trawler on the bottom in August 2009. The dive team's records date the dive to August 14, 2009. We kept a September 1 cutoff as a margin. Each line below counts official numbers, even if the Coast Guard boarded one vessel several times.

| Evidence returned | First 366 | Final 109 | All 475 |
| --- | ---: | ---: | ---: |
| Accepted closed boarding from September 1, 2009 | 274 | 95 | **369** |
| Later boarding held out because the identity conflicts | 1 | 0 | 1 |
| Closed boarding only before the cutoff | 25 | 7 | 32 |
| Data returned without a dated closed boarding | 61 | 7 | 68 |
| No usable activity response in this review | 5 | 0 | 5 |
| **Total** | **366** | **109** | **475** |

**Why we held one out.** Search [Coast Guard PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx) for official number 585098. The extract retains a May 15, 2012 boarding, activity 4312204, under vessel ID 151917. A [rescue account](https://wrussellwebster.com/articles/coast-guard-tape-of-harrowing-1980-rescue-off-massachusetts-resurfaces) describes *Hattie Rose* sinking during the night of February 7–8, 1980. We cannot tell why the records conflict. We kept the date, activity ID and raw activity count, marked the result `conflict` and gave it no weight. The original activity report could resolve the discrepancy. This does not make the boat a candidate.

Of the 370 rows with later dates, 369 count. That includes 72 of the 93 stern or western records. The other 21 in that group include this conflict. The number of later activities in the final 109 is unchanged.

Of the 68 responses without a qualifying boarding of any date, 37 contained no activities and 31 contained other records. A zero and an empty cell mean different things. No date of sinking follows from either.

The final 109 yielded **1,272 distinct later boarding activities** across 95 vessels. Among the other 14, a 2023 inspection under number 1158954 looked promising. The inspection type was administrative. A permit, renewal, enforcement entry, investigation or office inspection cannot establish a physical encounter.

## What the missing records changed

On December 28 we recovered activity records for **64 of the 69 gaps** in the [previous table](https://github.com/titaniumshovel/project-salvage/blob/8785afc1bf7851c545b113af005c6b579e83cff0/analysis/boardings.csv). The sample still contains 475 boats.

- **54** gained a later boarding. They account for 627 distinct activity IDs. The original comparison placed 51 in other uses and left the layout of three unresolved. None was among the 93 with evidence of a stern or western rig.
- **Five** had only earlier closed boardings. **Five** returned an activity table with no dated closed boarding.
- **Five** still lack a direct link from a U.S. official number to a Coast Guard vessel profile. Other evidence can resolve a boat in this group.

The [review table](../analysis/boarding-review.csv) gives the earlier and current decision for each sample index. The [full activity table](../analysis/later-boardings.csv) contains 4,716 distinct later boarding IDs, including the single disputed entry. Repeated trips add evidence about a boat’s history. Each boat counts once.

### Why we checked the kind of number

In the [Coast Guard summary search](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselSummary), 99 searches returned more than one U.S. profile with the same digits. In 97 of those searches, every additional profile carried a duplicate label in its name or status. For the remaining two, we checked the identification field in the [vessel particulars](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselParticulars).

| Digits | Profile counted for this test | Other profile kept separate |
| --- | --- | --- |
| 1069510 | 478282, *McKenzie*, U.S. official number, 13 later boardings | 1301885, *McKinzie*, filed as an IMO number, one boarding in 2014 |
| 656088 | 215369, *Nancy Christine II*, U.S. official number, only earlier boardings | 574420, entered as a hull number |

These are database fields. They do not establish how many physical boats the entries represent. All 64 recovered links also match the number and Coast Guard vessel ID in the [December 2026 register](comparison.md#which-records-entered-the-comparison), file vesdocDec26Rtab.zip.

## Two photographs with readable numbers

**A dated exclusion.** In the [Coast Guard photograph of *Ruthie B*](https://www.ntsb.gov/investigations/PublishingImages/RuthieB.jpg), look below the wheelhouse for **610395**. The [NTSB preliminary account](https://www.ntsb.gov/investigations/Pages/DCA26FM008.aspx) dates the picture to February 22, 2026. The same number appears under [Blount hull 224](https://navalmarinearchive.com/sbh/shipyards/small/blount.html). The yard list gives 71 feet and [the captain’s own description published by WBUR](https://www.wbur.org/news/2015/03/09/nantucket-fisherman-innovates-internet) gives 77. The photograph puts this boat afloat long after the 2009 dive, whichever length one uses. It rules her out without relying on the reported fate of the boat the next day.

Row 438 stays outside the direct boarding count. [Coast Guard investigation](https://cgmix.uscg.mil/XML/IIRExportSearch.aspx) 4138228, case 567978, September 6, 2011, records *Ruthie B* under 610395. That activity also appears under vessel ID 174495, filed under IMO 7947881. We kept that profile’s 15 later boardings separate. Counting the photograph as a boarding would obscure how the identification was tested.

**A dockside comparison.** On the [cover of Barnstable’s November 2005 application](https://barnstable.gov/Departments/ComprehensivePlanning/Plans_and_Documents/Hyannis-Growth-Incentive-Zone.pdf#page=1), look for *Miss Holly* on the bow and **912284** on the wheelhouse. [St. Charles hull 89](https://navalmarinearchive.com/sbh/shipyards/small/stcharles.html) traces the number from *Miss Julie Phu* through *Miss Holly* to *Incentive*. The register gives 60 by 19 feet. Compare the corner of the house and the side opening with the [wreck photographs](https://titaniumshovel.github.io/project-salvage/dives/). The cover dates the publication. The date of the exposure is unknown.

The [1980–91 casualty file](https://catalog.archives.gov/id/1900012), row 52771, uses the same number for *Duc Tien I* and reports a total loss in 1989. The photograph and the later record warrant caution about the number and the loss code. PSIX vessel 289026 has boarding 3893018 on November 16, 2010. That boarding was already counted in row 37. There is no verified explanation for the discrepancy.

## Expectation and Act II

**What changed on December 27.** Row 275, counting from zero, was empty in the [previous activity table](https://github.com/titaniumshovel/project-salvage/blob/34133a9cfab432a2a81740e5ed73cd6f73695bee/analysis/boardings.csv). A fresh lookup for **602888** raised the accepted count from 314 to 315. The sample, the September 2009 cutoff and the decision on *Hattie Rose* stayed the same.

1. **One number under two names.** In the [1980–91 Coast Guard casualty file](https://catalog.archives.gov/id/1900012), records 5571, 39686 and 64447 of RG026.VSCAS.Y8091 give *Act II* and D602888. The [December 2026 register](https://www.dco.uscg.mil/Portals/9/DCO%20Documents/5p/CG-5PC/INV/Merchant%20Vessels%20of%20US/vesdocDec26Rtab.zip), row 105983, gives *Expectation*, 602888 and vessel ID 167677. The [Jacksonville yard list](https://navalmarinearchive.com/sbh/shipyards/small/atlanticjax.html) connects both names at hull 4181. It gives 70 feet, the register 70.5 feet and the casualty file 83 feet. The reason for the difference remains open.
2. **Twelve later boardings.** The [Coast Guard summary](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselSummary) and [case list](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselCases) return 31 activities for 167677 through December 21, 2026. Of 21 closed boardings, 12 fall between March 25, 2010 and May 17, 2022. The two 2023 entries were inspections. [Review all 31 activities by date and ID](../analysis/expectation-events.csv).
3. **A check on the identity link.** The [Coast Guard investigation workbooks](https://cgmix.uscg.mil/XML/IIRExportSearch.aspx) for fishing vessels in all districts match the vessel name, number, activity and case in 2013 (row 1796, activity 4692837, case 649738) and 2021 (row 606, activity 7231952, case 1263953). Those two events add no boardings. The records come from the same agency. We have yet to check original boarding reports.

## Check the evidence

1. Look up the U.S. official number in [Coast Guard PSIX](https://cgmix.uscg.mil/psix/psixsearch.aspx). Compare it with the exact number in the [vessel particulars](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselParticulars). A shared name alone fails this check.
2. Use that PSIX vessel ID with [getVesselCases](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselCases), January 1, 1977 through December 21, 2026. Require the same vessel ID, activity type `Boarding`, process status `Closed` and a start date. Read the calendar date as returned in `StartDtTm`.
3. Compare the latest qualifying date and activity ID with the extract. A row stores one activity on the latest date. A boarding can be strong evidence against an identity even when the registry is stale. Any error in the vessel link or date would change that inference.
4. From the repository root run `python3 -B analysis/boardings.py`. It checks the dates, uniqueness, totals, links to published examples, changes since December 27 and all later activity IDs, including a separate reconciliation of the final batch. This recount uses the extracts. It does not query the live service or independently verify the original reports.

The zero-based sample index follows the first 475 rows of [the hull inputs](../hulls/observations.js). It omits the three extra examples. The five rows without direct links have blank identifiers in the boarding table. In the review table, US_profiles counts U.S. summaries that returned the exact digits. matched_key is one when the selected vessel ID also matched. The stern_subtype column refers only to the Coast Guard designation “Trawler, Stern.” We kept this test separate from [the original physical scores](comparison.md).

The last batch also supplied 14 formal [overall measurements](../analysis/last-109-lengths.csv). Two length values changed. Seven scores changed at one or both estimates because a measured length can also replace the allowance for a registered length. All 14 still lack an established layout in this comparison. None earns full points. The earlier [11-length exercise](comparison.md#checking-11-lengths) is separate.

## A second check on eleven other boats

These histories lie outside the 475. One is excluded, two are probably reefed elsewhere, two are weakened but open and six are unresolved. We used independent public records to test whether a name, an incident or a later piece of paperwork could be misleading.

| Vessel and U.S. number | What the records support | What remains uncertain |
| --- | --- | --- |
| *New England* · 511430 | [Coast Guard entry 60650](https://catalog.archives.gov/id/1900012), case MC90005070, and a [memorial account](https://www.lostfishermen.com/vessel/90/New%20England) agree on a collision with *Eurojoy* on August 28, 1990 and a sinking elsewhere. | The number still appears in the [Massachusetts 2006 permit list, appendix p. 87](https://www.mass.gov/files/documents/2016/08/rp/02dslapp.pdf#page=87). Search the state PDF for 511430. Paperwork alone cannot establish a refloat. |
| *Ana Palmira* · 569464 | [USCG investigation 148750](https://cgmix.uscg.mil/XML/IIRExportSearch.aspx) records a fire in 2000. A [yard history](https://navalmarinearchive.com/sbh/shipyards/small/mastermarine.html) links the number to the name. The [New York reef guide, p. 36](https://dec.ny.gov/sites/default/files/2024-03/New%20York%20State%20Artificial%20Reef%20Guide.pdf#page=36) lists an 80-foot steel trawler by that name in 2002. | Strong reef link. The guide omits the number. |
| *Mt Sinai* · 575694 | [NOAA permit data for 2014](https://apps-garfo.fisheries.noaa.gov/permits/data/permits_2014.csv) put this number at Belford. The [state reef record, item 2](https://www.nj.gov/dep/fgw/pdf/reefs/manasquan_inlet.pdf#page=2) and a [local report](https://tworivertimes.com/belford-boat-sunk-the-first-for-new-artificial-reef/) support a 2017 sinking for a reef. | The reported lengths differ. A donation record bearing the number would resolve the link. |
| *Deborah Ann* · 544789 | [Coast Guard entry 5572](https://catalog.archives.gov/id/1900012), case 0052PRO84, reports a total loss on April 24, 1984. [Waterway code 01AIBB](https://catalog.archives.gov/medialz/electronic-records/rg-026/CASMAIN/322.2DP.pdf#page=11) denotes Buzzards Bay. | The numeric position falls on land. We did not move it or use it to calculate a distance. |
| *Alentejo* · 517000 | [USCG investigation 80596](https://cgmix.uscg.mil/XML/IIRExportSearch.aspx), case 880893, records a 1994 fire, severe pilothouse damage, a tow into Fairhaven and an insurance write-off. | Final disposal unknown. A write-off alone cannot establish a sinking. |

The six other histories still lack a secure final fate. Useful checks include a dated stern view of [*Bay King*, later *Praia da Torreira*](https://navalmarinearchive.com/sbh/shipyards/small/marinebuilders.html), a yard record for [*Falcon*, 296621](https://www.ibiblio.org/hyperwar/AMH/USMM/Annual_List/1965.pdf#page=233), and a numbered record of the fate of [*Alliance*, 530910](https://navalmarinearchive.com/sbh/shipyards/small/atlanticjax.html). For *Miss Helena* (507185), *Mariano Bucolo* (512527) and *High Chaparral* (524293), [historical reports](https://catalog.archives.gov/id/1900012) contain inconsistencies in names, size or build years. None of these checks establishes a matching stern arrangement or identity.

[Share a correction or dated reference](https://github.com/titaniumshovel/project-salvage/issues/new?template=evidence.md). Omit coordinates, fishing marks and private contact details.
