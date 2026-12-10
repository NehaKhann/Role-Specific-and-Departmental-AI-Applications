# Master presentation verification

## Structure and rendering

- Desktop Microsoft PowerPoint reopened the master and reported 250 slides, five named sections and five source designs. Visible folios 001–250 match the slide positions. The PowerPoint PDF export contains 250 pages.
- Exported each master slide and its source counterpart through desktop PowerPoint at 1280 × 720. All 249 non-cover pairs produced identical PNG hashes. Slide 001 was the only visual difference and was inspected separately at 1600 × 900.
- Inspected the new cover and representative section openings, diagrams, captured software screens, embedded video posters and business decisions at full size. The full comparison verifies source fidelity. A second manual audit of every source page was outside the verification completed here.
- The first merge inherited a default layout and lost explicit backgrounds and source effects. Restoring the original backgrounds and cloning the departmental designs resolved those differences across all 249 preserved slides.
- Each department retains its original section dividers and 50-slide range. The five named navigation sections start at 001, 051, 101, 151 and 201.

## Content and package

- Compared editable slide text, speaker-note text, linked slide destinations and hyperlink targets, media payloads and animation/transition structure with the sources. The new cover retains the original speaker notes. Software evidence, workflows, diagrams, screenshot annotations and selectable examples carry forward on the existing slides.
- PowerPoint opened the package without a repair prompt. A generic package inspector flagged five empty relationship identifiers on local `ppaction://media` controls. The actual embedded assets use populated media relationships and were decoded successfully.
- The master contains five embedded MP4s and 15 GIFs. All five MP4s decoded end to end. Four carry AAC audio streams. The four-second motion clip has video only. The separate new introductions remain external.
- Desktop Slide Show reached the department boundaries and the final slide. The embedded videos on slides 051, 080, 101 and 134 advanced in PowerPoint's media player. The checks measured playback position and verified the audio streams by decoding. They did not include an audible speaker-output check or a manual playback test of every GIF.
- The Day 5 live-source case on slides 239–246 remains distinct from the successful practice case. The live case used real departmental endpoints with synthetic records. Staffing was unconfirmed and the budget was short by MYR 7,988. The practice case reached simulated approval with human review.

## Release files

| File | Bytes |
| --- | ---: |
| Master PowerPoint | 39,940,464 |
| Master PDF | 63,234,542 |

Both files fit the [GitHub regular Git limit](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github). The PDF exceeds the 50 MiB warning threshold and is below the 100 MiB blocking threshold. The upload uses the existing private repository and regular Git.
