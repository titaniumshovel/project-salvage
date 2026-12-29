# Index to the public tables

**AI analysis awaiting human review.** [Results](README.md) · [Findings](Findings.md) · [How to read the tables](Methods.md)

Choose the number or route before comparing names. Read identifiers as text to preserve prefixes and leading zeroes. The links point to CSV files. The row counts exclude headers. Several tables index the same underlying observation. Do not add their row counts to estimate the size of the fleet.

## Census and decisions

| Table | Rows | First identifying fields |
|---|---:|---|
| [Case decisions](Case-decisions.csv) | 242 | frame, comparison label, profile |
| [Cohorts](Cohorts.csv) | 1,856 | frame, group, number |
| [Comparison routes](Comparison-routes.csv) | 2,083 | entry, route, description |
| [Control citations](Control-citations.csv) | 22 | control, number, grade |
| [Control name readings](Control-name-readings.csv) | 7 | number, edition, scan |
| [Gap evidence](Gap-evidence.csv) | 1,037 | frame, number, comparison label |
| [Gap register](Gap-register.csv) | 1,037 | frame, group, number |
| [Later boardings](Later-boardings.csv) | 9,057 | frame, group, number |
| [Later physical evidence](Later-physical-evidence.csv) | 167 | number, activity, case |
| [Membership check](Membership-check.csv) | 2,570 | key, home, in direct census |
| [Membership totals](Membership-totals.csv) | 9 | home, distinct keys, keys with later |
| [Original records](Original-records.csv) | 475 | row, source id, number |
| [Prior cases](Prior-cases.csv) | 225 | case row, name, prior status |
| [Prior controls](Prior-controls.csv) | 28 | control, name, working number |
| [Route totals](Route-totals.csv) | 30 | route, description, source rows |
| [Series sources](Series-sources.csv) | 36 | category, records, url |

## Profiles, contemporary reports and sector evidence

| Table | Rows | First identifying fields |
|---|---:|---|
| [Corroboration](Corroboration.csv) | 85 | reference, number, period |
| [Decal records](Decal-records.csv) | 3 | number, vessel id, row |
| [Focus dates](Focus-dates.csv) | 94 | number, group, lane |
| [Historical citations](Historical-citations.csv) | 112 | key, number, topic |
| [History sources](History-sources.csv) | 59 | reference, number, period |
| [Inspection catalog](Inspection-catalog.csv) | 2 | naid, series, start year |
| [Ksarar permits](Ksarar-permits.csv) | 35 | year, record, number |
| [Permit continuity](Permit-continuity.csv) | 15 | number, baseline permit, baseline rows |
| [Permit corporations](Permit-corporations.csv) | 2 | number, permit, file year |
| [Registry name citations](Registry-name-citations.csv) | 12 | number, edition, page |
| [Sector comparison](Sector-comparison.csv) | 45 | year, row, permit |
| [Sector held events](Sector-held-events.csv) | 6 | number at incident, roster name, permit |
| [Sector history](Sector-history.csv) | 16 | filed or effective, kind, locator |
| [T boat comparisons](T-boat-comparisons.csv) | 2 | row, ID, name |
| [T boat files](T-boat-files.csv) | 2 | number, title, naid |
| [Three event lists](Three-event-lists.csv) | 45 | number, psix id, row |
| [Two historic links](Two-historic-links.csv) | 12 | number, line, case |

## Named roles and agency cross-checks

