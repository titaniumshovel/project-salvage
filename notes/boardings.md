# Which boats were still afloat after the dive?

**314 of the 475 records have a later Coast Guard boarding that we accept.** We do not count one more, 585098, because it conflicts with an account of the boat sinking in 1980. The other 161 include that conflict, gaps and losses elsewhere. Even an accepted boarding depends on a correct identity link.

**AI analysis awaiting human review. Updated December 22, 2026.** [Source table](../analysis/boardings.csv) · [Final batch of activities](../analysis/last-109-events.csv) · [Offline recount](../analysis/boardings.py) · [Compare the hulls](https://titaniumshovel.github.io/project-salvage/hulls/)

## The time test

The [divers’ account, pp. 7–8](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=7) places the trawler on the bottom in August 2009. The dive team's records date the dive to August 14, 2009. We kept a September 1 cutoff as a margin. Each line below counts official numbers, even if the Coast Guard boarded one vessel several times.

| Evidence returned | Earlier checks | Final 109 | All 475 |
| --- | ---: | ---: | ---: |
| Accepted closed boarding from September 1, 2009 | 219 | 95 | **314** |
| Later boarding held out because the identity conflicts | 1 | 0 | 1 |
| Closed boarding only before the cutoff | 20 | 7 | 27 |
| Data returned without a dated closed boarding | 56 | 7 | 63 |
| No usable activity response in this review | 70 | 0 | 70 |
| **Total** | **366** | **109** | **475** |

**Why we held one out.** Search [Coast Guard PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx) for official number 585098. The extract retains a May 15, 2012 boarding, activity 4312204, under vessel ID 151917. A [rescue account](https://wrussellwebster.com/articles/coast-guard-tape-of-harrowing-1980-rescue-off-massachusetts-resurfaces) describes *Hattie Rose* sinking during the night of February 7–8, 1980. We cannot tell why the records conflict. We kept the date, activity ID and raw activity count, marked the result `conflict` and gave it no weight. The original activity report could resolve the discrepancy. This does not make the boat a candidate.

Of the 315 rows with later dates, 314 count. That includes 72 of the 93 stern or western records. The other 21 in that group include this conflict. The number of later activities in the final 109 is unchanged.

Of the 63 responses without a qualifying boarding of any date, 32 contained no activities and 31 contained other records. Five of the 70 gaps lacked a verified vessel ID. A zero and an empty cell mean different things. No date of sinking follows from either.

The final 109 yielded **1,272 distinct later boarding activities** across 95 vessels. Among the other 14, a 2023 inspection under number 1158954 looked promising. The inspection type was administrative. A permit, renewal, enforcement entry, investigation or office inspection cannot establish a physical encounter.

## Check the evidence

1. Look up the U.S. official number in [Coast Guard PSIX](https://cgmix.uscg.mil/psix/psixsearch.aspx). Compare it with the exact number in the [vessel particulars](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselParticulars). A shared name alone fails this check.
2. Use that PSIX vessel ID with [getVesselCases](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselCases), January 1, 1977 through December 21, 2026. Require the same vessel ID, activity type `Boarding`, process status `Closed` and a start date. Read the calendar date as returned in `StartDtTm`.
3. Compare the latest qualifying date and activity ID with the extract. A row stores one activity on the latest date. A boarding can be strong evidence against an identity even when the registry is stale. Any error in the vessel link or date would change that inference.
4. From the repository root run `python3 -B analysis/boardings.py`. It checks the dates, uniqueness, totals, links to published examples and all later activity IDs in the final batch. This recount uses the extracts. It does not query the live service or independently verify the original reports.

The zero-based sample index follows the first 475 rows of [the hull inputs](../hulls/observations.js). It omits the three extra examples. The 70 unassessed rows have blank identifiers here. We kept this test separate from [the original physical scores](comparison.md).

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
