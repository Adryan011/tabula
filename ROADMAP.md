# Tabula roadmap

The builder takes the top unfinished item in **Next up**, one per run. The researcher reorders and adds items based on research and GitHub issues. Each item says why it matters to people using Tabula in sessions.

## Next up

1. **Protect saved data from browser clean-up.** Safari on iPhone and iPad deletes a site's localStorage after 7 days without a visit, unless the site is on the Home Screen (see the research log, 2026-12-07). Three small parts, with nothing sent anywhere:
   - On start, call `navigator.storage.persist()` when the browser supports it. Do nothing if it is missing or refused.
   - Remember when the last backup was downloaded or copied, in a separate key such as `tabula.backup` so the stored state format does not change. When there are real (non-sample) sessions and no backup in the last 7 days, show a short, dismissible reminder on the home screen with a button that opens the backup.
   - In "Where your data lives", add one sentence: on iPhone and iPad, add Tabula to the Home Screen so Safari doesn't erase it.
   Test: the reminder appears with old or missing backup dates, disappears after a backup, never shows for sample data, and the page still loads when `navigator.storage` is missing.
2. **Works fully offline (installable app).** Add a web app manifest and a service worker that cache the page and font, so Tabula opens with no internet. This matters in schools and homes with poor signal, and other ABA apps now treat offline use as standard. Installing it to the Home Screen also exempts it from Safari's 7-day deletion. Keep it inside the single-file approach where possible. A small `manifest.json`, `sw.js` and icon next to `index.html` are acceptable.
3. **Edit targets.** Change a target's name, operational definition, interval length or task-analysis steps without deleting it, which today loses its link to past data. Changing steps must not break the scoring of past sessions.
4. **Edit a saved session.** Correct mistakes after a session: counts, trials, notes, ABC entries, setting and date.
5. **Recent results on the session screen.** Show each target's last three session results (for example "60% · 70% · 80%") on its card during a session, so the RBT sees the trend without leaving the session. Other apps, such as CentralReach, do this. Display only, with no advice.
6. **Mastery criteria and target status.** Each target has a status (baseline, acquisition, mastered, maintenance) and an optional mastery rule, for example "80% or more across 3 consecutive sessions". Show when the rule is met. Never change the status automatically: the supervising BCBA decides.
7. **Latency recording.** A new measure: the time from an instruction (SD) to the start of the response, with a start/stop per trial, graphed as the average latency.
8. **Progress report for a date range.** One printable page per learner covering a date range: each target's graph and summary. Useful for supervision meetings and reauthorization reports.
9. **Blank printable data sheet.** Print a paper data sheet for a learner's targets, as a backup when a device isn't available.
10. **Inter-observer agreement (IOA).** Enter a second observer's data for a session and calculate total count, exact count-per-interval or trial-by-trial IOA.
11. **Reorder targets and learners.** Move the most-used targets to the top of the session screen.

## Done

- 2.0.0: Task analysis, session history and printable summaries, goal and phase-change lines, Spanish interface
- 1.1.0: Interval recording (partial, whole, momentary time sampling)
- 1.0.0: Frequency, duration, DTT, ABC data, graphs, export and backup
