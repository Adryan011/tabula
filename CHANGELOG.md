# Changelog

All notable changes to Tabula are listed here.

## 2.6.0 (2026-12-24)

### Added
- **Edit a saved session.** Open a session from **Session history** and tap **Edit session** to correct mistakes: the date, setting, frequency counts, durations and episodes, each trial (change, add or remove the last one), interval results, task-analysis step scores, ABC entries and notes. Changes save as you make them, like taps in a session.
- An edited session shows **Edited** in the session history, and its summary (on screen and printed) says the data were changed after the session and on which date. This follows the RBT Ethics Code's call for accurate documentation and open correction of errors (standards 2.02 and 3.02).
- The CSV export has a new last column, `edited`, with the date of the last change.

### Notes
- The recorded session length can't be edited, so rates per hour stay tied to the real observation time.
- New optional field: a saved session stores `edited` (the date of the last change) once it has been edited. Sessions without it load as before. Opening the editor and closing it without changes doesn't mark a session as edited.
- Intervals and task-analysis runs can be rescored but not added, because they belong to the time actually observed.

## 2.5.0 (2026-12-19)

### Added
- **Edit targets.** In **Learners and targets**, each target has an **Edit** button. You can change its name, operational definition, interval length (interval targets) and steps (task analysis). The target keeps its past sessions, graph, goal line and phase changes.
- Past sessions keep the interval length and task-analysis steps they were recorded with. Their summaries and % independent don't change when a target is edited later.
- A learner's targets can't be edited while that learner has a session running.

### Notes
- New optional fields: a saved session stores each interval target's length (`iv.<target>.len`) and each task analysis's steps (`taSteps`). Sessions saved before 2.5.0 get these fields the first time their target's length or steps are edited. Older data loads as before.
- The measure and the interval type can't be changed, because that would change what past data means.

## 2.4.0 (2026-12-18)

### Added
- **Works offline.** After Tabula has been opened once, the app and the free resources (data sheets and their PDFs, IOA calculator, guides, glossary) open without internet. A small service worker (`sw.js`) keeps a copy of Tabula's own files and the font on the device. It downloads nothing else and sends nothing anywhere.
- **Installable app.** A web app manifest and icons, so adding Tabula to the Home Screen gives it its own icon and opens it full screen.
- The Data and privacy tab says Tabula works without internet after it has been opened once.

### Notes
- Pages always come from the network first, so fixes reach people straight away. The saved copy is used offline, or when the network takes more than 4 seconds.
- Each release has its own cache name, and older copies are deleted. Tabula Kids (`library/`) keeps its own service worker and is not affected.
- A downloaded `index.html` opened as a file still works as before, without a service worker. The saved data format (`tabula.v1`) is unchanged.

## 2.3.0 (2026-12-17)

### Added
- **Safe move to the Home Screen on iPhone and iPad.** Tabula opened from the Home Screen has its own storage, separate from Safari, and starts without your data. The Home Screen advice under **Data and privacy** now gives three steps: download a backup in Safari, add Tabula to the Home Screen, then import the backup there.
- When Tabula runs from the Home Screen and has only sample data or no data, the Session tab shows **Moving from Safari?** with a button to the import section. **Not now** hides it.

### Changed
- The Home Screen advice is hidden when Tabula already runs from the Home Screen (`navigator.standalone` or `display-mode: standalone`).
- The quick start mentions the new note.

### Notes
- "Not now" is remembered in the `tabula.backup` key. The saved data format (`tabula.v1`) is unchanged.

## 2.2.0 (2026-12-14)

### Added
- **Free resources for RBTs** at `/resources/`, in English and Castilian Spanish:
  - Seven printable data sheets (frequency, duration, latency, DTT, interval and momentary time sampling, ABC, task analysis). You can fill them in on screen or print them blank, and each has a one-page PDF in both languages, built by `resources/build_pdfs.py`.
  - An IOA calculator covering nine standard methods, with each formula worked through.
  - Guides to choosing a measurement method and writing operational definitions, a quick start, and an English–Spanish glossary of about 70 terms.
- The Data and privacy tab links to the resources.
- The test suite checks the resources: both languages, phone layout, links, PDFs, privacy, and every IOA formula against hand-worked answers.

## 2.1.0 (2026-12-10)

### Added
- Backup reminder: when you have recorded real sessions and haven't downloaded or copied a backup in the last 7 days, the Session tab shows a short reminder with a **Back up now** button. **Remind me tomorrow** hides it for a day. It never shows for sample data or during a live session.
- The Export section shows the date of your last backup on this device.
- Tabula asks the browser to keep its storage (`navigator.storage.persist()`) once you have real data, so the browser is less likely to clear it. Nothing is sent anywhere, and browsers without this feature work as before.
- "Where your data lives" explains that on iPhone and iPad, adding Tabula to the Home Screen stops Safari from erasing its data after 7 days without a visit.

### Notes
- The backup date is stored in its own key (`tabula.backup`). The saved data format (`tabula.v1`) is unchanged.

## 2.0.0 (2026-12-04)

### Added
- Task analysis (chaining) targets: score each step with its prompt level, record several runs per session, and graph the % of steps independent.
- Session history: open any past session to see a summary of every target, the ABC data and the notes.
- Printable session summaries (print or save as PDF), and deleting a saved session.
- Goal lines and phase-change lines on progress graphs. The data path breaks at each phase change.
- Spanish (Castilian) interface, with a language switch in the top bar. Spanish-speaking browsers start in Spanish.
- Filter the session history by learner.

### Changed
- Frequency and duration targets record 0 for a session when the behavior does not occur, so those sessions appear on the graph.
- Tapping a target card updates only that card, so text typed in the ABC fields is kept.
- Correct singular wording, such as "1 episode" and "1 trial".

## 1.1.0 (2026-12-04)

### Added
- Interval recording: partial interval, whole interval and momentary time sampling, with a configurable interval length.

## 1.0.0 (2026-12-04)

### Added
- First release: frequency, duration and discrete trial (DTT) recording, ABC data, session timer and notes, progress graphs, CSV and JSON export, and backup import.
