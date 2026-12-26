# Style sheet

For every agent that writes or edits Polish text. `translation/glossary.tsv` is the authority on terms.
Work in English or Polish only.

## Voice

- Model: Andrzej Polkowski's Harry Potter. Warm, quick, idiomatic Polish with dry humour. HPMOR adds real science and sharper arguments; keep them exact.
- Translate meaning, tone and effect, not syntax. Rebuild sentences. Polish likes verbs, participles used sparingly, free word order for emphasis, and dropped pronouns (no strings of "on", "jego", "swój").
- Avoid calques: "zrobić sens", "to jest dlaczego", "wydawał się być", "w porządku" for every "all right", "potrząsnął głową" for every head shake, "wziął głęboki oddech" in every scene.
- Never translate an idiom, proverb or stock comparison word for word. Use the Polish idiom of the same force ("wieść rozeszła się lotem błyskawicy") or plain words. Keep images the author invented.
- Prefer the word a reader knows at once ("karczma", not "szynk"), unless the source word is as hard or the pomposity is the joke.
- The person acts, not the body part: "Harry kręcił głową na wszystkie strony", not "głowa Harry'ego kręciła się"; "uniósł brwi", not "jego brwi uniosły się"; "powiedział drżącym głosem", not "jego głos zadrżał". Exceptions: the owner is unseen, has lost control of the body, or the joke needs it; and plain Polish such as "serce mu waliło", "głos mu się łamał".
- Never shorten, soften, explain or add. Dark, crude and frightening passages stay as strong as the source.
- A joke must be funny in Polish and a clue must stay as ambiguous as in English. Record puns and suspected clues.
- Quotations from published works: use the known published Polish wording when you are sure of it; otherwise translate afresh. The Bible: Biblia Tysiąclecia. Latin and spell incantations stay.

## Narration and characters

- Past tense. The opening scene of chapter 1 uses present tense in its first paragraphs, as the source does.
- **Harry**: precise, fast, bookish, ironic; a brilliant child, not an adult. His mental voices keep distinct tones.
- **Hermiona**: correct, earnest, quick to list facts and to be indignant.
- **Draco**: aristocratic, polished, yet eleven years old.
- **Quirrell**: dry, elegant, exact; long controlled sentences, cold wit.
- **Dumbledore**: gentle, old-fashioned, whimsical, suddenly grave.
- **McGonagall**: crisp, formal, no contractions of courtesy.
- **Snape**: soft, contemptuous, economical.
- **Hagrid**: colloquial, as in Polkowski ("cholibka").

## Forms of address

- Pupils say "ty" to each other. Pupils to teachers: "panie profesorze", "pani profesor", "panie dyrektorze", with third-person verbs.
- Teachers to pupils: "panie Potter", "panno Granger", with third-person verbs ("Niech pan usiądzie"). Dumbledore says "ty" and "Harry"; Hagrid says "ty".
- **Snape** to pupils: "ty" plus the bare surname ("Miałem zobaczyć się z tobą, Potter"), as in Polkowski. "Pan/panna" only where the source has "Mr/Miss", and then usually with contempt.
- The rule behind this: "Mr/Miss X" in the source gives "pan/panna"; a bare surname or first name from a teacher gives "ty".
- **Quirrell to Harry**: "panie Potter", "pan" up to chapter 103, even when alone. In 104 the source has him say "Harry" for the first time and remarks on it: the change must be heard. In 105–107 he says "ty" (boy, child). In 108–110 he takes up the professor's part again: "panie Potter" and "pan" throughout, and the first lines of 108 must make this switch audible. From 111 "ty". Harry keeps "pan" and "panie profesorze" until the source drops them.
- Adult strangers: "pan/pani". Lords: "lordzie Malfoy". Death Eaters to Voldemort: "panie", "mój panie".
- Women in office keep the undeclined title: "profesor McGonagall powiedziała". Use "czarownica" for witch.

- Headmaster / Headmistress (117–119): "dyrektor" for Dumbledore, "pani dyrektor" for McGonagall.
- Signed or spelled words (18, 111, 122): Polish, spelled in Polish letters, unless the plot depends on the English letters.

More detail for each character: `translation/voices/`.

## Dialogue and punctuation

- A speech opens with an em dash and a tie: `—~`. Inside the paragraph dashes have ordinary spaces: ` — `.
  - `—~Żartujesz — powiedział Michael.` Speech verb: lower case, no full stop before the dash.
  - `—~Żartujesz. — Michael odłożył książkę.` Other action: full stop, then capital.
  - `—~To absurd! — uciął Michael. — Byli na naszym ślubie!`
- One source paragraph stays one paragraph: never add or remove a blank line. If narration comes first and speech follows in the same source paragraph, break with `\dial` on a new line; it starts a paragraph and prints the opening dash:

  ```
  Harry westchnął.
  \dial Niech będzie.
  ```
- A speech that continues in the next source paragraph: the continuation has no dash and no quote.
- Broken-off speech: `…`. A dash inside or at the end of a spoken line in English usually becomes `…` or a comma in Polish, so it is not confused with the dialogue dash.
- `„…”` for quoted words, signs, letters and titles in running text; `«…»` inside. Never “ ‘ " or '.
- The apostrophe is `’`: `Harry’ego`, `Harry’emu`, `Harrym`, `Dumbledore’a`, `Snape’a`, `Voldemorta`, `Quirrella`, `Malfoya`, `Draco` → `Dracona`, `Draconowi`, `Draconem`.
- Thoughts stay in `\emph` without quotes.
- Sentence case in titles: „Wszystko, w co wierzę, jest fałszem”.
- Times: `7.24`, `siódma wieczorem`; do not use `\am` or `\pm`. Decimal comma. Ranges with an en dash. Units as in the source; inches and feet may stay as "cale" and "stopy", as in Polkowski.
- Tie (`~`) after one-letter words is not needed.

## LaTeX

- Keep every command, environment, label, comment and footnote. Translate visible text only. Leave `chapterOpeningAuthorNote` blocks and `%` comments in English; the farewells from 120 and 122 are translated in `layout/hp-od-autora.tex`.
- Drop caps: `\lettrine{H}{arry} spojrzał`. Dialogue: `\lettrinepara[ante=—~]{T}{ak}, powiedział`.
- `\parsel{…}` cannot contain other commands. Do not double the letter s by hand: the macro does it. Prefer words rich in s, sz, ś when they come naturally.
- `\shout{}` prints small capitals; `\scream{}` prints capitals. Keep them.
- Keep emphasis where Polish stress falls; `\emph` may move to another word.
- A line break inside a paragraph is allowed only where the source has one or before `\dial`.

## How Polkowski solved it

The original books are on disk, split into matching chapters: `translation/work/ref-pairs/hpB-chCC-en.txt` and `…-pl.txt` (not in git).
When a passage echoes the Rowling books (a scene, spell, song, letter, letterhead, running phrase), grep the English side, open the Polish file of the same chapter, and use Polkowski's wording. Do not copy the books into notes or glossaries.
