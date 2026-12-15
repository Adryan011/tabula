# Tabula roadmap

The builder takes the top unfinished item in **Next up**, one per run. The researcher reorders and adds items based on research and GitHub issues. Each item says why it matters to people using Tabula in sessions.

## Next up

1. **Safe move to the Home Screen on iPhone and iPad.** On iPhone and iPad, Tabula opened from the Home Screen has its own storage, separate from Safari, and nothing is copied over (research log, 2026-12-14). The advice added in 2.1.0 and the quick start tell people to add Tabula to the Home Screen but not to bring their data. An RBT with sessions in Safari then sees sample data or an empty app, and the real data left in Safari can still be erased after 7 days. Change the advice to three steps: download a backup in Safari, add Tabula to the Home Screen, then open it there and import the backup. Hide that advice when Tabula is already running from the Home Screen (`navigator.standalone` or `matchMedia('(display-mode: standalone)')`). When it runs from the Home Screen with no real data yet, show a short note ("Moving from Safari? Import your backup here") with a button to the import section. No change to the data format. Every new string needs Spanish, and `resources/quick-start.html` needs the same step in both languages.
2. **Works fully offline (installable app).** Add a web app manifest and a service worker that cache the page and font, so Tabula opens with no internet. This matters in schools and homes with poor signal, and other ABA apps now treat offline use as standard. Installing it to the Home Screen also exempts it from Safari's 7-day deletion. Keep it inside the single-file approach where possible. A small `manifest.json`, `sw.js` and icon next to `index.html` are acceptable. The service worker should also cache `resources/`, so the data sheets and calculator work offline. It must not take over `library/` (Tabula Kids), which has its own service worker. Fetch `index.html` from the network first and fall back to the cache, so fixes still reach people, and use a versioned cache name that deletes old caches. iOS ignores `background_color` and maskable icons and uses PNG icons. An `apple-touch-icon` link overrides the manifest's icons (research log, 2026-12-14).
3. **Edit targets.** Change a target's name, operational definition, interval length or task-analysis steps without deleting it, which today loses its link to past data. Changing steps must not break the scoring of past sessions.
4. **Edit a saved session.** Correct mistakes after a session: counts, trials, notes, ABC entries, setting and date.
5. **Recent results on the session screen.** Show each target's last three session results (for example "60% · 70% · 80%") on its card during a session, so the RBT sees the trend without leaving the session. Other apps, such as CentralReach, do this. Display only, with no advice.
6. **Mastery criteria and target status.** Each target has a status (baseline, acquisition, mastered, maintenance) and an optional mastery rule, for example "80% or more across 3 consecutive sessions". Show when the rule is met. Never change the status automatically: the supervising BCBA decides.
7. **Latency recording.** A new measure: the time from an instruction (SD) to the start of the response, with a start/stop per trial, graphed as the average latency. Store each trial's latency, not only the average, so per-trial IOA (shorter latency divided by longer) is possible later. TallyFlex and other apps already record latency, and it is in the RBT Test Content Outline.
8. **Progress report for a date range.** One printable page per learner covering a date range: each target's graph and summary. Useful for supervision meetings and reauthorization reports. Keep goal and phase-change lines on every graph: a common complaint about CentralReach is that they disappear in some views.
9. **Blank printable data sheet.** Print a paper data sheet for a learner's targets, as a backup when a device isn't available.
10. **Inter-observer agreement (IOA).** Enter a second observer's data for a session and calculate total count, exact count-per-interval or trial-by-trial IOA.
11. **Reorder targets and learners.** Move the most-used targets to the top of the session screen.

## Resources backlog

Items for `resources/`. The researcher may move one into "Next up" when it is the most useful next step.

- **Preference assessment data sheets:** paired stimulus, multiple stimulus without replacement (MSWO) and free operant, with how to calculate the rank of each item (RBT Test Content Outline task B.1).
- **Permanent product data sheet** (task A.3).
- **Procedural fidelity checklist for DTT:** supervisors check the steps of a teaching trial (task A.8). Research in 2026 links fidelity errors to slower learning (see the research log, 2026-12-07).
- **RBT supervision log:** a printable monthly log of supervision contacts (date, supervisor, minutes, individual or group, face-to-face, observed with a client), so an RBT keeps their own record. The BACB's December 2026 newsletter reminds RBTs that supervision audits check documentation. Check the RBT Handbook for what must be recorded before building it.
- **Graphing guide:** how to draw a line graph by hand, with phase-change lines and labels (task A.4).

## Done

- 2.2.0: Free resources: printable data sheets with PDFs, IOA calculator, measurement and operational definition guides, quick start, English–Spanish glossary
- 2.1.0: Protect saved data from browser clean-up: backup reminder, persistent storage request, Home Screen advice for iPhone and iPad
- 2.0.0: Task analysis, session history and printable summaries, goal and phase-change lines, Spanish interface
- 1.1.0: Interval recording (partial, whole, momentary time sampling)
- 1.0.0: Frequency, duration, DTT, ABC data, graphs, export and backup