| Table | Rows | First identifying fields |
|---|---:|---|
| [Added history roles](Added-history-roles.csv) | 54 | number, group, scope |
| [Additional activity checks](Additional-activity-checks.csv) | 72 | number, group, scope |
| [Bonansa checks](Bonansa-checks.csv) | 3 | number, MISLE, activity |
| [Companion cases](Companion-cases.csv) | 6 | number, misle, activity |
| [Earlier role readings](Earlier-role-readings.csv) | 37 | number, cohort, MISLE |
| [Further case readings](Further-case-readings.csv) | 24 | number, cohort, MISLE |
| [Held role decisions](Held-role-decisions.csv) | 21 | number, reported, misle |
| [Incident files](Incident-files.csv) | 60 | source index, district, vessel class |
| [Incident locators](Incident-locators.csv) | 1,946 | number, group, activity |
| [Later role readings](Later-role-readings.csv) | 120 | number, cohort, MISLE |
| [Name history roles](Name-history-roles.csv) | 76 | number, cohort, MISLE |
| [Role checks](Role-checks.csv) | 73 | number, group, activity |
| [Role reconciliation](Role-reconciliation.csv) | 54 | number, activity, frame |
| [Special case readings](Special-case-readings.csv) | 13 | number, cohort, MISLE |
| [Status case readings](Status-case-readings.csv) | 14 | number, cohort, MISLE |
| [Status controls](Status-controls.csv) | 3 | number, psix id, activity |
| [Workbook readings](Workbook-readings.csv) | 132 | number, group, name |

## Historical profiles and inspection records

| Table | Rows | First identifying fields |
|---|---:|---|
| [Archived damage control](Archived-damage-control.csv) | 819 | number, cohort, entry |
| [Archived extra identifiers](Archived-extra-identifiers.csv) | 112 | number, cohort, comparison |
| [Archived key deficiencies](Archived-key-deficiencies.csv) | 25 | number, MISLE, activity |
| [Archived key inspections](Archived-key-inspections.csv) | 55 | number, MISLE, activity |
| [Archived key limitations](Archived-key-limitations.csv) | 4 | number, MISLE, activity |
| [Archived key narratives](Archived-key-narratives.csv) | 35 | number, MISLE, activity |
| [Archived loss flags](Archived-loss-flags.csv) | 92 | number, cohort, scope |
| [Archived role index](Archived-role-index.csv) | 496 | number, cohort, scope |
| [Archived state checks](Archived-state-checks.csv) | 625 | mark, exact mark rows, exact count |
| [Archived stern indications](Archived-stern-indications.csv) | 46 | number, cohort, entry |
| [Archived vessel comparisons](Archived-vessel-comparisons.csv) | 1,086 | number, cohort, entry |
| [Deficiency index](Deficiency-index.csv) | 129 | number, misle, scope |
| [Earlier inspections](Earlier-inspections.csv) | 8 | number, date, psix id |
| [Historical key boardings](Historical-key-boardings.csv) | 144 | number, group, MISLE |
| [Historical key other](Historical-key-other.csv) | 82 | number, group, MISLE |
| [Historical key results](Historical-key-results.csv) | 214 | number, group, scope |
| [Inspection checks](Inspection-checks.csv) | 100 | number, reference name, misle |
| [Uncredited activity index](Uncredited-activity-index.csv) | 607 | number at incident, misle, activity |
| [Uncredited identifiers](Uncredited-identifiers.csv) | 24 | number at incident, group, misle |

## Roster and shipyard research

