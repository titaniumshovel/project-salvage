# Which boats were still afloat after the dive?

**369 of the 475 records have a later Coast Guard boarding that we accept.** We set aside a 2012 entry for 585098 because a rescue account describes its sinking in 1980. The other 106 include that conflict, gaps and losses elsewhere. Even an accepted boarding depends on a correct identity link.

**AI analysis awaiting human review. Updated December 31, 2026.** [Source table](../analysis/boardings.csv) · [Final batch of activities](../analysis/last-109-events.csv) · [Offline recount](../analysis/boardings.py) · [Compare the hulls](https://titaniumshovel.github.io/project-salvage/hulls/)

## How the broader search fits

The [vessel index](https://titaniumshovel.github.io/project-salvage/census/#method) keeps these 475 records separate. The 1,370 supplementary numbers include controls and other services. Of these, 447 have an accepted later boarding. Three of 11 separate Gulf comparisons have one. Across all groups, 9,056 accepted activity rows cover 819 distinct numbers. The [1,037 without one](../analysis/census/Gap-register.csv) include the original 106.

Each gap has an assessment or a record to seek. There are [242 detailed case decisions](../analysis/census/Case-decisions.csv). Later physical evidence and reports with changing profile numbers cover [82 comparison numbers](../analysis/census/README.md). We track these separately because they do not meet the same direct boarding test. The 819 figure uses only that test.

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

## Two photographs before the dive

**December 31 follow-up.** Can anyone place the two obscured boats in the April 2022 New Bedford fleet photograph? The [register and permit checks](field-records.md#two-histories-still-open) give us names to test. The number of accepted later boardings is unchanged.

Can you place either boat **after August 2009**? A dated haul-out photograph, survey or repair invoice that connects the hull to its official number would help. [Share a reference](https://titaniumshovel.github.io/project-salvage/#contact). Both boats have earlier boardings and neither has a verified position of loss here. The comparison still stands at 369 of the 475.

### Edna Mae, formerly Gloucesterman · 612943

**Confirmed from the records.** [Rob Jagodzinski’s photograph at the Penobscot Marine Museum](https://penobscotmarinemuseum.historyit.com/items/view/digital-collection/262061/search) shows *Gloucesterman* and **612943** on the bow. [Derecktor](https://derecktor.com/derecktor-built-vessels/) lists her at 76.5 feet and gives the later name *Edna Mae*. Fishing permit 330384 and hull number 612943 stay together as the name changes between [1998, row 4918](https://apps-garfo.fisheries.noaa.gov/permits/data/1998/permits_1998.csv) and [1999, row 5137](https://apps-garfo.fisheries.noaa.gov/permits/data/1999/permits_1999.csv). Row counts here include the header. The [last closed boarding we found](../analysis/boardings.csv) is November 5, 2006, activity 2814648.

**Reported by one newspaper.** In [Tim Martin’s photograph for *The Day*, November 22, 2006, p. 23](https://www.newspapers.com/image/972906320/) (subscription may be required), a crewman works on a net in New London, Connecticut. The caption names *Edna Mae*. A line above his glove obscures part of the first character on a rounded piece of gear. We read the remaining digits as **12943**.

**Our inference.** The name and the visible digits point to the same vessel. In the [2006 Northeast permit file](https://apps-garfo.fisheries.noaa.gov/permits/data/2006/permits_2006.csv), just one of 5,940 rows has a hull ID ending in 12943. That row, 5411, is also the only *Edna Mae*. The similar *Edna May* on row 5440 carries 625859. Gear can move between boats. The photograph gives us a strong lead for a wider view, and leaves the later history open.

### Edward L. Moore · 597172

**What to look for.** In [Alan Lishness’s Portland Fish Pier photograph](https://www.flickr.com/photos/lishness/487454742), *Drake* is on the left and *Edward L. Moore* on the right. The photographer’s page dates it May 6, 2007. We count seven closely spaced windows across the right-hand boat’s wheelhouse. Compare them with the [four visible openings in the sanctuary view](https://stellwagen.noaa.gov/media/img/20200731-unidentified-trawler-1-1000.jpg) and [Earl Dotter’s earlier series](https://aliciapatterson.org/earl-dotter/a-diary-of-danger-on-the-seas/). The window spacing weighs against a match if the house stayed the same. The paired names in [the 2007 permit file](https://apps-garfo.fisheries.noaa.gov/permits/data/2007/permits_2007.csv) support the identification. We cannot read an official number in the pier view.

**Confirmed in the paperwork.** The [2012 Sector IX plan, PDF pp. 7, 37 and 43](https://www.regulations.gov/document/NOAA-NMFS-2011-0264-0008) links *Edward Moore*, 597172, to permit 410194. It lists 23 authorized vessels and anticipates active fishing under 18 of 60 enrolled permits. The [2015–16 plan, PDF pp. 1 and 40](https://www.regulations.gov/document/NOAA-NMFS-2014-0111-0046) again lists 597172. A [Massachusetts list labeled 2017](https://www.mass.gov/doc/massachusetts-2016-diesel-particulate-matter-inventory-appendices-3-7-april-2018/download) gives 958.8 inches, or 79.9 feet, on sheet App 5.2-DMF, row 282. An [earlier state list, scan 94](https://www.mass.gov/doc/massachusetts-2002-diesel-particulate-matter-inventory-appendices-september-2007-0/download#page=94) gives 87 feet. The basis for the difference is unclear.

**A check against the other boats.** We compared the 22 rows on page 40 with [NOAA’s 2015 file](https://apps-garfo.fisheries.noaa.gov/permits/data/permits_2015.csv) by permit and hull number, then checked the U.S. official number in the Coast Guard vessel particulars. Two numbers disagree and two more links remain unverified. For the remaining 18 boats we counted closed boardings from May 1, 2015 through April 30, 2017, the span of the plan. Seventeen of the 18 account for 46 boardings. *Edward Moore* is the only one with none in those records. Its last closed boarding was June 13, 2006, activity 2704772. The gap gives us a reason to look for a yard record. It cannot date a loss.

[Review all 22 rows](../analysis/sector-ix-2015.csv) · [Check the 46 dates and activity IDs](../analysis/sector-ix-events.csv) · [Look up Coast Guard cases](https://cgmix.uscg.mil/xml/PSIXData.asmx?op=getVesselCases)

**What happened to the permit?** The [March 2018 Sector VII submission, pp. 2–4](https://d23h0vhsm26o6d.cloudfront.net/4_180326_7-NEFS-FY_2018_RosterEnrollment_signed.pdf#page=3) lists *Edward L Moore* and *Drake* together under inactive enrollment. [NOAA’s July decision](https://www.govinfo.gov/content/pkg/FR-2018-07-20/pdf/2018-15477.pdf) says all 56 vessels enrolled with that sector were listed as inactive for the groundfish fishery. The agency would issue letters marked inactive.

**Two records from the same fishing year.** The [Sector VII plan dated March 8, 2019, pp. 4 and 42–44](https://media.fisheries.noaa.gov/dam-migration/fy19-20_nefs_7_ops_plan.pdf#page=44) still lists 410194 under Rafaella LLC with restrictions. [NOAA’s 2019 file, row 4105](https://apps-garfo.fisheries.noaa.gov/permits/data/permits_2019.csv) lists IMT AssetCo LLC with 597172. The two documents give different company names. Neither establishes when or whether the hull itself changed hands.

*AI analysis awaiting human review. These two histories are separate from the question of which vessel lies on Stellwagen Bank.*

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

## Reading the number on Starlight

**AI analysis awaiting human review.** In [New Bedford fleet parade footage from M.L. Baron](https://www.youtube.com/watch?v=pQ8SigYHtIg&t=4599s), follow the bow around to the side of the wheelhouse. This is a useful comparison for anyone looking for a number in an old film.

| Time | What to look for |
| --- | --- |
| [1:16:39](https://www.youtube.com/watch?v=pQ8SigYHtIg&t=4599s) | The bow appears to read *Starlight* with a final mark shaped like an I. |
| [1:16:44](https://www.youtube.com/watch?v=pQ8SigYHtIg&t=4604s) | Read **5170**, skip the dark round opening, then read **00**. A doorway sits close to the wheelhouse windows. |
| [1:16:50](https://www.youtube.com/watch?v=pQ8SigYHtIg&t=4610s) | Watch the yellow net and what looks like a reel aft. Its presence leaves the exact rig uncertain. |

The footage is labeled August 16, 1987. A cutaway elsewhere in the program carries a 1986 caption. We checked 174 timed samples, including this pass, and have no independent date for this shot. Our reading is **517000**. If you were there or have another dated photograph, [tell us what you see](https://titaniumshovel.github.io/project-salvage/#contact).

**Why the number matters.** The [1981 register, page 1713](https://babel.hathitrust.org/cgi/pt?id=osu.32435027129634&seq=1725), lists a wooden *Starlight* 294992 alongside a steel *Starlight* 517000. The steel boat was built in 1968, carried WY5337 and measured 72.8 by 22.2 ft on the register. We have no dated evidence of a conversion. A fishing gear code for one year cannot establish a later refit.

**A change of name.** [Coast Guard records](https://catalog.archives.gov/id/1900012), file RG026.VSCAS.Y8091, use *Starlight II* on line 13714 in 1982 and *Starlight* on line 6831 in 1983. The second row lacks dimensions. Lines 48234 and 62664 use *Alente Jo* in 1988 and *Alentejo* in 1991. The [1989 vessel entry](https://babel.hathitrust.org/cgi/pt?id=osu.32435057092173&seq=111) is faint at the left edge. The [managing-owner index, page 2-961](https://babel.hathitrust.org/cgi/pt?id=osu.32435057092223&seq=977), clearly pairs 517000 with *Alentejo* under Starlight I, Inc. The suffix varies between sources.

**The fire and the tow.** [The Daily Item of Lynn, October 27, 1994, page 15](https://www.newspapers.com/image/948734269/) describes a fire 60 miles east of Nantucket and a helicopter rescue. A newspaper subscription may be required. [Coast Guard investigation 80596](https://cgmix.uscg.mil/XML/IIRExportSearch.aspx), case 880893, dates the fire to October 22 and describes pilothouse damage, a tow to Fairhaven Shipyard and an insurance write-off. The August 2009 date on that case is its closing date. We counted eight exports of this event once.

We still need a yard or disposal record from after the fire. The film offers a likely earlier view of the boat, before the reported damage. Nothing here places it on Stellwagen Bank. The other vessel we were looking for, [*New Bedford Star*, formerly *Sarah Marie*](sarah-marie.md), carried 504715. Both are outside the 475.

## A second check on eleven other boats

These histories lie outside the 475. One is excluded, two are probably reefed elsewhere, two are weakened but open and six are unresolved. We used independent public records to test whether a name, an incident or a later piece of paperwork could be misleading.

| Vessel and U.S. number | What the records support | What remains uncertain |
| --- | --- | --- |
| *New England* · 511430 | [Coast Guard entry 60650](https://catalog.archives.gov/id/1900012), case MC90005070, and a [memorial account](https://www.lostfishermen.com/vessel/90/New%20England) agree on a collision with *Eurojoy* on August 28, 1990 and a sinking elsewhere. | The number still appears in the [Massachusetts 2006 permit list, appendix p. 87](https://www.mass.gov/files/documents/2016/08/rp/02dslapp.pdf#page=87). Search the state PDF for 511430. Paperwork alone cannot establish a refloat. |
| *Ana Palmira* · 569464 | [USCG investigation 148750](https://cgmix.uscg.mil/XML/IIRExportSearch.aspx) records a fire in 2000. A [yard history](https://navalmarinearchive.com/sbh/shipyards/small/mastermarine.html) links the number to the name. The [New York reef guide, p. 36](https://dec.ny.gov/sites/default/files/2024-03/New%20York%20State%20Artificial%20Reef%20Guide.pdf#page=36) lists an 80-foot steel trawler by that name in 2002. | Strong reef link. The guide omits the number. |
| *Mt Sinai* · 575694 | [NOAA permit data for 2014](https://apps-garfo.fisheries.noaa.gov/permits/data/permits_2014.csv) put this number at Belford. The [state reef record, item 2](https://www.nj.gov/dep/fgw/pdf/reefs/manasquan_inlet.pdf#page=2) and a [local report](https://tworivertimes.com/belford-boat-sunk-the-first-for-new-artificial-reef/) support a 2017 sinking for a reef. | The reported lengths differ. A donation record bearing the number would resolve the link. |
| *Deborah Ann* · 544789 | [Coast Guard entry 5572](https://catalog.archives.gov/id/1900012), case 0052PRO84, reports a total loss on April 24, 1984. [Waterway code 01AIBB](https://catalog.archives.gov/medialz/electronic-records/rg-026/CASMAIN/322.2DP.pdf#page=11) denotes Buzzards Bay. | The numeric position falls on land. We did not move it or use it to calculate a distance. |
| [*Alentejo* · 517000](#reading-the-number-on-starlight) | [USCG investigation 80596](https://cgmix.uscg.mil/XML/IIRExportSearch.aspx), case 880893, records a 1994 fire, severe pilothouse damage, a tow into Fairhaven and an insurance write-off. | Final disposal unknown. A write-off alone cannot establish a sinking. |

The six other histories still lack a secure final fate. Useful checks include a dated stern view of [*Bay King*, later *Praia da Torreira*](https://navalmarinearchive.com/sbh/shipyards/small/marinebuilders.html), a yard record for [*Falcon*, 296621](https://www.ibiblio.org/hyperwar/AMH/USMM/Annual_List/1965.pdf#page=233), and a numbered record of the fate of [*Alliance*, 530910](https://navalmarinearchive.com/sbh/shipyards/small/atlanticjax.html). For *Miss Helena* (507185), *Mariano Bucolo* (512527) and *High Chaparral* (524293), [historical reports](https://catalog.archives.gov/id/1900012) contain inconsistencies in names, size or build years. None of these checks establishes a matching stern arrangement or identity.

[Share a correction or dated reference](https://github.com/titaniumshovel/project-salvage/issues/new?template=evidence.md). Include a source for any position and omit private contact details.
