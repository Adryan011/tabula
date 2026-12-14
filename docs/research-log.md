# Research log

Findings that shape Tabula: the field of Behavior Analysis, data-collection practice, other tools, and what users ask for. Newest first. Every finding names its source, and findings are summarized in our own words.

## 2026-12-14: Sources for the new resources

Sources checked for the data sheets, IOA calculator, guides and glossary published in 2.2.0.

- **RBT Test Content Outline (3rd ed.), in effect since January 1, 2026.** Domain A, Data Collection and Graphing, is 13 of 75 scored questions. Its tasks cover continuous measurement (frequency, duration, latency, interresponse time), discontinuous measurement (partial interval, whole interval, momentary time sampling), permanent product, graphing, observable and measurable descriptions, summarizing data, identifying trends, and the risks of unreliable data and poor procedural fidelity. Source: [BACB, RBT Test Content Outline (3rd ed.)](https://www.bacb.com/wp-content/rbt-outline-3rdEd/). For Tabula: the measurement guide and data sheets follow these tasks. Latency, interresponse time and permanent product are not yet in the app.
- **Standard IOA algorithms.** Reed and Azulay describe the usual single-subject agreement calculations: total count, partial agreement within intervals (mean count-per-interval), exact agreement, trial-by-trial, interval-by-interval, scored-interval, unscored-interval, total duration and mean duration-per-interval. Source: Reed, D. D., & Azulay, R. L. (2011), *Behavior Analysis in Practice*, 4(2), 45–52, [PMC3357100](https://pmc.ncbi.nlm.nih.gov/articles/PMC3357100/). For Tabula: the IOA calculator implements these nine, and the test suite checks each against hand-worked examples. In-app IOA stays on the roadmap.
- **Translating behavioral terms into Spanish.** Virués-Ortega and colleagues set out a method for translating behavior-analytic terms, prefer *conducta* for behavior, and show that usage differs between Spain and Mexico (for example *fiabilidad* and *confiabilidad*). Source: *The Behavior Analyst*, 38(1), 127–135 (2015), [PMC4883497](https://pmc.ncbi.nlm.nih.gov/articles/PMC4883497/). For Tabula: the glossary uses Castilian terms, like the app, and lists the common variants under each term.

## 2026-12-07: Data loss risk on iPhone and iPad, offline use, no new RBT rules

GitHub: no issues, comments or pull requests yet.

**Storage and offline use**

- **Safari can erase Tabula's data after 7 days without a visit.** WebKit's Intelligent Tracking Prevention deletes all script-writable storage for a site, localStorage included, after 7 days of Safari use with no tap, click or typing on that site. Sites added to the Home Screen are exempt. Source: [WebKit, Tracking Prevention in WebKit, "7-Day Cap on All Script-Writeable Storage" and "Home Screen Web Application Domain Exempt From ITP"](https://webkit.org/tracking-prevention/) (page last modified 2023-04-27). For Tabula: an RBT on iPhone or iPad who doesn't open Tabula for a week, for example during a holiday, can lose every learner and session. This is the most serious risk we have found. Tabula should ask for persistent storage, remind people to back up, and suggest adding it to the Home Screen.
- **Safari storage is "best effort" unless the site asks to keep it.** Data can be evicted under storage pressure or after a period without use. A site can request persistent mode with `navigator.storage.persist()`, and WebKit decides partly on whether the site runs as a Home Screen web app. Source: [WebKit blog, "Updates to Storage Policy" (2023-08-10)](https://webkit.org/blog/14403/updates-to-storage-policy/). For Tabula: calling `persist()` costs a few lines, sends nothing anywhere, and becomes more effective once Tabula is installable.
- **iOS caches for web apps are limited and cleared with Safari history.** Service workers and offline use work on iOS, but cached data can be removed when the device is low on space or when the user clears Safari history. Background Sync is not supported. Source: [MagicBell, "PWA iOS Limitations and Safari Support" (updated 2026-03-20)](https://www.magicbell.com/blog/pwa-ios-limitations-safari-support-complete-guide) (vendor blog). For Tabula: the backup reminder stays important even after Tabula works offline.

**Other ABA data-collection apps**

- **Offline recording is now a headline feature.** A comparison of five mobile ABA apps (Raven Health, CentralReach CR Mobile, Hi Rasmus, Motivity, Theralytics) lists offline data collection for most of them. CR Mobile shows the last three graphed results on the target screen during a session. Several also offer IOA, phase changes and comments on data points. Source: [Raven Health, "Top 5 Mobile Friendly ABA Data Collection Software Apps in 2026" (updated 2026-11-10)](https://ravenhealth.com/blog/mobile-data-collection-softwares) (vendor blog). For Tabula: offline use belongs near the top of the roadmap, and showing recent results on each target card is a small, useful addition.
- **No connection at school means late, less accurate notes.** In ABA Matrix's launch post for an offline app, an RBT says school firewalls and poor signal meant waiting until home to enter session data. The post links late entry to missed details. Source: [ABA Matrix, offline data collection app announcement](https://www.abamatrix.com/?p=95095) (vendor post, undated). For Tabula: supports making Tabula load without internet.

**BACB and RBT requirements**

- **No new RBT rules this quarter.** The BACB news page shows no RBT announcement for October–December 2026. The 2026 RBT changes (RBT Test Content Outline, 3rd ed., two-year recertification with 12 PDUs) took effect on January 1, 2026. Supervision stays at 5% of hours a month, with at least two face-to-face contacts. Sources: [BACB News and Updates](https://www.bacb.com/recent-updates/); [BACB, Guidance for Meeting RBT Requirements During the 2026 Transition](https://www.bacb.com/wp-content/Guidance-RBT-Requirements-2026-Transition). For Tabula: nothing to change. The BCBA and BCaBA requirements change on January 1, 2027, which does not affect RBT data collection.

**Research**

- **Procedural fidelity errors slow learning.** In a translational study, consequence errors during teaching delayed learning for 5 of 6 adults. All learned the task at 100% fidelity. Source: Burlison et al. (2026), *Journal of Applied Behavior Analysis*, 59(4), e70084, [doi:10.1002/jaba.70084](https://doi.org/10.1002/jaba.70084). For Tabula: a procedural fidelity checklist for supervisors could be a later feature. Not added to the roadmap yet.
- **Fluency training helped RBTs spot fidelity errors in discrete trial teaching.** Source: Katechis et al. (2026), *Behavioral Interventions*, e70072, [doi:10.1002/bin.70072](https://doi.org/10.1002/bin.70072). For Tabula: same note as above.
- Nothing from September to December 2026 on measurement or data collection was found. The newest listings found were from late August 2026.

## 2026-12-04: Starting point

- **Open-source ABA tools are rare and small.** A GitHub search for ABA data collection found only a handful of projects, each with 0–1 stars. Examples: `pixeldrift/tabi` (RBT data collection screens), `FastJackTurner/Walden3` (a Rust data collection and analysis tool in progress) and `kerryannharry/aba-data-app` (Rails). There is room for a polished, free tool. Source: GitHub repository search, 2026-12-04.
- **Most ABA data-collection apps are paid or tied to practice-management systems**, for example Note ABA, Noteable ABA, Ensora Data Collection and ATrack, all on the App Store. Common features to match: target libraries, prompt levels, automatic graphing, phase changes, and moving targets between baseline, acquisition and maintenance. Source: App Store listings, 2026-12-04.
- **Researchers have built open-source ABA session apps before.** A paper from Italy's national research council (CNR) described a free, open-source tablet app for ABA tutors that collects session data and shows it as graphs. It noted that most such software is proprietary. Source: iris.cnr.it/handle/20.500.14243/251901.
- **Open science in behavior analysis:** Gilroy and Kaplan published a tutorial on using GitHub to make behavior-analytic research transparent and replicable. Tabula's CSV export could support this kind of sharing. Source: scholars.uky.edu, "Furthering Open Science in Behavior Analysis: An Introduction and Tutorial for Using GitHub in Research".
