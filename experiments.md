# Experiments

Each experiment states a hypothesis and the measured result. New experiments are appended by the pipeline or by hand in `data/db.json`.

| Date | Experiment | Hypothesis | Result | Status |
| --- | --- | --- | --- | --- |
| 2026-12-24 | Pilot: LinkedIn guest sweep plus ATS watch | LinkedIn guest search with the query registry and direct ATS watchlists can verify live Irish entry-level technology roles end to end. | 15 LinkedIn cards across 3 queries produced 7 new verified jobs, 4 duplicates and 4 rejections. ATS watch of Stripe, Dun & Bradstreet, Pinterest and MongoDB produced 10 candidates: 6 new verified, 3 duplicates and 1 rejection. Across 27 candidates: 14 verified unique jobs, 7 strong alerts, 5 unique false positives and 8 duplicates. 5 of 14 jobs still need an original employer URL because the employer board is not in the verified ATS registry yet. | done |
| 2026-12-24 | Pilot: aggregator to original resolution | Requisition IDs and known ATS boards can turn aggregator cards into the original employer posting. | Dun & Bradstreet LinkedIn card (Graduate Software Engineer) resolved to the Lever original (Associate Software Engineer, R-20349) by requisition ID. A direct Lever submission then deduplicated to the same job. Stripe and Pinterest LinkedIn cards resolved to Greenhouse originals by company board title and job ID. Qualcomm, eBay, Demonware, Analog Devices and Canonical cards stayed on LinkedIn because their boards are not registered yet. | done |
| 2026-12-24 | Pilot: freshness and filters | Reading the description catches false positives that board labels miss. | Rejected 5 unique candidates: a Stripe Software Engineer New Grad in San Francisco (location), Morgan McKinley Java Analyst Developer and JPMorgan Chase Software Engineer II (experience too senior), MongoDB Legal Intern (non-tech), and an EngRadar repost of an Arista Networks graduate role (scraped job radar, not the employer). Fresh 23 December 2026 postings included Qualcomm Cork, eBay Dublin, Demonware Dublin, Analog Devices, Canonical, plus three Dun & Bradstreet roles posted 18 December. | done |
| 2026-12-24 | Pilot: blocked platforms | IrishJobs.ie and Jobs.ie can be automated from the server. | Blocked. IrishJobs.ie returned HTTP 403 and Jobs.ie returned a JavaScript shell. Both stay in the source registry for manual discovery and original-URL submission only. | done |
| 2026-12-24 | Resolve five LinkedIn-only roles to original employer or ATS pages | Original employer pages can replace LinkedIn links for the five gaps left after the pilot. | Resolved all five. Canonical to Greenhouse (globally remote, Ireland eligible), eBay to jobs.ebayinc.com (date unknown), Qualcomm to careers.qualcomm.com (posted June 2026, structured closing date passed though page shows Apply Now), Demonware to Activision Workday (API verified), Analog Devices to Workday (Limerick, Cork, Dublin). | done |

## Standing experiments

- Compare LinkedIn guest search with direct ATS watchlists for new-job discovery speed and precision.
- Test whether aggregator cards resolve to the original ATS posting through requisition IDs.
- Test Workday employers for graduate roles without hitting rate limits.
- Test whether 2 hour windows find enough new jobs or whether 12 hours is the better default for low-volume queries.
- Test IrishJobs.ie and Jobs.ie manual submissions for parser success.
