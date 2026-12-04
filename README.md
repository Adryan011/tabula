# Tabula

**Free, open-source ABA session data collection, made by an RBT for RBTs.**

Tabula is a simple tool for collecting Applied Behavior Analysis (ABA) data during sessions. You use it on a tablet, phone or laptop. It runs entirely in your web browser, needs no account and no internet once loaded, and never sends data anywhere.

Most ABA data-collection software is paid and closed-source. Tabula gives Registered Behavior Technicians, behavior analysts, teachers and caregivers a free option they can inspect, adapt and improve.

## Features

- **Frequency recording:** a large tap counter for each behavior, with undo and a live rate per hour.
- **Duration recording:** tap to start and stop timing each episode. Tabula adds up the total time and counts the episodes.
- **Interval recording:** partial interval, whole interval and momentary time sampling (MTS), with an interval length you set for each target. For partial interval you tap when the behavior occurs. For whole interval and MTS, Tabula asks a yes/no question at the end of each interval, and the phone vibrates where supported. Unanswered intervals are left out of the percentage.
- **Discrete trial training (DTT):** record each trial as independent (+), incorrect or no response (−), or prompted. The prompt levels are gestural, verbal, model, partial physical and full physical. Tabula shows the percentage of independent trials as you go.
- **ABC data:** log antecedent, behavior and consequence entries with time stamps. Common options are suggested.
- **Session timer:** pause and resume a session. Each session records its setting (school, home, community, clinic).
- **Session notes:** a field for objective notes.
- **Progress graphs:** a line graph for each target across sessions: rate per hour, minutes, or percentage independent.
- **Export:** a CSV that opens in Excel or Google Sheets, and a full JSON backup you can import again.
- **Works offline** and on any screen size.

## Privacy

Tabula has **no server**. All data stays in the browser's local storage on the device you use. Nothing is uploaded, tracked or shared.

- Identify learners with codes or initials, never full names.
- Clearing your browser data erases Tabula's data, so export a backup regularly.
- Follow your agency's policies, and HIPAA or FERPA where they apply, for storing and moving client data.

## Getting started

1. Download `index.html` (or clone this repository).
2. Open it in any modern browser (Chrome, Safari, Edge or Firefox).
3. Explore the sample learner, then open **Data and privacy** and choose **Clear sample data**.
4. Add your learners (codes only) and their targets, each with an operational definition.
5. Start a session and record.

To use it on a tablet, you can host it for free with GitHub Pages. In the repository, open **Settings → Pages**, publish from the `main` branch, then add the page to your home screen.

## Measures

| Measure | What you record | What's graphed |
|---|---|---|
| Frequency | Each occurrence | Rate per hour |
| Duration | Start and stop of each episode | Total minutes per session |
| Trials (DTT) | +, −, or prompt level per trial | % independent |
| Interval (partial, whole, MTS) | + or − for each interval | % of intervals scored |

## Roadmap

Ideas for future versions, and contributions are welcome:

- Phase-change lines and goal lines on graphs
- Mastery criteria and target status (baseline, acquisition, maintenance)
- Task analysis (chaining) data
- Spanish interface
- Printable session summaries

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Feedback from people who work in ABA is especially valuable.

## Disclaimer

Tabula is a data-recording tool. It does not provide clinical advice, and it does not replace the judgment of a supervising BCBA.

## License

[MIT](LICENSE) © 2026 Adrian Aguilera Garcia
