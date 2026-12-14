# Build Your Own: A Learning Library for an Autistic Child

Use this guide to plan and build a learning library for one child, starting from Tabula Kids. It is written for a 7-year-old, but the steps work for other ages. Fill in the intake in section 2 first. Then build in the phases listed at the end, on your own or with an AI assistant: paste this file into the chat and use the prompt in section 12.

It is based on what already exists in Tabula Kids and on teaching practices commonly used with autistic children: visual supports, prompting, reinforcement, task analysis, social narratives, time delay and technology-aided instruction. All of these appear in the NCAEP 2020 review of evidence-based practices for autism.

---

## 1. What already exists (Tabula Kids)

Tabula Kids has these parts. Keep what works for your child and adapt the rest.

| Part | What it is | Keep for the new child? |
|---|---|---|
| Little Learners (pre-K) | One web page. Shelves of "books"; each book opens a touch game. Read-aloud voice, stars, a break button, a calm look and a grown-ups page with settings. About 110 activities. | Yes, for younger learners. For older ones, restructure it around a visual schedule (section 5). |
| Second Grade | One web page built around a picture schedule, first-then strip, tokens and a reward choice, with prompt levels, time delay, mastery rules, progress data and a teaching guide. | Yes. This is the closest starting point for a 7-year-old. |
| Mascots | Bea the Bunny, Luna the Unicorn, Pip the Panda, Poppy the Penguin. Hand-drawn SVG, thick navy outline (#262049), flat fills, pink cheeks. | Optional. Use one guide, or build around the child's special interest. |
| Printables | Worksheets on the Little Learners Printables shelf, printed from the browser. | Yes. Re-level the content and add visual supports (section 8). |
| Sticker scenes | 13 scenes (farm, forest, doll house, ocean, town, space, dinosaurs, zoo, castle, four seasons) with 12 stickers each, in Little Learners. A dinosaur and animal scene maker in Second Grade. | Yes. Use as a reinforcer and for play, language and social skills. |

---

## 2. Intake: fill this in before building

Everything in the build depends on these answers. Leave a line blank if unknown and use the default shown.

| Question | Answer | Default if blank |
|---|---|---|
| First name to show on screen (first name only) | | "Friend" |
| How the child communicates (spoken words, short phrases, AAC device, picture cards, sign) | | Short phrases; every choice also shown as a picture |
| Reading level (pre-reader, letters, CVC words, short sentences, early reader) | | CVC words and short sentences |
| Math level (counting to 10, to 20, to 100, adding, subtracting) | | Counting to 100; adding and subtracting within 10 |
| Special interests (trains, dinosaurs, a show, planets, letters, numbers…) | | Use the four mascots |
| Favorite reinforcers (activities, sounds, characters, praise style) | | Sticker scenes, a mascot dance, stars |
| Sounds to avoid (loud, sudden, buzzers, certain voices) | | No buzzer for wrong answers; sound starts quiet |
| Visual sensitivities (bright colors, motion, flashing, busy screens) | | Calm palette; motion off; no confetti |
| Things that are hard (waiting, transitions, being wrong, changes) | | Transitions and errors: use first-then and errorless mode |
| Current targets from the child's plan (if a BCBA or teacher shares them) | | Use the skill list in section 7 |
| Device (iPad, Android tablet, laptop) and who sits with the child | | iPad, with a caregiver nearby |
| Language (English, Spanish, both) | | English |

---

## 3. Privacy and safety

- **First name only.** Do not put a last name, school, diagnosis or photos on the page. Anyone with a shared link can open the page.
- **If the child is an ABA client:** get caregiver consent, check targets and teaching procedures with the supervising BCBA, and keep it consistent with the treatment plan. Do not enter any client information that would count as protected health information. The app supports therapy; it does not replace it.
- **Data stays on the device.** Progress data is saved in the tablet's browser only (localStorage). Nothing is sent anywhere. Say this on the grown-ups page.

---

## 4. Design principles

1. **Predictable every time.** Same layout on every screen: Home button top-left, the instruction at the top, the task in the middle, the guide character bottom-left. The same words for the same instruction every time ("Touch the…", "Find the…", "Put in order").
2. **One thing at a time.** One task on screen, no side panels, no decorations that move. White space is good.
3. **Literal, short, positive language.** "Touch the dog." not "Can you find the doggy for me?" No idioms or sarcasm. Say what to do, not what not to do.
4. **First-then, always visible.** "First 3 games, then sticker scene." Show it as pictures at the top of every game.
5. **Errors are calm.** No buzzer, red X, shaking or "Wrong!". A wrong tap gets a soft neutral sound (or none), then the correct answer is shown and the trial is repeated (error correction).
6. **No time pressure.** No timers on answers, no speed scoring, no countdowns unless a grown-up turns on a visual timer for transitions.
7. **Sensory control.** A Calm Mode switch (on by default): muted colors, no motion, no confetti, softer sounds. Separate volume for voice and sounds.
8. **Big targets.** Buttons at least 64 px, at least 12 px apart, no drag needed for core learning (drag only in play activities).
9. **Choice and control.** The child picks the reward and, when possible, the order of tasks.
10. **Special interests are the theme, not a prize only.** If the child loves trains, count train cars, put train cars in ABC order, and make the token board a train.

---

## 5. Structure of the app

### Home screen = visual schedule
- **"My work today":** 3 to 5 picture cards in a row (set by a grown-up or chosen automatically). Each card is a game. Finished cards get a check mark and slide to a "Done" box.
- **First-then strip** above the schedule: "First [game], then [reward]."
- **Token board:** 5 token spaces in the child's interest theme. One token per finished game (or per set of correct trials, adjustable). Full board leads to the reward choice screen.
- **Reward choice board:** 3 to 4 picture choices (sticker scene, mascot dance, music, free drawing, a favorite game). A 2- or 3-minute visual timer runs during the reward, with a 1-minute "almost done" warning.
- **"I need a break" button** always visible (picture of a calm place). It opens the calm-down screen and pauses the schedule without losing tokens.
- **Free library:** the full shelves (like the Little Learners shelves) behind a "More games" button, for free play or for grown-ups to pick from.

### Calm-down screen
Breathing guide (a slowly growing and shrinking circle with "breathe in, breathe out"), "Squeeze and let go" hands picture, a choice of calming sound (or silence), and an "I'm ready" button. No tasks here.

### For grown-ups (locked)
Locked by a simple hold-to-open button (hold for 3 seconds) so the child does not wander in. Contains settings, data and the schedule builder (section 6).

---

## 6. Teaching mechanics (built into every game)

| Feature | How it works | Grown-up setting |
|---|---|---|
| **Field size** | Number of answer choices | 2, 3 or 4 (default 3) |
| **Prompt level** | Errorless: the right answer glows and the others are faded. Partial: one wrong choice removed. Independent: no help. | Errorless, Partial, Independent, or Auto |
| **Auto prompt fading** | Moves to less help after 3 correct in a row; back to more help after 2 errors in a row. | On or off |
| **Time delay** | Before the hint appears: 0 s (errorless), then 2 s, then 4 s. | Off, constant 3 s, or progressive |
| **Error correction** | After a wrong tap: show the correct answer, say it, then repeat the same trial at more help. Counted as prompted, not wrong. | Always on |
| **Trials per game** | Short sets so they finish before boredom. | 5, 8 or 10 (default 5) |
| **Reinforcement** | Praise after every correct answer at first (voice says the specific skill: "Yes, that is 7!"), then thin to every few answers. Tokens per game. | Every answer, every 2, every 3 |
| **Mastery** | Skill marked mastered at 80% independent across 3 sessions (adjustable). Mastered skills come back for review now and then. | Percent and number of sessions |
| **Generalization** | Each target appears with different pictures, colors and positions so the child does not learn just one picture. | On by default |

### Data for grown-ups
- Per skill: date, trials, independent, prompted, incorrect, prompt level used, percent independent.
- A simple chart of percent independent per session.
- Session log: start time, games done, breaks taken, reward chosen.
- Copy data as text (for notes), and "Clear data". No uploads.

---

## 7. Learning content for age 7

Pick levels from the intake. Each skill should have 3 levels like the number shelves in Little Learners.

### Reading and language
- Letter sounds (not only names); beginning, middle and ending sounds.
- CVC word reading (cat, sun, pig) with picture matching; word families.
- Sight words: Dolch pre-primer, primer and first-grade lists, a few at a time.
- Reading short sentences and matching them to pictures.
- WH questions after a 3-picture story: who, what, where.
- Following one-step and two-step directions ("Touch the red ball, then the star").
- Categories and "which one doesn't belong"; same and different.
- Vocabulary for feelings, places, community helpers, body parts.

### Math
- Counting to 100 (by 1s, 10s, 5s), number recognition to 100, before/after/between.
- Adding and subtracting within 10, then within 20, with pictures, then ten frames, then numbers only.
- Number stories read aloud (word problems) with the child's interest theme.
- Comparing (more, less, equal); ordering 3 numbers.
- Place value with tens and ones blocks.
- Telling time to the hour and half hour; days of the week; months.
- Coins: name and value of penny, nickel, dime, quarter.
- Measurement: longer, shorter, heavier; measuring with blocks.
- Patterns: AB, ABB, ABC, growing patterns.

### Daily living and executive function
- Routine sequencing: morning, bedtime, handwashing, toothbrushing (task analysis, 4 to 8 steps with pictures).
- First-then and schedule practice games (put the day's cards in order).
- Waiting practice with a visual timer (short waits, then reward).
- Safety signs and people: stop sign, crosswalk, exit, "who can help me" (police, teacher, parent).

### Social and emotional
- Emotion identification from faces (photos or drawings), then from situations ("Her ice cream fell. How does she feel?").
- "What can I do?" coping choices for each feeling (deep breaths, ask for a break, squeeze a pillow, ask for help).
- Social stories with the guide character, read aloud page by page: taking turns, losing a game, a new teacher, a haircut, a doctor visit, a fire drill. Grown-ups can edit the text and pictures.
- Conversation turns: greeting, answering "How are you?", asking a friend to play.
- Perspective: "What does Pip see?" picture tasks.

### Fine motor and play
- Tracing letters and numbers with start dots and arrows (finger on screen).
- Sticker Scenes (from the existing books) as both reward and language practice: a grown-up asks "Put the cow next to the barn" to practice prepositions and following directions.

---

## 8. Printables for age 7

| Pack | Contents |
|---|---|
| **Visual supports kit** | Visual schedule strip with 40 picture cards (school, therapy, bath, park, snack…), first-then board, 5-token board in the interest theme, "break" card, "help" card, "all done" card, waiting card, emotions chart, calm-down choice board. Print, laminate, use with velcro dots. |
| **Social stories** | 6 to 8 mini books (a simple fold-up mini-book format), 8 pages each, simple sentences in the first person ("Sometimes I lose a game. That is okay. I can say good game."). |
| **Learning packets** | Two packets at the child's level (reading and math), with errorless-style pages first (trace, match same to same) before independent pages. Each page has the instruction as pictures plus words, and the same layout every time. |
| **Routine charts** | Morning, bedtime, handwashing and toothbrushing step charts with pictures and check boxes. |
| **Sticker books** | Reuse the 3 existing books; add 1 to 2 new books themed on the child's special interest. |
| **Data sheets for grown-ups** | Trial-by-trial data sheet (+, P, −), skill acquisition graph, ABC log (antecedent, behavior, consequence) if the BCBA wants it. |

---

## 9. Visual and sound specification

- **Palette (Calm Mode):** soft blue-gray background #EEF2F6, white cards, navy text #262049, one muted accent per section (sage #5B8C6F, slate blue #4C6A92, dusty rose #B5667B, sand #B08A4E). Success green #2F8F5B only for the check mark. No saturated red.
- **Fonts:** Andika for letters and words (made for early readers: single-story a and g), Nunito for interface text, Baloo 2 for titles. Large sizes: task words at least 40 px.
- **Mascot style:** same as Bea and friends (100×100 SVG, 3 px navy outline, flat fills, pink cheeks). One guide character at a time.
- **Motion:** off by default. If on: only gentle fades, never flashing, never more than 3 per second.
- **Voice:** the best natural voice on the device (use the voice-picking code from Tabula Kids), rate 0.85, pitch 1.0. The same sentence for the same instruction every time. Option to turn the voice off and show text only.
- **Sounds:** a soft chime for correct, nothing (or a soft low tone) for incorrect, a gentle "ding" for a token. All at 50% volume by default.

---

## 10. Technical notes from building Tabula Kids

- **Format:** one self-contained HTML page. Large art goes in a separate `stickers.json` beside the page and loaded with `fetch()`. Keep each game as a small function and register games in one list.
- **Saving:** localStorage for stars, data, settings and sticker scenes, always inside try/catch. Data is per device.
- **Voice code:** rank voices with names containing Natural, Enhanced or Premium first; skip novelty voices; speak one sentence at a time; letter names spelled for the voice (A = "ay").
- **Testing before publishing:** open every game in a headless browser, play several to the end, check phone width (390 px) for sideways scrolling, and check that nothing throws errors.
- **Pitfalls we hit:**
  - A find-and-replace meant for the game list also changed code elsewhere. Scope edits to the exact block.
  - Numbers passed as text into drawing math made giant shapes. Convert to numbers first.
  - Matching boards must never show the same pair twice on one board.
  - Transparent layers over gradient skies rendered as boxes in the PDFs; use solid colors in printables.

---

## 11. Build order

1. **Phase 1, the frame:** visual schedule home, first-then strip, token board, reward choice with timer, break button and calm-down screen, Calm Mode, grown-ups lock and settings.
2. **Phase 2, teaching engine:** the shared game engine with field size, prompt levels, auto fading, error correction, time delay, trials, mastery and data logging. Build 2 games and test them fully.
3. **Phase 3, content:** fill reading, math, daily living and social-emotional games at the chosen levels, themed on the child's interest.
4. **Phase 4, social stories:** a story reader with 6 to 8 stories and an editor for grown-ups.
5. **Phase 5, printables:** visual supports kit first, then social story mini books, routine charts, learning packets and data sheets.
6. **Phase 6, scenes:** reuse the 13 existing sticker scenes and add new ones themed on the child's interest.
7. **Phase 7, review:** test on the real tablet with the child for a short session, watch for frustration points and sensory issues, then adjust field size, voice rate and rewards.

---

## 12. Prompt to start with an AI assistant

> I'm building a learning library for a 7-year-old autistic child, based on the brief in this file. The intake answers are filled in section 2. Start with Phase 1: build the interactive page with the visual schedule home screen, first-then strip, token board, reward choice with a visual timer, the "I need a break" button with a calm-down screen, Calm Mode on by default, and the locked grown-ups page with settings. Use the mascot and visual style described in sections 1 and 9. Ask me anything you need before you start.
