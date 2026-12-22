# Tabula roadmap

The builder takes the top unfinished item in **Next up**, one per run. The researcher reorders and adds items based on research and GitHub issues. Each item says why it matters to people using Tabula in sessions.

## Next up

1. **Edit a saved session.** Correct mistakes after a session: counts, trials, notes, ABC entries, setting and date. Mark a session as edited with the date it was last changed (a new optional field), and show "Edited" in the session history, the summary and the printed summary, so a supervisor can see the data were corrected after the session. The RBT Ethics Code asks for accurate documentation and for errors to be corrected openly (standards 2.02 and 3.02; see the research log, 2026-12-21). Keep the recorded session length unchanged, so rates stay tied to the real observation time. Edits save straight away, like taps in a session.
2. **Recent results on the session screen.** Show each target's last three session results (for example "60% · 70% · 80%") on its card during a session, so the RBT sees the trend without leaving the session. Other apps, such as CentralReach, do this. Display only, with no advice.
3. **Mastery criteria and target status.** Each target has a status (baseline, acquisition, mastered, maintenance) and an optional mastery rule, for example "80% or more across 3 consecutive sessions". Show when the rule is met, with the rule next to the result so readers know how strict it was. Never change the status automatically: the supervising BCBA decides.
4. **Latency recording.** A new measure: the time from an instruction (SD) to the start of the response, with a start/stop per trial, graphed as the average latency. Store each trial's latency, not only the average, so per-trial IOA (shorter latency divided by longer) is possible later. TallyFlex and other apps already record latency, and it is in the RBT Test Content Outline.
5. **Progress report for a date range.** One printable page per learner covering a date range: each target's graph and summary. Useful for supervision meetings and reauthorization reports. Keep goal and phase-change lines on every graph: a common complaint about CentralReach is that they disappear in some views.
6. **Blank printable data sheet.** Print a paper data sheet for a learner's targets, as a backup when a device isn't available.
7. **Inter-observer agreement (IOA).** Enter a second observer's data for a session and calculate total count, exact count-per-interval or trial-by-trial IOA.
8. **Reorder targets and learners.** Move the most-used targets to the top of the session screen.
9. **ABC summary.** For a learner and date range, count how often each antecedent, behavior and consequence was recorded in ABC entries. Display only: counts, with no conclusions about function. Other apps, such as TallyFlex, added ABC charts in late 2026 (see the research log, 2026-12-21).

## Resources backlog

Items for `resources/`. The researcher may move one into "Next up" when it is the most useful next step.

- **Preference assessment data sheets:** paired stimulus, multiple stimulus without replacement (MSWO) and free operant, with how to calculate the rank of each item (RBT Test Content Outline task B.1).
- **Permanent product data sheet** (task A.3).
- **Procedural fidelity checklist for DTT:** supervisors check the steps of a teaching trial (task A.8). Research in 2026 links fidelity errors to slower learning (see the research log, 2026-12-07).
- **RBT supervision log:** a printable monthly log of supervision contacts (date, supervisor, minutes, individual or group, face-to-face, observed with a client), so an RBT keeps their own record. The BACB's December 2026 newsletter reminds RBTs that supervision audits check documentation. Check the RBT Handbook for what must be recorded before building it.
- **Graphing guide:** how to draw a line graph by hand, with phase-change lines and labels (task A.4).

## Done

- 2.5.0: Edit targets (name, definition, interval length, task-analysis steps) without losing past data
- 2.4.0: Works offline and installs to the Home Screen: manifest, icons and a service worker for the app and the resources
- 2.3.0: Safe move to the Home Screen on iPhone and iPad: back up in Safari, add to the Home Screen, import there; "Moving from Safari?" note in the Home Screen app
- 2.2.0: Free resources: printable data sheets with PDFs, IOA calculator, measurement and operational definition guides, quick start, English–Spanish glossary
- 2.1.0: Protect saved data from browser clean-up: backup reminder, persistent storage request, Home Screen advice for iPhone and iPad
- 2.0.0: Task analysis, session history and printable summaries, goal and phase-change lines, Spanish interface
- 1.1.0: Interval recording (partial, whole, momentary time sampling)
- 1.0.0: Frequency, duration, DTT, ABC data, graphs, export and backup
