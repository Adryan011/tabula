# Tabula Kids

**Free, open-source learning games for young children, designed so they work for autistic learners too.**

Play it at **[tabula-kids.vercel.app](https://tabula-kids.vercel.app)** or **[adryan011.github.io/tabula/library](https://adryan011.github.io/tabula/library/)**.

Tabula Kids is a sister project of [Tabula](../README.md), the free ABA data-collection app. Tabula helps the adults record data. Tabula Kids gives children something calm and predictable to learn with.

## Two levels

| Level | Ages | Guides | What's inside |
|---|---|---|---|
| [Little Learners](prek/) | Pre-K, 4 to 5 | Bea the Bunny, Luna the Unicorn, Pip the Panda, Poppy the Penguin | About 110 short "books": the child's own name, letters and the alphabet, counting at three levels, shapes, patterns, matching, read-along stories, 13 sticker scenes and printable worksheets |
| [Second Grade](grade2/) | 7 to 8 | Rory the T-rex, Tank the monster truck, Koda the bear, Trixie the triceratops | A picture schedule of short games for sight words, phonics, spelling, adding and subtracting, time, money, matching and writing. Egg tokens, a reward choice, a scene maker, and a locked grown-ups page with prompt levels, time delay, mastery rules, progress data and a research-based teaching guide |

Both levels read every instruction aloud, have a break button with a calm breathing screen, never use buzzers or red crosses, and offer a calmer look with softer colors and less motion.

## En español

Both levels are also available in Latin American Spanish in [es/](es/), with a Spanish voice and a link on every page to switch languages.

- **Pequeños aprendices** (Little Learners): the alphabet with Ñ, vowels, syllables (ma, me, mi), rhymes, frequent words, and reading and building words.
- **Segundo grado** (Second Grade): Spanish frequent words with sentences, blending syllables, diphthongs, the silent h and the u in que/qui/gue/gui, rhyming families, spelling, prefixes and suffixes, al and del, plurals, the preterite, synonyms, compound words, punctuation with ¿? and ¡!, and alphabetical order with ñ. Math, time, money, science, social skills, the scene maker and the full teaching guide are translated.

The Spanish pages are generated from the English ones by a translation pass, so they stay in step when the English pages change.

## Privacy

- No accounts, no ads, no analytics and no server. Nothing the child does is sent anywhere.
- The child's first name (optional), stars, settings and progress are saved in the browser on that device only (`localStorage`).
- The pages load only their own files and the Google Fonts they use. The pre-K level loads its sticker art from `prek/stickers.json` in this folder.
- Use a first name only. Do not add photos, last names, schools or diagnoses.

## Use it on a tablet

Open the site and choose **Add to Home Screen**. It then opens like an app and works offline after the first visit. On iPhone and iPad this also keeps Safari from clearing saved stars after 7 days without a visit.

## Make your own

Everything here is plain HTML, CSS and JavaScript with no build step. Each level is one `index.html` file you can open, copy and change.

- **Change the theme:** the mascots are small inline SVG drawings (100 × 100, thick navy outline, flat colors). Draw new ones around your child's favorite things.
- **Add a game:** games are registered in one list near the top of each file (`G` in Little Learners, `GAMES` in Second Grade). Copy a similar game and change its content.
- **Plan a library for one child:** read [docs/BUILD-YOUR-OWN.md](docs/BUILD-YOUR-OWN.md). It lists the questions to answer first (communication, reading and math level, interests, sensory needs, rewards), the design principles, the teaching features to build in, and a build order. You can give it to an AI assistant and build together.

## Files

```
library/
├── index.html            Landing page: pick a level, optional first name
├── prek/index.html       Little Learners
├── prek/stickers.json    Sticker scene art for Little Learners
├── grade2/index.html     Second Grade
├── sw.js                 Offline cache (the site's own files only)
├── manifest.webmanifest  Home-screen app settings
├── icon-*.png            App icons
├── vercel.json           Hosting headers for Vercel
└── docs/BUILD-YOUR-OWN.md
```

## A note for professionals

These games support teaching. They do not give clinical advice and do not replace a child's teachers, therapists or treatment plan. If you use them with a client, follow your supervising BCBA's plan and your agency's policies.

## License

[MIT](../LICENSE) © 2026 Adrian Aguilera Garcia
