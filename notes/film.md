# The 2009 trawler video and the Plymouth screening

**AI analysis only. No human has verified these interpretations.** The wreck is still unidentified. We found two official uploads of a short video about this trawler.

- [Stellwagen Bank National Marine Sanctuary, November 24, 2009](https://www.youtube.com/watch?v=oQ1LG955zWY). The title and description name the unidentified trawler and describe the same four pieces as the [sanctuary’s current account](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html).
- [NOAA Sanctuaries, February 14, 2017](https://www.youtube.com/watch?v=svJXzH0tMAQ). The title, player duration and views at 00:18, 01:32 and 02:52 match, with a logo on this copy. We count one sequence. We did not compare every frame.

**Was this shown at Plymouth Yacht Club?** The first upload came 33 days after the October 22 screening. Neither the upload description nor the meeting minutes establish that the same edit was shown, who filmed each shot or when each dive took place. A dated program, a participant’s recollection or the original edit would help.

[Watch by scene](https://titaniumshovel.github.io/project-salvage/#film) · [Send a time and an observation](https://titaniumshovel.github.io/project-salvage/#contact) · [Research log](https://stellwagen-salvage.keen-box-7386.chatgpt.site/)

## Check the footage

Pause at a time below, then look a second or two either way. These are approximate player readings. Some transitions blend two views. The letters refer to the [photo key](photo-review.md#source-key).

| Start in the 2009 upload | What to check |
| --- | --- |
| [00:13](https://www.youtube.com/watch?v=oQ1LG955zWY&t=13s) | A diver approaches an opening. The yellow lettering moves with the suit. At 00:23–00:28 a mask is visible through a tall opening. |
| [00:32](https://www.youtube.com/watch?v=oQ1LG955zWY&t=32s) | Interior. Compare the tall opening at left, the diagonal member and the rectangular openings beyond it at 00:37 and 00:42. The view blends into another shot around 00:47. Can you relate the fittings to the helm in D? |
| [00:52](https://www.youtube.com/watch?v=oQ1LG955zWY&t=52s) | Follow the orange growth beside an opening, then two little dark circles above a white patch as the camera moves. |
| [01:09](https://www.youtube.com/watch?v=oQ1LG955zWY&t=69s) | Two broad openings and a narrower apparent opening around the right corner. Compare the frame edges and the post between them with A and B. Camera angle can make the same window look narrower. A total window count remains open. |
| [01:32](https://www.youtube.com/watch?v=oQ1LG955zWY&t=92s) | Close view of a rim. Around 01:37 a bright irregular patch sits above an opening. We cannot read it as lettering. |
| [01:56](https://www.youtube.com/watch?v=oQ1LG955zWY&t=116s) | A triangular fitting projects above an edge. Compare the silhouette at the top of A and B. Its function is unresolved. |
| [02:14](https://www.youtube.com/watch?v=oQ1LG955zWY&t=134s) | Plate edge, then upright strips and a small cutout around 02:28. A diver passes a sloping member with a raised loop at [02:38](https://www.youtube.com/watch?v=oQ1LG955zWY&t=158s). The edit alone cannot join the pieces. |
| [02:49](https://www.youtube.com/watch?v=oQ1LG955zWY&t=169s) | Look at the net reel through [02:52](https://www.youtube.com/watch?v=oQ1LG955zWY&t=172s) and [02:54](https://www.youtube.com/watch?v=oQ1LG955zWY&t=174s). Both outer plates and the smaller divider are in view together before the left edge crops out. Dark patches on the barrel could be recesses, shadow or growth. |

We found no legible vessel name, official number or maker’s plate in the sampled views. An original frame, even a few seconds before or after a cut, might change this.

## The reel in motion

The divider appears close to the midpoint in this pass. This is useful when checking an [angled still](photo-review.md#are-the-two-bays-equal) where the two spans look different. The film does not settle their physical widths.

| Player time and channel | Left, middle, right x estimates in pixels | Divider position | Stress test |
| --- | --- | ---: | ---: |
| [02:49, sanctuary](https://www.youtube.com/watch?v=oQ1LG955zWY&t=169s) | 310, 625, 920 | 51.6% | 39.3–63.9% |
| [02:52, sanctuary](https://www.youtube.com/watch?v=oQ1LG955zWY&t=172s) | 195, 575, 950 | 50.3% | 40.4–60.3% |
| [02:53, NOAA](https://www.youtube.com/watch?v=svJXzH0tMAQ&t=173s) | 180, 605, 1025 | 50.3% | 41.4–59.2% |

We estimated each plate’s center near the barrel by eye in a 1,145 × 644 player, measured from its left edge and rounded to five pixels. These are rough marks from one moving shot. The wide face at left makes that center particularly hard to place. To approximate the paused views on a desktop player, use the 70%, 90% and 80% seek shortcuts and advance 40, 5 and 25 seconds respectively. Small differences in player rounding are expected.

Calculate the fraction as `(middle − left) / (right − left)`. The [reproducible check](../analysis/reel_video.py) tries every combination of ±50 pixels at the outer plates and ±25 at the divider. Those are chosen offsets, not statistical confidence intervals. Even ±10 pixels at all three marks allows 50% in each view. The calculation does not correct for depth or lens distortion. We cannot assign a drive side, regional practice, make or model from these marks.

**For a second opinion**, use the unmarked video first. Please include the time, which features you used and any equipment catalog or comparison photograph that supports your reading. Keep locations and private details out of public replies.

## How the accounts fit

| When | What the source establishes |
| --- | --- |
| August 2009 | The [divers’ account, p. 7](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=7) names the unknown trawler and the intended October presentation. [Page 8](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=8) describes video, still photographs and a measurement taken during the mid-August visit. |
| October 22, 2009 | [Stellwagen Bank Sanctuary Advisory Council, meeting 28, p. 10, section VII.iv](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/management/sac/sac28minutes.pdf#page=10) records a short screening at Plymouth Yacht Club. Heather Knowles and Matthew Lawrence presented a joint summer dive on an unnamed wreck. The minutes do not identify the type of vessel. |
| November 24, 2009 | The [sanctuary upload](https://www.youtube.com/watch?v=oQ1LG955zWY) places an edited trawler video in public circulation that year. The page supplies no screening reference. |
| January 27, 2010 | [Meeting 29, PDF 4](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/management/sac/sac29minutes.pdf#page=4) describes a proposal for a summit case study. Selection and reuse of the footage remain unconfirmed. |

Two useful catalog phrases are **The SAC Dive** and **Stellwagen SAC Dive**. The dive team, purpose, season and planned meeting connect the records. A slide, filename, dated reel or copy of the presentation could settle the attribution.

### A second way to find the footage

The sanctuary's ecology team [reviewed earlier ROV and diver surveys](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/management/sac/45sacminutes.pdf#page=6). In [March 2016, PDF 22](https://nmsstellwagen.blob.core.windows.net/stellwagen-prod/media/archive/management/sac/46sacminutes.pdf#page=22), the team listed a shallow unidentified trawler for future analysis. The report leaves the survey date, camera and review outcome open. The team's material could include the same film.

## What the 18-wreck study leaves open

In [a firsthand account](https://kirstinmeyer.blogspot.com/2021/09/artificial-reefs.html), Kirstin Meyer-Kaiser describes reviewing sanctuary archaeological video going back to 2003 alongside newer work. There are **two different spreadsheets** to distinguish.

- **Published study.** Under Supplementary material for [Meyer-Kaiser, Mires and Haskell (2022)](https://doi.org/10.3354/meps13987), the *Totals* sheet covers 18 wrecks. Rows 16–18 list three 2009 samples. All three are wood, at depths of 105, 82 and 80 **meters**. The trawler lies at roughly 105–110 **feet** (32–34 m). The three metal entries in rows 10, 11 and 15 are *Mystery Collier*, *NF 2006 Target 1* and *Josephine Marie*. None fits this wreck. The *Paul Palmer* row concerns 2005. [Check the spreadsheet locally](../analysis/check_study.py) with the publisher’s original file. The script omits location columns.
- **Film inventory sought.** Item 15 of [NOAA request 63171](https://www.ncei.noaa.gov/archive/atrac/export/2021-05-11T14-36-48.pdf?id=63171#page=2) describes a list connecting **video segment names to years and wrecks**. Item 10 distinguishes historical sanctuary material from the 2019–20 *Pixel* ROV work. Still filenames record when someone extracted a frame. A folder label and the corresponding index row could tell us which dive it belongs to.

[Project 16630](https://www.ncei.noaa.gov/archive/atrac/projectdetails.html?id=16630) records an affirmative archive decision with ingest pending when checked on December 21, 2026. The proposal includes frame grabs, counts and selected highlights. It does not promise a complete set of original recordings. We have found no public copy of the segment index and no confirmed row for this wreck. All 18 published rows have an age value. Whether unknown age caused any footage to be left out is an open question.

**The most useful clue would be a segment label, year and timecode** from a source folder, an unused clip or the 2016 review notes. Keep the original recording, the short film and any later analysis separate until a catalog entry or matching frames connect them.

### Do the study codes identify the trawler?

Ten of the 18 entries in the publisher’s *Totals* sheet use an `STB-` label. The three 2009 entries, `STB-024`, `STB-025` and `STB-027`, are all wood. A gap between numbers tells us nothing about the steel trawler. The numbers also do not follow sampling year. For example, the team sampled `STB-016` in 2004 and `STB-005` in 2012.

[NOAA’s management plan, activity MH 3.3 on PDF page 42](https://stellwagen.noaa.gov/media/docs/2023-sbnms-final-management-plan.pdf#page=42) describes an inventory of sites and survey targets. We have no verified link between those inventory records and the study labels. A public catalog reference or a staff-confirmed search term could help locate older images. Please keep locations and restricted records private.

## Where to look in an August dive log

The [dive newsletter, pp. 7–8](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=7) describes a Friday in mid-August 2009. It also says *Gauntlet* visited *Paul Palmer* the same weekend. A dated entry for either trip could help find the other. There is no statement that the second visit fell on Sunday.

**Try August 14–16 first, then August 21–23.** The Friday readings are very similar. Sunday is what separates these weekends in two regional buoy records. August 7–9 was calm too. We kept all four full Friday-to-Sunday weekends in the data.

| Weekend | NOAA 44013 Fri / Sat / Sun | NERACOOS A01 Fri / Sat / Sun |
| --- | --- | --- |
| August 7–9 | 0.42 / 0.41 / 0.33 | 0.40 / 0.54 / 0.42 |
| August 14–16 | 0.53 / 0.34 / 0.31 | 0.53 / 0.36 / 0.34 |
| August 21–23 | 0.55 / 0.82 / 1.83 | 0.54 / 0.52 / 1.25 |
| August 28–30 | 0.70 / 1.51 / 1.06 | 0.69 / 1.76 / 1.24 |

These are median significant wave heights in meters, 6 am to before 6 pm Eastern daylight time. We omitted missing and failed quality readings. Of 12 possible hourly readings in each cell, station 44013 has 11 on August 22 and A01 has 10 on August 23. All other daytime cells have 12. [Compare the two stations](https://titaniumshovel.github.io/project-salvage/#film).

We repeated the calculation for 8 am–4 pm, morning, afternoon and full calendar days. Sunday the 16th stays lower than the 23rd in all five windows at both stations. The Friday ordering can reverse. The Saturday morning values for A01 tie at two decimal places. The buoys measured different places from the dive. The comparison can guide a folder search. It cannot establish local conditions, a safe dive window, the boat’s movements or the date the footage was made.

### Reproduce the wave comparison

Use the [hourly extract](../analysis/august-2009.csv) and [Python script](../analysis/dive_dates.py). Run `python3 analysis/dive_dates.py` offline from the repository root. Add `--check-source` to compare the extract against [NOAA’s 2009 archive for 44013](https://www.ndbc.noaa.gov/data/historical/stdmet/44013h2009.txt.gz) and [NERACOOS A01](https://data.neracoos.org/erddap/tabledap/A01_waves.html). We use 44013’s WVHT field and A01’s significant wave heights with original QC 0 and aggregate QC 1. The extract keeps 576 hourly slots including nine blanks across all hours. Each window starts on the hour and excludes its ending hour. The script converts UTC to EDT and rounds medians half up to 0.01 m.

## A filename for the 2016 pilothouse photo

**AI analysis only. No human has verified this reading.** [Page 5 of the 2016 issue of *The Lookout*](https://northernatlanticdive.com/wp-content/uploads/2017/02/The-Lookout-Issue-9-2016.pdf#page=5) identifies the horizontal photograph as the interior of the unidentified trawler’s pilothouse. The published JPEG preserves a lead for anyone who has the original photo collection.

| Field inside that JPEG | Value |
| --- | --- |
| Camera Raw metadata, `crs:RawFileName` | `DSC_2118.NEF` |
| EXIF original and digitized times | June 11, 2016 at 12:03:00 |
| EXIF modification time | June 11, 2016 at 16:47:31 |

Search for the **filename and date together**. If the image matches the one on page 5, check the photographs taken just before and after it for another angle on the doorway, a beam or the back of the helm. A [private note](https://titaniumshovel.github.io/project-salvage/#contact) describing what you see would help. Leave out coordinates and personal details.

Filenames can repeat. The camera clock and time zone are unverified. Both time fields come from one file. We have the published photograph only. Whether the raw file survives, who holds it and what the adjacent images show are open questions. This 2016 image cannot date the 2009 recording or establish the boat’s identity.

To reproduce the reading, download the linked issue and run [this offline check](../analysis/check_photo_source.py) with Python 3.

```sh
python3 analysis/check_photo_source.py The-Lookout-Issue-9-2016.pdf
```

The script checks the PDF and embedded image against their SHA-256 hashes, then reads the filename and times. It examines only the 1,500 × 1,000 photograph in PDF object 63. Page 5 also contains a different photograph.

## Which wreck appears at seven seconds?

**AI analysis only. No human has verified this attribution.** The [green wreck in the 2020 overview](https://www.youtube.com/watch?v=vT9WCp_ru9M&t=6s) appears in a longer NOAA film about **F/V *Patriot***. We have stopped using that shot as a lead for the unidentified trawler. Whether the 2009 Plymouth audience saw the sanctuary edit remains open.

### Check the images yourself

Open the two links in each row. The color changes between edits. Look at the position of the structures and the diver’s movement.

| [2020 overview](https://sanctuaries.noaa.gov/live/2020/whoi.html) | [NOAA Sanctuaries, *Dive Site: F/V Patriot*](https://www.youtube.com/watch?v=rYS1Ug_SwoI) | What to compare |
| --- | --- | --- |
| [00:07](https://sanctuaries.noaa.gov/media/videos/20200813-sbnms-promo.mp4#t=6.8,8.8) | [01:10–01:16](https://www.youtube.com/watch?v=rYS1Ug_SwoI&t=70s) | Framework on the left with a hanging dark shape, a tall encrusted edge, two openings to its right and a squared fitting low on the right. |
| [00:45](https://sanctuaries.noaa.gov/media/videos/20200813-sbnms-promo.mp4#t=44,46.5) | [01:21](https://www.youtube.com/watch?v=rYS1Ug_SwoI&t=81s) | The diver approaches from the left. The light crosses the angled hull and the raised strip below it. |
| [00:48](https://sanctuaries.noaa.gov/media/videos/20200813-sbnms-promo.mp4#t=46.8,50) | [02:37–02:42](https://www.youtube.com/watch?v=rYS1Ug_SwoI&t=157s) | The diver faces left beside four parallel runs. Compare the bends on the left, the light and the marks on the plating. |

The NOAA film credits Matthew Lawrence and Ben Cowie-Haskell for the footage and Matthew Lawrence for the edit. The credits say February 2013. NOAA posted the video on February 14, 2017. Neither date establishes the day of the dive. [NOAA documents *Patriot*](https://stellwagen.noaa.gov/maritime/patriot.html) and the [unidentified trawler](https://stellwagen.noaa.gov/maritime/unidentified-trawler.html) separately. A similar arrangement of pipes on another boat would be weak evidence by itself. We have made no attribution for the sea-star close-up or for the rest of the montage.

### How we checked reuse

The [2019 broadcast archive](https://sanctuaries.noaa.gov/live/2019/whoi.html) supplies two earlier copies of the overview. The same short view follows a map in both 2019 recordings. Sand precedes it in 2020. All three cut to an orange sea star after about 1.87 seconds. The narration describes the sanctuary generally.

| NOAA recording | Wreck shot, approximate elapsed time | Mean frame correlation with the 2020 shot |
| --- | --- | --- |
| [September 17, 2019 memorial](https://sanctuaries.noaa.gov/media/videos/20190917-stellwagen-bank-facebook-live.mp4#t=189,194) | 03:10.0–03:11.9 | 0.9915 |
| [September 19, 2019 program](https://sanctuaries.noaa.gov/media/videos/20190919-stellwagen-live.mp4#t=149,154) | 02:30.2–02:32.1 | 0.9972 |
| [August 2020 promo](https://sanctuaries.noaa.gov/media/videos/20200813-sbnms-promo.mp4#t=5.9,10.5) | 00:06.9–00:08.7 | Reference |

Run [check_edit.py](../analysis/check_edit.py) with Python, NumPy, FFmpeg and internet access. The script samples six seconds from each NOAA file at 30 frames per second. It resizes to 192 × 108 grayscale, measures the middle 152 × 84 pixels and detects cuts separately in each file. Three correlation thresholds gave the same boundaries. All 56 aligned views match closely, and shifting the middle section by 0.3 seconds in either direction reduces the agreement. The preceding ten frames have negative mean correlations with the 2020 sand shot.

**The numbers measure reuse across the three NOAA edits.** The attribution to *Patriot* comes from visual comparison with the longer, titled YouTube film. A correlation is not a probability of identity. If you see a discrepancy, [send the two timestamps](https://titaniumshovel.github.io/project-salvage/#contact).

## Why another angle matters

The [2009 helm image](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue3_2009-5952.pdf#page=8), the [2010 publication](https://northernatlanticdive.com/wp-content/uploads/2016/03/NADE_The_Lookout_Issue4_2010-5951.pdf#page=7) and the [NOAA crop](https://stellwagen.noaa.gov/media/img/20200803-unidentified-trawler-11-600.jpg) depict the same instant. At equal width the NOAA version aligns with the 2010 image after omitting 31 rows above and 30 below. There is no extra depth information in those crops. A [different interior view from 2016](https://northernatlanticdive.com/wp-content/uploads/2017/02/The-Lookout-Issue-9-2016.pdf#page=5) still leaves the base of the helm obscured.

An existing shot of the transom, a structural number, the inside of the wheelhouse doorway or the reverse of the helm would give us a new test. A serial on replaceable equipment also needs an installation record.

If you remember the screening, a **public link, title or timecode** is enough. Please leave out wreck coordinates, fishing marks, private contact information and material you do not have permission to share. No new dive or disturbance is requested.