| Table | Rows | First identifying fields |
|---|---:|---|
| [Historic yard controls](Historic-yard-controls.csv) | 3 | number, summary rows, registered row |
| [Roster archive index](Roster-archive-index.csv) | 36 | route, number, archive name |
| [Roster boardings](Roster-boardings.csv) | 166 | number, route, cluster |
| [Roster incidents](Roster-incidents.csv) | 7 | route, number, activity |
| [Roster key checks](Roster-key-checks.csv) | 63 | route, number, cluster |
| [Roster links](Roster-links.csv) | 63 | route, job, name |
| [Roster permits](Roster-permits.csv) | 163 | route, number, file year |
| [Roster radio index](Roster-radio-index.csv) | 139 | route, number, name |
| [Roster record index](Roster-record-index.csv) | 63 | route, number, register row |
| [Unassigned roster review](Unassigned-roster-review.csv) | 167 | route, frame, review line |
| [Yard background](Yard-background.csv) | 21 | evidence, question, reference |
| [Yard builder controls](Yard-builder-controls.csv) | 12 | builder word, number, row |
| [Yard extra boardings](Yard-extra-boardings.csv) | 102 | number, group, MISLE |
| [Yard extra controls](Yard-extra-controls.csv) | 14 | route, reason, number |
| [Yard extra events](Yard-extra-events.csv) | 8 | number, table, line |
| [Yard extra history](Yard-extra-history.csv) | 17 | number, collection, line |
| [Yard extra keys](Yard-extra-keys.csv) | 27 | number, routes, comparison |
| [Yard extra links](Yard-extra-links.csv) | 28 | route, number, entry |
| [Yard extra radio](Yard-extra-radio.csv) | 42 | number, name, call |
| [Yard final review](Yard-final-review.csv) | 167 | route, frame, review line |
| [Yard number checks](Yard-number-checks.csv) | 310 | number, frame, group |
| [Yard numbered review](Yard-numbered-review.csv) | 198 | route, frame, review row |
| [Yard outcomes](Yard-outcomes.csv) | 26 | number, frame, group |
| [Yard previous probes](Yard-previous-probes.csv) | 63 | route, number, basis |
| [Yard register readings](Yard-register-readings.csv) | 19 | check, route, volume |
| [Yard report comparisons](Yard-report-comparisons.csv) | 4 | number, year, report |
| [Yard report scope](Yard-report-scope.csv) | 14 | number, reported year, terms |
| [Yard role checks](Yard-role-checks.csv) | 3 | number, psix id, activity |
| [Yard row controls](Yard-row-controls.csv) | 59 | table, row, route |
| [Yard source coverage](Yard-source-coverage.csv) | 493 | frame, key, label |

## Historical fishing and casualty records

| Table | Rows | First identifying fields |
|---|---:|---|
| [Archival pointers](Archival-pointers.csv) | 718 | number, catalog name, basis |
| [Condition code check](Condition-code-check.csv) | 3 | scope, rows, any FNDRNG |
| [Docking case](Docking-case.csv) | 2 | number, frame, line |
| [Docking number controls](Docking-number-controls.csv) | 59 | number as filed, comparison key, kind |
| [Early code comparisons](Early-code-comparisons.csv) | 5 | line, number, case |
| [Early event controls](Early-event-controls.csv) | 12 | number, frame, line |
| [Early gear](Early-gear.csv) | 699 | number, frame, line |
| [Early later checks](Early-later-checks.csv) | 7 | number, line, date |
| [Early losses](Early-losses.csv) | 39 | number, frame, line |
| [Early records](Early-records.csv) | 752 | number, group, line |
| [Early register controls](Early-register-controls.csv) | 5 | number, row, vessel id |
| [Gear coverage](Gear-coverage.csv) | 57 | number, entry, checked |
| [Legacy outcomes](Legacy-outcomes.csv) | 169 | group, number, line |
| [Legacy records](Legacy-records.csv) | 2,192 | group, number, line |
| [Neighbor archive index](Neighbor-archive-index.csv) | 27 | number, catalog name, naid |
| [Neighbor case index](Neighbor-case-index.csv) | 110 | comparison, a, b |
| [Number neighbors](Number-neighbors.csv) | 35 | a, b, name |
| [Printed registers](Printed-registers.csv) | 210 | number, edition, scan |
| [Published fleet citations](Published-fleet-citations.csv) | 163 | set, number, year |
| [Register observations](Register-observations.csv) | 410 | number, group, row |
| [Towing service](Towing-service.csv) | 47 | number, credit, tow rows |

## Permits and state strings

