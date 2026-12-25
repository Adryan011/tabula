# Tabula

**Free, open-source ABA session data collection, made by an RBT for RBTs.**

**Use it now: [adryan011.github.io/tabula](https://adryan011.github.io/tabula/)**. It works in English and Spanish (Castilian).

Tabula is a simple tool for collecting Applied Behavior Analysis (ABA) data during sessions. You use it on a tablet, phone or laptop. It runs entirely in your web browser, needs no account and no internet once loaded, and never sends data anywhere.

Most ABA data-collection software is paid and closed-source. Tabula gives Registered Behavior Technicians, behavior analysts, teachers and caregivers a free option they can inspect, adapt and improve.

![A live session in Tabula: frequency counter, duration timer, trial buttons and a task analysis](docs/screenshots/session.png)

## Free resources for RBTs

**[adryan011.github.io/tabula/resources](https://adryan011.github.io/tabula/resources/)**, in English and Spanish:

- **[Printable data sheets](https://adryan011.github.io/tabula/resources/sheets.html):** frequency, duration, latency, discrete trials (DTT), interval and momentary time sampling, ABC data, and task analysis. Fill them in on screen or print them blank. Every sheet is also a one-page PDF in each language ([resources/pdf](resources/pdf)).
- **[IOA calculator](https://adryan011.github.io/tabula/resources/ioa.html):** interobserver agreement by total count, mean and exact count-per-interval, trial-by-trial, total duration, mean duration-per-occurrence, and interval-by-interval, scored-interval and unscored-interval. Each formula is shown step by step.
- **Guides:** [choosing a measurement method](https://adryan011.github.io/tabula/resources/measurement.html) (mapped to the RBT Test Content Outline, 3rd ed.), [writing operational definitions](https://adryan011.github.io/tabula/resources/definitions.html), and a [Tabula quick start](https://adryan011.github.io/tabula/resources/quick-start.html).
- **[English–Spanish ABA glossary](https://adryan011.github.io/tabula/resources/glossary.html):** about 70 terms with the Spanish used in Spain, common Latin American variants, and short meanings.

## Features

### Measurement
- **Frequency:** a large tap counter for each behavior, with undo and a live rate per hour. A behavior that never occurs is recorded as 0, not left blank.
- **Duration:** tap to start and stop timing each episode. Tabula adds up the total time and counts the episodes.
- **Discrete trial training (DTT):** record each trial as independent (+), incorrect or no response (−), or prompted. The prompt levels are gestural (G), verbal (V), model (M), partial physical (PP) and full physical (FP). The percentage of independent trials updates as you go.
- **Interval recording:** partial interval, whole interval and momentary time sampling (MTS), with an interval length you set for each target. For partial interval you tap when the behavior occurs. For whole interval and MTS, Tabula asks a yes/no question at the end of each interval, and the phone vibrates where supported. Unanswered intervals are left out of the percentage.
- **Task analysis (chaining):** list the steps of a skill, such as handwashing, and score each step with its prompt level. Record several runs in a session and see the percentage of steps done independently.
- **ABC data:** log antecedent, behavior and consequence entries with time stamps. Common options are suggested.

### Sessions and reports
- **Session timer:** pause and resume a session. Each session records its setting (school, home, community, clinic) and objective session notes.
- **Edit targets:** change a target's name, operational definition, interval length or task-analysis steps without losing its past data. Past sessions keep the interval length and steps they were recorded with.
- **Session history:** open any past session to see a summary of every target, the ABC data and the notes.
- **Edit a saved session:** correct the date, setting, counts, durations, trials, interval and step scores, ABC entries and notes after a session. Edited sessions are marked "Edited" with the date in the history and on the summary, and the recorded session length never changes.
- **Printable summaries:** print a session summary or save it as a PDF from the browser.

### Graphs
- **Progress graphs:** a line graph for each target across sessions: rate per hour, minutes, % independent, % of intervals or % of steps independent.
- **Goal lines:** set a goal for a target, and it is drawn as a dashed line.
- **Phase-change lines:** mark the date an intervention changed, for example when prompt fading began. Tabula draws a vertical line there and breaks the data path, following the usual conventions for single-subject graphs.

![A progress graph with a goal line and a phase-change line](docs/screenshots/graphs.png)

### Everything else
- **English and Spanish (Castilian):** switch at any time with the button in the top bar. Your choice is remembered.
- **Export:** a CSV that opens in Excel or Google Sheets, and a full JSON backup you can import again.
- **Backup reminder:** if you have recorded sessions and haven't backed up for 7 days, the Session tab reminds you, and Tabula asks the browser to keep its data.
- **Moving to the Home Screen:** on iPhone and iPad, Tabula explains how to bring your data from Safari to the Home Screen app, and the Home Screen app offers to import your backup.
- **Works offline:** after you open Tabula once, the app and the free resources open without internet, for example in a school with no signal.
- **Installable:** add it to the Home Screen and it opens full screen with its own icon.
- Works on any screen size.

<p>
<img src="docs/screenshots/report.png" alt="A printable session summary" width="62%">
<img src="docs/screenshots/phone-spanish.png" alt="Tabula on a phone, in Spanish" width="30%">
</p>

## Privacy

Tabula has **no server**. All data stays in the browser's local storage on the device you use. Nothing is uploaded, tracked or shared.

- Identify learners with codes or initials, never full names.
- Clearing your browser data erases Tabula's data, so export a backup regularly. Tabula reminds you when your last backup is more than a week old.
- On iPhone and iPad, add Tabula to the Home Screen. Safari can otherwise erase a website's saved data after 7 days without a visit. The Home Screen app has its own storage, separate from Safari, so download a backup in Safari first and import it in the Home Screen app. Tabula shows these steps under **Data and privacy**, and the Home Screen app offers to import a backup while it has no data of its own.
- For offline use, a service worker (`sw.js`) keeps a copy of Tabula's own files on the device. It downloads only those files and sends nothing.
- Follow your agency's policies, and HIPAA or FERPA where they apply, for storing and moving client data.

## Getting started

1. Open **[adryan011.github.io/tabula](https://adryan011.github.io/tabula/)**. On a tablet or phone, choose **Add to Home Screen** so it opens like an app. On iPhone and iPad, if you already recorded sessions in Safari, download a backup there first and import it in the Home Screen app.
2. Explore the sample learner, then open **Data and privacy** and choose **Clear sample data**.
3. Add your learners (codes only) and their targets, each with an operational definition.
4. Start a session and record.

To run it without the internet, download `index.html` and open it in any modern browser (Chrome, Safari, Edge or Firefox).

## Measures at a glance

| Measure | What you record | What's graphed |
|---|---|---|
| Frequency | Each occurrence | Rate per hour |
| Duration | Start and stop of each episode | Total minutes per session |
| Trials (DTT) | +, −, or prompt level per trial | % independent |
| Interval (partial, whole, MTS) | + or − for each interval | % of intervals scored |
| Task analysis | Prompt level for each step, per run | % of steps independent |

## Tabula Kids

**[Tabula Kids](library/)** is a sister project in the `library` folder: free learning games for young children, designed to work for autistic learners. It has a pre-K level and a second-grade level with a picture schedule, tokens, a break button and a calm look. Everything is read aloud, and nothing leaves the device. Both levels are also in Latin American Spanish at [adryan011.github.io/tabula/library/es](https://adryan011.github.io/tabula/library/es/). Play it at **[tabula-kids.vercel.app](https://tabula-kids.vercel.app)** or **[adryan011.github.io/tabula/library](https://adryan011.github.io/tabula/library/)**, and see the [build guide](library/docs/BUILD-YOUR-OWN.md) to make one for your own child or classroom. It is separate from the Tabula app and does not touch its data.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for what's coming next, and [docs/research-log.md](docs/research-log.md) for the research behind it. Contributions are welcome.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [changelog](CHANGELOG.md). Feedback from people who work in ABA is especially valuable. [Open an issue](https://github.com/Adryan011/tabula/issues/new/choose) to report a problem or suggest a feature.

## Disclaimer

Tabula is a data-recording tool. It does not provide clinical advice, and it does not replace the judgment of a supervising BCBA.

## License

[MIT](LICENSE) © 2026 Adrian Aguilera Garcia