| Table | Rows | First identifying fields |
|---|---:|---|
| [Annual observations](Annual-observations.csv) | 3,944 | number, group, file year |
| [Comparator boardings](Comparator-boardings.csv) | 46 | lane, requested, profile |
| [Massachusetts alternates](Massachusetts-alternates.csv) | 126 | record, as filed, label |
| [Massachusetts observations](Massachusetts-observations.csv) | 191 | number, group, list year |
| [Massachusetts questions](Massachusetts-questions.csv) | 34 | question, as filed, record |
| [Official comparators](Official-comparators.csv) | 11 | lane, requested, source labels |
| [Selected identities](Selected-identities.csv) | 463 | series year, record, number |
| [State annual records](State-annual-records.csv) | 4,295 | number, filed, FY |
| [State blank comparisons](State-blank-comparisons.csv) | 4 | lane, requested, source labels |
| [State incident links](State-incident-links.csv) | 18 | group, incident mark, date |
| [State mark register](State-mark-register.csv) | 625 | state string, original lane, current lane |
| [State near](State-near.csv) | 49 | lane, requested, source labels |
| [State priority](State-priority.csv) | 26 | lane, requested, source labels |
| [Supplemental state boardings](Supplemental-state-boardings.csv) | 228 | lane, requested, profile |

## Funds, disposal and radio identifiers

| Table | Rows | First identifying fields |
|---|---:|---|
| [Agency radio checks](Agency-radio-checks.csv) | 46 | number, source id, ship name |
| [Delaware guide discrepancy](Delaware-guide-discrepancy.csv) | 3 | vessel as printed, state, authority |
| [Project actions](Project-actions.csv) | 91 | grant, naid, physical record |
| [Project extra links](Project-extra-links.csv) | 9 | grant, number, project |
| [Project permit checks](Project-permit-checks.csv) | 110 | grant, action, project |
| [Project radio checks](Project-radio-checks.csv) | 46 | grant, number, project |
| [Project radio variants](Project-radio-variants.csv) | 10 | grant, number, project |
| [Radio counterexamples](Radio-counterexamples.csv) | 4 | number, ship name, source id |
| [Reef reconciliation](Reef-reconciliation.csv) | 5 | number, association I, state row |
| [Selected radio licences](Selected-radio-licences.csv) | 54 | number, sh, licence |
| [Vessel radio controls](Vessel-radio-controls.csv) | 7 | number, vessel, kind |

## Initial notifications and related controls

| Table | Rows | First identifying fields |
|---|---:|---|
| [Added initial coverage](Added-initial-coverage.csv) | 65 | number, archive name, normalized labels |
| [Added initial reports](Added-initial-reports.csv) | 12 | number compared, activity, year |
| [Event report coverage](Event-report-coverage.csv) | 371 | number, activities, days |
| [Event report years](Event-report-years.csv) | 34 | year, vessel, reports |
| [Event to report](Event-to-report.csv) | 84 | number, year, report |
| [Initial report years](Initial-report-years.csv) | 37 | description records, distinct qualified reports, key pairs |
| [Initial reports](Initial-reports.csv) | 25 | number, report, reported date |
| [Report references](Report-references.csv) | 10 | number, activity, USCG start |

## Regional and name comparisons

| Table | Rows | First identifying fields |
|---|---:|---|
| [Alaska FFP counts](Alaska-FFP-counts.csv) | 22 | year, source, sha256 |
| [Alaska FFP entries](Alaska-FFP-entries.csv) | 90 | number, scope, archive year |
| [Alaska comparisons](Alaska-comparisons.csv) | 7 | number, scope, reported name |
| [Name comparisons](Name-comparisons.csv) | 85 | normalized name, number, permit |
| [Name coverage](Name-coverage.csv) | 53 | normalized name, comparison, keys |
| [Name series rows](Name-series-rows.csv) | 720 | series year, record, number |
| [Regional file index](Regional-file-index.csv) | 170 | number, port, row |
| [Regional file summary](Regional-file-summary.csv) | 14 | index, rows all, vessel rows retained |
