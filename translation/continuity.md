# Continuity: clues, echoes, voices

Wording that recurs across the book must be translated the same way each time. Find the entries for a chapter in `translation/work/map/by-chapter.json`.

**Contains spoilers for the whole book. Never let them leak into the text or a footnote.**

- **Places**: chapter number and exact source text, LaTeX included; `grep -F` finds it in `translation/work/en/hpmor-chapter-NNN.tex`.
- **Keep**: what must stay ambiguous or identical. Polish words in „…” are proposals; `glossary.tsv` and `style.md` win.
- **Polish**: empty until the wording is agreed. Once it is filled, copy it exactly.
- "Inference" marks a reading that the book never states. "Added link" marks one that the arc notes did not have.

**What the narrator must not know**

| Fact | Revealed |
|---|---|
| Quirrell is Voldemort (Tom Riddle); "David Monroe" was another of his roles | 104, 108 |
| Harry carries a copy of Tom Riddle's mind | 105, 108 |
| Quirrell framed Hermione and sent the troll; Sprout was his tool | 104, 108 |
| Quirrell heard the prophecy about the stars when Hermione died (89) | 112 |
| Harry took Hermione's body; it is his toe-ring | 111 |
| Dumbledore wrote the "Santa Claus" notes; Snape wrote those signed "S" | 79; 91 |
| The prisoner who mutters in 58 is Peter Pettigrew in Black's shape | 119 |
| Narcissa is alive | 120–121 |
| The "Susan" of 73–74 and 104 is Tonks | 104 |
| The centaur of 101 is dead when it rises | 106 |

**Decisions**

1. Forms of address, headmaster and spelled words: settled in `style.md`.
2. Open until the continuity pass: one noun for "remnant", one for "rock" (father's and pet), one verb for "tear apart".

## Clues

### C1. The epigraph of chapter 1 is the climax of the book

Places:
- 001: `Beneath the moonlight glints a tiny fragment of silver, a fraction of a line…` · `(black robes, falling)` · `blood spills out in litres, and someone screams a word`
- 114: `Beneath the moonlight glints a tiny fragment of silver, a fraction of a line…` · `(Black robes, falling.)` · `Stuporfy!`
- 115: `surrounded by pools of blood`
- 117: `black robes falling and blood spilling`

Keep: First line identical in 1 and 114, letter for letter; the second gains only a capital and a full stop. In 1 leave open what the silver is, whether anyone is inside the robes, who screams and which word. "Line" must cover a drawn line and a thread: „linia”, not „nić”, „ostrze”, „linijka”. „Ktoś krzyczy słowo”, not „zaklęcie” or „imię”.

Polish: W blasku księżyca lśni maleńki okruch srebra, ułamek linii… | (czarne szaty, opadające) | krew, litry krwi, i czyjś krzyk: jedno słowo [001 = 114, first line letter for letter; 114 only adds the capital and full stop. 114: „Drętwolta!”. 001 must not say what the silver is, whose robes, who screams or which word.]

### C2. The first prophecy (Harry and the Dark Lord)

Places:
- 005: `The one with power to vanquish the Dark Lord…`
- 028: `The one with power to vanquish the dark lord approaches` · `born to those who have thrice defied him` · `will mark him as his equal` · `power the dark lord knows not` · `and either must destroy all but a remnant of the other` · `for those two different spirits cannot exist in the same world` · `it is a power that Voldemort knows not`
- 039: `he will grow to be the equal of Voldemort himself`
- 046: `Born to those who have thrice defied him`
- 061: `he has power the Dark Lord knows not`
- 062: `he has power the Dark Lord knows not`
- 076: `the power to vanquish` · `will vanquish` · `Power he knows not` · `all but a remnant of the other` · `How would a grown man mark a baby as his equal?`
- 084: `there is power that the Dark Lord never knew`
- 086: `The one with power to vanquish the Dark Lord approaches` · `the Dark Lord shall mark him as his equal` · `power the Dark Lord knows not` · `power the Dark Lord cannot have` · `for those two different spirits cannot exist in the same world` · `Ambiguous pronoun in line two`
- 102: `Born to those who have thrice defied him`
- 105: `all but a remnant of Harry Potter` · `eliminating the difference between our spirits`
- 106: `for those two different spirits could not exist in the same world`
- 108: `all but a remnant of Harry Potter` · `destroying all but a remnant of the other` · `we could exist in the same world`
- 111: `Two different spirits cannot exist in the same world`
- 113: `Power I know not, it was said that you would have`
- 115: `Nothing left but a remnant.`
- 121: `destroy all but a remnant of the Dark Lord`
- 122: `the Dark Lord shall mark him as his equal` · `power the Dark Lord knows not` · `So that part must be the remnant.` · `The power he knew not`

Keep: Fix ONE Polish text and copy it everywhere (28 "will" and 86 "shall" are the same words). Lines 1–4 follow Polkowski (HP5): „ten, który ma moc pokonania Czarnego Pana”, „zrodzony z tych, którzy trzykrotnie mu się oparli”, „naznaczy go jako równego sobie”, „moc, jakiej Czarny Pan nie zna”. The last two lines are HPMOR's own; do not import the canon ending. Needs: "power" is a noun apart from the verb (76); vanquish is never „zabić”; "knows not" = nie zna, distinct from nie ma / nie może mieć (86); „mu” stays a pronoun (86 jokes that it could be Harry, 102 that it could be Death); "either must" allows one or both (76, 108) and keeps „musi”; "remnant" is one neutral noun that fits a mind, a memory, a scar, followers („pozostałość”, „resztka”, „cząstka”; never „cząstka duszy”, „szczątki”); "spirits" = „duchy”, never „dusze”; "different" is the loophole.

Polish: Oto nadchodzi ten, który ma moc pokonania Czarnego Pana, | zrodzony z tych, którzy trzykrotnie mu się oparli, | a narodzi się, gdy siódmy miesiąc dobiegnie końca, | a Czarny Pan naznaczy go jako równego sobie, | lecz on będzie miał moc, jakiej Czarny Pan nie zna, | i jeden w drugim musi zniszczyć wszystko prócz resztki, | bo te dwa różne duchy nie mogą istnieć w jednym świecie [Same text in 028, 046, 061, 062, 076, 086, 102, 105, 106, 108, 111, 113, 115, 121, 122. Always „resztka”, „duchy”, „jednym świecie”, „moc, jakiej … nie zna” (086 sets it against „nie ma” and „mieć nie może”). Echoes use „zniszczyć w kimś wszystko prócz resztki” (105, 108, 121). 119: „jakaś resztka Sam-Wiesz-Kogo”. 007 „relikt” and 103 „pozostałość” are unrelated.]

### C3. The second prophecy: "He is coming" / "He is here"

Places:
- 021: `He is coming` · `The one who will tear apart the very` · `start to say something with an ‘S’` · `Like…soul? Sun?` · `I’m not coming here, I’m already here!` · `going to tear apart the Sun` · `ideas about star lifting`
- 086: `The one who will tear apart the very` · `uncertain predicate referent, he-who-is-coming` · `you were already here`
- 089: `He is here. The one who will tear apart the very stars in heaven. He is here. He is the end of the world.`
- 119: `he will end the world` · `tear apart the very stars in heaven` · `tear apart the people`
- 122: `tearing apart the stars in heaven` · `the stars were enormous heaps of valuable raw materials`

Keep: 21 and 86 are the literal opening of the 89 sentence, cut before the noun. „Ten, który rozerwie same…” already shows plural; an uninflected word („nawet…”) does not. The letter S becomes G (gwiazdy), so the wrong guesses must begin with G, one of them must lead to the Sun/star-lifting talk, and nobody may guess stars. One verb in all five chapters, able to mean both destroy and dismantle: never „zniszczy”. Same verb pair for "coming / already here / is here". „Koniec świata”: "world" must stay different from "life" and "people" (119).

Polish: On nadchodzi. Ten, który rozerwie na strzępy same… | On już tu jest. Ten, który rozerwie na strzępy same gwiazdy na niebie. | Ja tu nie nadchodzę, ja już tu jestem! [Verb „rozerwać na strzępy” in 021, 086, 089, 119, 122, and in 108 (Quirrell on the prophecy). 021: letter „G”, guesses „góry? Gorejące Słońce?”; nobody may say „gwiazdy” there.]

### C4. "World", not "life": the prophecies of destruction and their loophole

Places:
- 089: `He is the end of the world.`
- 112: `you would become force of vast destruction` · `idiot-child of foretold destruction`
- 113: `not to destroy the world` · `prophesied to wreak destruction`
- 119: `he will end the world` · `he will end life` · `prophesied end of the world`
- 122: `the end of the world and its magic`
- Term also in: 080, 081, 096

Keep: 119 turns on „świat” against „życie”. Never gloss "world" as humanity or life on Earth in 89, 112, 113. Keep the "end of the world" noun phrase recognisable against the feudal oath formula (see the oath entry).

Polish: On jest końcem świata | on położy kres światu / on położy kres życiu | koniec świata [Always „świat”, never „ludzkość” or „życie na Ziemi”; 119 sets „świat” against „życie”. The oath formula is a different phrase: „aż po kres świata i jego magii” (080, 081, 096, 122).]

### C5. Gates and seals

Places:
- 020: `There are gates you do not open, there are seals you do not breach!` · `lesser perils early on`
- 021: `gates which must not be opened, and those seals which must not be broken` · `surviving the lesser perils`
- 089: `open any gates or break any seals necessary`
- 113: `No unbinding of seals, no opening of gates!`

Keep: Quirrell's warning; Harry quotes it to Draco, breaks it in his grief in 89, and Voldemort writes it into the Vow in 113. „Bramy” and „pieczęcie” in all four, solemn and proverb-like. 89 must be recognisable as the breach of the 20 rule; do not signal it.

Polish: Są bramy, których się nie otwiera, są pieczęcie, których się nie łamie! | otworzy każdą bramę i złamie każdą pieczęć | Żadnego łamania pieczęci, żadnego otwierania bram! [020, 021, 089, 113: always „brama” + „otwierać”, „pieczęć” + „łamać”. No signal in 089 that a rule is broken.]

### C6. Harry carries Tom Riddle's mind: early signs

Places:
- 001: `some part of Harry was utterly convinced that magic was real` · `Where do you come from, strange little prediction?`
- 002: `that strange part of him which had`
- 003: `The name burned with a cold feeling`
- 005: `he really Harry Potter?` · `raise him to believe that`
- 006: `always known it` · `something could have happened to you that you don’t remember`
- 007: `I have no logical way of knowing that for certain`
- 010: `there is definitely nothing like a ghost—mind, intelligence, memory, personality, or feelings—in your scar` · `it comes from somewhere else`
- 017: `Does it mean I’ve been Obliviated?`
- 105: `Tom Riddle is your name. Our name.`
- 108: `imprint my own spirit onto the baby’s blank slate`
- 115: `the last cognitive pattern to be transferred over`
- 122: `imprinted on your brain instead of the floor`

Keep: Each reads as a quirk or a joke and is literally true. „Jakaś część Harry’ego”, not „wspomnienie”, „przeczucie”, „instynkt”. The Hat speaks only of the *scar*: do not widen to „w tobie” or „w głowie”; keep all five nouns. McGonagall's "something could have happened" has no agent. The Remembrall (17) blazes like a sun and is never explained: keep the excess and „zapomniałeś o czymś”.

Polish: jakaś część Harry’ego | ta dziwna część jego samego | żadnego umysłu, inteligencji, pamięci, osobowości ani uczuć | odcisnąć (ducha) [001 = 002 „część”. The Hat speaks only of „w twojej bliźnie”; keep all five nouns. „odcisnąć” links 108 and 122.]

### C7. Harry's "dark side" before and after it has a name

Places:
- 006: `his blood went cold, instead of hot, and a terrible dark clarity descended` · `The black rage began to drain away`
- 007: `the coldness settling into his blood`
- 010: `looking at the world through a monocle of ice` · `it will strengthen your coldness`
- 015: `he had a mysterious dark side`
- 018: `So this is my dark side, is it?`
- 020: `mysterious dark side` · `My blood runs cold, everything gets cold`
- 104: `Professor Quirrell was smart in exactly the same way as Harry’s mysterious dark side`
- 108: `lashed out at Dumbledore for no good reason`
- Term also in: 019, 021, 027, 028, 039, 043, 044, 050, 055, 056, 057, 062, 066, 068, 074, 080, 081, 085, 087, 091, 093, 094, 106, 107, 115, 122

Keep: The name „mroczna strona” first appears in 15 (12 and 17 only joke about the Dark Side): do not use it for him in 1–10. Hot rage and the cold state are two things. One word family for cold (zimno, chłód). In 104 one adjective for "smart" in all three sentences.

Polish: (tajemnicza) mroczna strona | chłód / zimno | inteligentny … w taki sam sposób [„mroczna strona” for Harry only from 015. 104: „inteligentny” in all three sentences. Star Wars = „Ciemna Strona”.]

### C8. Why is he different, and what Quirrell will not say

Places:
- 049: `disentangle the mind from the body it wears`
- 051: `alone in the wizarding world`
- 058: `as though speaking in the same voice`
- 060: `One entity who wore the shape of a man` · `another mind that wore the form` · `Why am I not like the other children my own age?` · `of my guesses I will not speak`
- 063: `Why am I different from the other children my age?` · `I must not say what I guess` · `Identity does not mean, to such as us, what it means to other people.`
- 065: `You and I are only two people in country who would notice that`
- 105: `everything you know about my nature`
- 108: `When I had shaped the baby’s spirit to be like my own`

Keep: Keep the clothing image (nosić, przyobleczony) for mind and body, and the odd phrasing "entity", "another mind". Quirrell admits that he has a guess. „Dla takich jak my” keeps "us". Do not hint with „skłamał” or „udał”.

Polish: umysł … ciała, które na sobie nosi | Jeden byt, przyobleczony w kształt… i drugi umysł, przyobleczony w postać… | Dlaczego nie jestem taki jak inne dzieci w moim wieku? | dla takich jak my | o swoich domysłach mówić nie będę [049 and 060 share the image of clothing („nosi na sobie”, „przyobleczony”). 063 varies the question on purpose („Dlaczego różnię się od innych dzieci”). No hint of a lie.]

### C9. "Another Harry Potter", "another Tom Riddle"

Places:
- 067: `nothing left that can defeat me now except another Harry Potter`
- 108: `creating another Tom Riddle to plot against`

Keep: A boast that comes true. Matching wording: „drugi Harry Potter”, „drugi Tom Riddle”.

Polish: drugi Harry Potter | drugi Tom Riddle [067 = 108: „drugi”, not „inny” or „kolejny”.]

### C10. The night at Godric's Hollow is told wrongly

Places:
- 003: `leaving only the burnt hulk of his body` · `That was the end of the terror, and we were free` · `a sense of something wrong about that story` · `but you were betrayed`
- 004: `payable to his ki—ah, to whoever might defeat him`
- 006: `his body was found burned to a` · `at least they knew the Dark Lord wouldn’t attack, since he was dead`
- 008: `near the burnt remains of You-Know-Who’s body` · `in the ruins of your parents’ house`
- 046: `Lord Voldemort had killed James Potter.`
- 063: `body had been found burned to a crisp`
- 108: `Killing Curses do not ruin houses or leave burnt bodies behind them`

Keep: The burnt body and the ruined house are the wrong details; one word for burnt in 3, 6, 8, 63, 108. McGonagall never says that he died, only that the terror ended: no „zginął”, „umarł”, „śmierć”. Break the slip in 4 so that „zabójcy” stays legible. „Zostaliście zdradzeni”, no singular „zdrajca”.

Polish: spalone szczątki | spalone na węgiel | spalone ciało | w ruinach domu / nie obracają domów w ruinę | zostaliście zdradzeni | jego zabój… ech, temu, kto go pokona [„spalony” in 003, 006, 008, 063, 108; „ruina” links 008 and 108. McGonagall never says that he died.]

### C11. The bargain with Lily, remembered from Voldemort's side

Places:
- 043: `how ridiculously overconfident James Potter had been` · `that was her final failure as a mother` · `I give you this rare chance to flee` · `Step aside, foolish woman, if you have any sense in you at all` · `I accept the bargain. Yourself to die, and the child to live.` · `like the hiss of a kettle` · `For you I am not come, only the boy.` · `And the boy in the crib saw it`
- 046: `I give you this rare chance to flee` · `Step aside, foolish woman`
- 047: `take me, kill me instead!`
- 082: `Step aside, foolish woman, if you have any sense in you at all` · `gave Lily Potter the chance to walk away` · `Love doesn’t walk away!`
- 086: `For you I am not come, only the boy.` · `I give you this rare chance to flee` · `Very well, I accept the bargain.` · `like he was dropping a pose` · `like water whistling out of a kettle`
- 105: `and the bargain will be struck`
- 108: `Very well, I accept the bargain. Yourself to die, and the child to live.` · `mainly from Lord Voldemort’s perspective`

Keep: One Polish text for the exchange in 43, 46, 82, 86, 108. "Bargain" is a real, binding agreement that can pass for mockery („przyjmuję tę umowę”), reused in 105. The contempt in 43 is his viewpoint: do not soften it or add „wydawało się”, „Harry widział”. "The boy in the crib" stays third person. "Dropping a pose" is a passing simile. Same kettle in 43 and 86, same verb for "walk away" in 82. Canon lines (HP3): „Odsuń się, głupia”, „weź mnie, zabij mnie zamiast niego”.

Polish: Daję ci rzadką szansę ucieczki. | Odsuń się, głupia kobieto, jeśli masz w sobie choć krztę rozumu! | Nie po ciebie przyszedłem, tylko po chłopca. | Doskonale, przyjmuję układ. Ty umrzesz, a dziecko będzie żyło. A teraz rzuć różdżkę, żebym mógł cię zamordować. | układ zostanie zawarty [Same words in 043, 046, 082, 086, 108; „układ” also in 105. 043 stays contemptuous without „wydawało się”. 086 „jakby porzucił pozę”: do not harden to „przestał udawać”. 082: „odejść” three times.]

### C12. The strange word and the riddles

Places:
- 013: `That’s one of the most obvious riddles I’ve ever heard`
- 045: `A strange word kept echoing in his mind` · `The word echoed in his mind again` · `if the Dementor is a riddle, what is the answer?`
- 046: `solved that riddle only too late` · `it sounds like something of a riddle`
- 076: `I was once given a riddle to solve` · `So I sold my riddle to another`
- 081: `A riddle, Lord Malfoy!`
- 086: `why that riddle might have come to me`
- 108: `Something of a riddle,` · `Something of a Riddle.`

Keep: Inference: the unnamed word of 45 is "riddle", leaking from Tom Riddle's memory. Never name it: „dziwne słowo”, not „imię” or „nazwisko”. One noun, „zagadka”, in all places (not „łamigłówka”, „rebus”). The 46 → 108 pun on the surname does not carry over by itself: choose the 46 line together with 108 (e.g. „Trochę jak zagadka. Trochę jak Riddle.”), with no capital, footnote or hint in 46.

Polish: zagadka | dziwne słowo | brzmi to trochę jak zagadka | Trochę jak zagadka … Trochę jak Riddle. [046 and 108 share „trochę jak zagadka”; no capital or hint in 046. 045 never names the word. 102 „łamigłówkę… zagadkę” (conundrum… riddle) is right.]

### C13. Five hiding places = five horcruxes

Places:
- 046: `if you wanted to lose something where no-one would ever find it again` · `drop it into an active volcano` · `an anonymous cubic metre` · `drop it into the Mariana Trench` · `throw it into the stratosphere` · `launch it into space` · `why those exact five?` · `Perhaps you will be told when you are older`
- 108: `an anonymous cubic metre of the Earth’s crust` · `Fire, earth, water, air, void` · `Perhaps you will be told when you are older…`
- 115: `destroying more than a hundred horcruxes`

Keep: Same nouns for the places in 46 and 108. "Lose" = „zgubić”, „pozbyć się”; „ukryć”, „przechować” say too much. In 46 nobody names the elements.

Polish: zgubić | czynny wulkan, płaszcz Ziemi | anonimowy metr sześcienny skorupy ziemskiej | Rów Mariański | stratosfera | kosmos | Być może dowie się pan, kiedy będzie pan starszy [046 = 108, including „anonimowy”. 046 says „zgubić”, not „ukryć”, and names no elements.]

### C14. The Pioneer plaque

Places:
- 020: `I sneaked into NASA, I did` · `a lovely little spell on that lovely golden plaque` · `make it last a lot longer than it otherwise would` · `a spell requiring a human death` · `But it is a true image.`
- 095: `Pioneer 11` · `to make a certain golden plaque last forever` · `concerned for the safety of that golden plaque`
- 108: `the last horcrux is the Pioneer 11 plaque` · `your image of the stars` · `still requires a human death`
- 115: `one of which is the Pioneer plaque`

Keep: „Złota tabliczka” (or another single noun) in all four chapters. "True image" is literal: he sees through the probe; same noun „obraz” in 20 and 108, not „iluzja”. His worry in 95 must sound like sentiment. In 20 Harry's "ghost" is „duch”, never „dusza”, and the durability must not suggest immortality.

Polish: złota płytka | płytka na Pioneerze jedenaście | płytka z sondy Pioneer | prawdziwy obraz / obraz gwiazd | zaklęcie wymagające śmierci człowieka [„płytka” in 020, 095, 108, 115; the Moon „tabliczka” (007) is a different object. „śmierci człowieka” in 020 = 108.]

### C15. Quirrell is not Quirrell

Places:
- 000: `what’s going to go wrong with the Defense Professor this time`
- 003: `I had the strangest feeling that I knew him` · `And that I shouldn’t shake his hand`
- 012: `Wonder what’s wrong with` · `I have long wished to some day try my hand`
- 016: `Stuff the zombie act`
- 020: `nothing in the newspapers about Quirinus Quirrell until I decided` · `even though I have never met one`
- 025: `Of course the man wasn’t a real Death Eater`
- 026: `It was like the man had cast off a pretence of mortality`
- 034: `My own family is long since dead at the Dark Lord’s hand`
- 079: `You’re not Quirinus Quirrell.` · `What makes you think I did not steal his body outright using incredibly Dark magic?`
- 084: `Claimed that his family was killed by Voldemort` · `literally \emph{sneezed} at all attempts to uncover his true identity`
- 108: `let the real Quirinus Quirrell go free`

Keep: Every statement is literally defensible and only reads as a slip later. In 20 he says "about Quirinus Quirrell", not „o mnie”. The 79 line looks like sarcasm: keep it full and flippant, with „ciało”. 34: „z ręki Czarnego Pana”, no addition. In 3 do not use „poczucie zagłady”. In cell scenes copy the narrator's label ("the Defence Professor", "the man") and never swap in „Quirrell”.

Polish: Ciekawe, co jest nie tak z nim | nie ma w gazetach niczego o Quirinusie Quirrellu | zginęła z ręki Czarnego Pana | Skąd myśl, że nie ukradłem mu po prostu ciała, posługując się niewiarygodnie czarną magią? [020 says „o Quirinusie Quirrellu”, never „o mnie”. 079 stays flippant. Do not put „Quirrell” where the narrator says „profesor obrony” or „mężczyzna”.]

### C16. Quirrell's parents

Places:
- 020: `I resolved my parental issues to my own satisfaction` · `if they died in an accident`
- 070: `slip the man a love potion, and by him be adored alone and utterly`
- 108: `Our actual middle name is Morfin`

Keep: Bland and chilling: he killed his father. „Załatwiłem swoje sprawy z rodzicami ku własnemu zadowoleniu”; „pogodziłem się” is false. In 70 it is the story of Voldemort's parents, known to HP6 readers: add no names. The M in 108 is Morfin, not Marvolo.

Polish: swoje sprawy z rodzicami załatwiłem ku własnemu zadowoleniu | Nasze prawdziwe drugie imię to Morfin [Not „pogodziłem się”. 070: no names.]

### C17. The sense of doom: magic that must not touch

Places:
- 003: `And that I shouldn’t shake his hand`
- 016: `BAD IDEA`
- 017: `this sudden sense of doom` · `And my sense of doom is suggesting`
- 020: `Does Professor Quirrell feel it too?`
- 026: `that sense of Doom`
- 037: `A sense of doom.`
- 046: `that sense of doom, which for some reason seemed unusually strong`
- 049: `The sense of doom had grown significantly stronger after the day of the Dementor`
- 054: `The sudden sense of doom clashed` · `matched and anti-harmonized in a fulfilment of doom`
- 058: `there was a resonance between us`
- 060: `doom which flares when we come near, not mine` · `that my casting any spell on you might kill us both`
- 089: `the resonance in their magic`
- 095: `sense of doom`
- 100: `sense of doom`
- 101: `STOP, DON’T—` · `the terrible rising sense of`
- 106: `STOP, DON’T`
- 108: `The resonance in our magic`
- 109: `how to halt the resonance`
- 111: `as though the sense of doom had always been` · `He could have given me that warning` · `stop, don’t do that` · `it was only the caster’s magic that resonated`
- 115: `the effect of the resonance mostly hit the caster` · `that sense of apprehension`
- 122: `the sense of doom, once I realised`
- Term also in: 051, 055, 102, 104, 107

Keep: One term, „poczucie zagłady” (glossary), sayable as a joke by McGonagall in 17. In 16 it has no name: Harry just stops. 115 has a different word on purpose. The capitals in 101 and 106 match and return in 111. Until 111 leave open whose magic hurts whom; 60 is a bare assertion in human speech that Harry flags as a possible lie. Keep every stage direction about distance.

Polish: poczucie zagłady | rezonans | STÓJ, NIE RÓB TEGO… | niepokój [016 only „ZŁY POMYSŁ”. 101 = 106 in capitals, 111 the same words in lower case. „niepokój” (apprehension) in 111 and 115 differs on purpose. 060 „pańska zagłada” stays a bare assertion.]

### C18. Parseltongue cannot lie; human speech can

Places:
- 049: `Would never break promise` · `Slytherin not stupid`
- 051: `so I will speak plainly and in human form` · `as I am neither a descendant of Salazar nor a true snake`
- 053: `One would be wise to fear me, boy, even were I starved`
- 058: `I did not seek to slay the protector man` · `Obviously you will see person pretending to be healer on arrival`
- 059: `I would not attempt this if I did not anticipate my own survival`
- 065: `Something like that.` · `He believes that one is alive?` · `you must again be seen to defeat the Dark Lord` · `after wandering as spirit for years`
- 066: `My plans are not in habit of failing`
- 105: `Snakes can’t lie` · `Parselmouth curse upon himself` · `Two plus two equals four` · `Will spare hostages if I obtain Stone successfully` · `unless I stop events already set in motion` · `I cannot be truly slain by any means known to me` · `Shall kill none within school grounds for a week, unless I must`
- 107: `Have not betrayed you yet`
- 108: `None of it is known to me to be false`
- 111: `What else did the Dark Lord always say in human speech and never in Parseltongue?` · `I did not say that part in Parseltongue, child.`
- Term also in: 012, 047, 052, 054, 102, 106, 109, 112, 113, 114

Keep: The font is evidence. Every \parsel{} span starts and ends exactly where the source has it; never move a sentence across the border. Inside it never add a claim or harden or soften a hedge: "something like that" is not „tak”; „jeśli”, not „tylko jeśli”; „własnego przeżycia”, not „przeżyjemy”; „musisz znów być widziany, jak…”, not „musisz znów pokonać”; keep "truly", "known to me", "yet", "unless I must". For 111 "in English / human speech" write „ludzką mową”, never „po angielsku” or „po polsku”.

Polish: Węże nie mogą kłamać | jeśli nie powstrzymam zdarzeń już wprawionych w ruch | chyba że będę musiał | żadnym znanym mi sposobem | Nic mi nie wiadomo, by cokolwiek z tego było fałszem | Jeszcze cię nie zdradziłem | ludzką mową [Never move text across a \parsel border or change a hedge. 105 „zdarzeń już wprawionych w ruch” is quoted in 111 („wprawiłem w ruch zdarzenia”); 105 does not say who set them in motion.]

### C19. "I do not intend to raise my hand"

Places:
- 105: `I do not intend to raise my hand or magic against you in future, so long as you do not raise`
- 112: `I promised not to raise my hand or wand against you, child` · `That’s not a fist or a spell`
- 119: `you might need to raise your hand against your mentor, the one who made you, who you loved`

Keep: „Podnieść rękę na” in all three. 105 is an intention („nie zamierzam”), not a vow. In 119 Dumbledore means himself and the reader sees Voldemort: "the one who made you" must allow a literal creator („ten, kto cię stworzył”), "mentor" stays „mentor”.

Polish: podnosić na ciebie ręki ani używać przeciw tobie magii | nie podniosę na ciebie ręki ani różdżki | podnieść rękę na swego mentora, na tego, który Cię stworzył [„podnieść rękę na” in 105, 112, 119. 105 is an intention („nie zamierzam”). Keep „stworzył” in 119.]

### C20. The promise not to harm Hermione

Places:
- 105: `nor shall me or mine ever seek to harm her`
- 111: `nor shall I or mine harm her after` · `To restore to you girl-child friend’s counsel and restraint.` · `deprived of Hermione Granger’s counsel and restraint, not ever while the stars yet live`
- 113: `Some lives I have already promised you, but others I did not.`
- 122: `He’d already made a binding promise not to harm you`

Keep: „Ani ja, ani moi” in 105 and 111 (it covers his servants). "Counsel and restraint": the same two nouns in snake and human speech. Both lines are true and hide the prophecy; "while the stars yet live" is another star clue.

Polish: ani ja, ani moi | mała przyjaciółka, która ci doradza i cię powstrzymuje | póki jeszcze żyją gwiazdy [„ani ja, ani moi” in 105 and 111. In 111 the same clause in snake and human speech: her "restraint" is her power to stop Harry.]

### C21. He heard the prophecy when Hermione died

Places:
- 086: `fates are spoken to those with the power to cause them or avert them`
- 090: `undo the resolutions he is coming to`
- 092: `I have already heard words to produce the gravest apprehensions` · `rituals are inscribed upon the tombstones of countries` · `every possible point of intervention`
- 095: `telling someone about a danger can cause them to walk directly into it`
- 105: `Her death has had unfortunate effects on you`
- 108: `every possible point of intervention`
- 112: `heard prophecy spoken` · `Prophecy I heard of myself led me to fulfil it` · `smash that destiny at every point of intervention`

Keep: "Heard words" sounds like something Harry said: „słyszałem już słowa, które…”, never „przepowiednia”. One noun phrase for "point of intervention" in 92, 108, 112. Quirrell's fear in 90–95 must not read as affection alone.

Polish: słyszałem już słowa, które budzą jak najpoważniejszy niepokój | w każdym (możliwym) punkcie, w którym da się interweniować [092 never says „przepowiednia”. The „punkt” phrase is the same in 092, 108, 112.]

### C22. Who framed Hermione, and Quirrell's true confessions

Places:
- 078: `exhausted and frightened`
- 079: `learned of a person with a motive to harm Mr~Malfoy` · `that is one way Professor Quirrell could have done it` · `The Defence Professor is always a suspect`
- 084: `Someone here is targeting you`
- 086: `Or even more obviously, Professor Sprout` · `Since she’s the last person anyone would suspect.` · `The Defence Professor hesitated minutely.`
- 090: `if there is anyone who can be said to be responsible for Miss~Granger’s death, it is myself, not you` · `if I find the ones responsible I shall kill them` · `a certain ancient device in my possession informed me` · `the troll was but a distraction`
- 091: `the Defence Professor is always a suspect`
- 104: `the last person anyone would suspect would be the Head of House Hufflepuff` · `one sent Sprout`
- 108: `had Imperiused Professor Sprout` · `wearing the appearance of Professor Sprout`

Keep: „Ostatnia osoba, którą ktokolwiek by podejrzewał” identical in 86 and 104; the tiny hesitation noticeable but unexplained. 90 is polite self-blame on first reading, fact on second: „odpowiedzialny”, not „winny”; "the ones responsible" plural and vague. „Osoba”, „ktoś” for the unknown hand. "Always a suspect" is a repeated dry line.

Polish: ostatnia osoba, którą ktokolwiek by podejrzewał | Profesor obrony zawsze jest podejrzany | odpowiada za śmierć panny Granger | jeśli znajdę tych, którzy za to odpowiadają, zabiję ich [086 = 104; 079 = 091. 090: „odpowiadać” in both lines, never „winny”, and plural.]

### C23. The black mist: Mr Hat and Cloak

Places:
- 035: `it was impossible to determine whether the figure beneath was male or female` · `a black mist seemed to gather beneath it` · `whoever or whatever might lie beneath` · `keyed his monster into the ancient wards` · `ensure your silence before Albus`
- 077: `it was impossible to determine whether the figure beneath was male or female` · `a black mist seemed to gather beneath it` · `whoever or whatever might lie beneath` · `I thought that might interest you` · `I’ve been sent to help you` · `Time enough for that later` · `recognition sent a jolt of terrified adrenaline` · `Mister Incredibly Suspicious Person` · `I know who Dumbledore truly fears`
- 108: `including those more appropriate to Mr~Zabini`

Keep: Copy the description from 35 into 77. Highest gender risk in the book: the figure speaks in the first person, so use present tense, impersonal forms or passives („To cię chyba zaciekawi”, „Przysłano mnie”), never „myślałem / myślałam”. Narration: „postać”, „głos”, „szept”. It never says „panno Granger”: that is Quirrell. "Time— / Time enough": both halves open with the same word.

Polish: nie sposób było stwierdzić, czy kryje się pod nią mężczyzna, czy kobieta | czarna mgła, przesłaniająca twarz tego kogoś — albo czegoś — co mogło się tam kryć | Czas… Czasu na to będzie później dość | Przysłano mnie [035 = 077. The figure never uses a past-tense or conditional first person that shows gender; keep the impersonal forms.]

### C24. The memory loops: disorientation

Places:
- 033: `even become a quadruple agent`
- 035: `content to be a quintuple agent` · `shaking off the odd feeling of disorientation` · `content to be a quadruple agent`
- 076: `a brief instant of disorientation`
- 077: `(fleeting disorientation)` · `and then a rush of shock and fear hit her like a Stunning Hex` · `Hello again, Hermione` · `holding the wand for hours instead of minutes` · `staring at the black mist for days`
- 078: `that she’d lost track of time`
- 108: `After two full hours of failed attempts`

Keep: The repetition is the only sign of a wiped memory. One noun for "disorientation"; the two "And Blaise Zabini went on walking" sentences differ only in the number; the doubled passage in 77 is word for word. „Witaj ponownie”: "again" stays though she remembers no meeting. No „zapomniał”, no translator's hint.

Polish: dezorientacja | (chwilowa dezorientacja) | Witaj ponownie, Hermiono | pięciokrotnym agentem / poczwórnym agentem [„dezorientacja” in 035, 076, 077. The two passages in 077 and the two Zabini sentences in 035 (except the number) are word for word. No „zapomniał”.]

### C25. Draco's scene printed twice

Places:
- 120: `no room even for pretended courtesy` · `no room even for lies` · `nothing else to do and nowhere else to go` · `nothing else to do, and nowhere else to go` · `Everyone was dead, and it had all been futile from the beginning.`

Keep: The opening paragraph returns after the memory is sealed. Copy the Polish and change only what the source changes. "The boy" stays unnamed until Draco speaks.

Polish: bo nie miał nic innego do roboty ani dokąd pójść | nie zostawiała miejsca nawet na udawaną uprzejmość / nawet na kłamstwa [The two paragraphs in 120 differ only in the last words and the drop cap. Change both or neither. „Chłopiec” stays unnamed.]

### C26. The false memory in the forest

Places:
- 047: `Father had kept a Blue Krait in the ophidarium`
- 100: `an instant before the seething thing gave forth` · `and blacked out` · `seemed both like and unlike a sense of guilt` · `like a man rising to his feet only not so` · `like the hiss of the deadliest snake` · `more dangerous by far than any Blue Krait`

Keep: The heroic passage in the em environment is the memory Draco keeps: keep its borders exact. The thing is "it": „coś”, „kształt”, „ciemność”; a masculine „on” gives away Quirrell. Same snake name in 47 and 100 (his Animagus form).

Polish: błękitny krait | kipiący kształt | kipiące coś [047 = 100. No masculine person for the shape. Keep the em environment borders in 100.]

### C27. How Hogwarts knows the Defence Professor

Places:
- 084: `told Hogwarts that he who stood within was the Defence Professor`
- 094: `it was the Defence Professor who killed Hermione Granger` · `The Defence Professor never crossed her path.` · `no foreign creature has entered`
- 108: `I wore the mountain troll as a false tooth`

Keep: The circle must cover anything that stood in it: „ten, kto w nim stoi”, not „że ja jestem”. The wards tell the literal truth: say „profesor obrony”, never „Quirrell”; „żadne obce stworzenie nie weszło” (it was carried in).

Polish: ten, kto w nim stoi, jest profesorem obrony | nie weszło tu żadne obce stworzenie | Profesor obrony ani razu nie przeciął jej drogi [084 must not say „że ja jestem”. Never „Quirrell” in the words of the wards.]

### C28. The loophole in Hermione's protection

Places:
- 084: `If any hostile magic is cast on her, or any spirit touches her` · `also a toe-ring with an emergency portkey`
- 089: `someone had enchanted the troll against sunlight`
- 094: `so that my wards and webs to detect hostile magics went for naught`

Keep: Magic and spirits only, so a plain beast slips through. Do not widen to „jeśli cokolwiek jej zagrozi”. "Spirit" = „duch”.

Polish: Jeśli ktoś użyje przeciwko niej wrogiej magii albo dotknie jej jakikolwiek duch | wykrywające wrogą magię [084 and 094 share „wroga magia”. Only magic and spirits: do not widen.]

### C29. The troll lecture and its payoff

Places:
- 016: `third most perfect killing machine` · `second most perfect killing machine` · `it is always transforming into its own body` · `Fire and acid will produce scar tissue` · `expose the mountain troll to sunlight` · `smart enough to use clubs as tools` · `through their eye socket`
- 019: `jam it through someone’s eye socket`
- 089: `third most perfect killing machine in nature` · `Fire and acid!` · `His wand jammed through the troll’s left eye` · `someone had enchanted the troll against sunlight` · `the wide socket in the bone`

Keep: Harry remembers the lecture, so the noun phrase, the facts and the wand in the „oczodół” use the same words. First place in the ranking is never stated in 16; do not add it.

Polish: trzecia wśród najdoskonalszych maszyn do zabijania w (całej) przyrodzie | Ogień i kwas | oczodół | światło słoneczne [016 = 089 (019 „oczodół”). The first place in the ranking is never stated in 016.]

### C30. "Intent to kill"

Places:
- 016: `intent to kill` · `grasp at any means to do so` · `his censors are off` · `he does not flinch` · `thinks \emph{purely} of killing`
- 019: `intent to kill`
- 020: `intent to kill`
- 029: `the killing intention of a bowl of wet grapes`
- 078: `intent to kill as a bowl of wet grapes`
- 089: `think purely of killing` · `grasp at any means to do so` · `censors off, do not flinch` · `intent to kill`
- Term also in: 077

Keep: 89 cuts Quirrell's first lesson into fragments: reuse the Polish of 16 word for word, lower case. The term must stand alone as a line: resolve, not lust („zamiar zabicia”; not „żądza”). The bowl of wet grapes is one image in 29 and 78. In 89 follow the source's switches between troll, enemy and Enemy.

Polish: wola zabijania | myśli wyłącznie o zabiciu wroga | chwyta się w tym celu każdego środka | nie wzdraga się, jego cenzorzy są wyłączeni | tyle woli zabijania, co miska mokrych winogron [089 quotes 016 as imperatives in lower case. Winogrona: 029 = 078.]

### C31. The healer's kit

Places:
- 006: `two self-tightening tourniquets` · `A syringe of what looked like liquid fire` · `maintaining oxygenation of the blood` · `One of my classmates gets bitten by a horrible monster` · `Why weren’t you prepared?`
- 017: `a syringe of liquid fire` · `kept the boy’s brain oxygenated`
- 089: `one of the self-tightening tourniquets` · `the oxygenating potion` · `the syringe of glowing orange liquid`

Keep: Same nouns for each item in 6, 17, 89. In 6 "one of my classmates" starts neutral and turns to "her" in the same sentence; keep that order.

Polish: samozaciskająca się opaska uciskowa | strzykawka z płynnym ogniem | natlenienie / eliksir natleniający | apteczka uzdrowiciela | Dlaczego nie byłeś gotów? [006, 017, 089, 115. In 006 „Jedną z osób z mojej klasy” stays neutral before „jej”.]

### C32. Father's rock

Places:
- 017: `was your father’s rock` · `keep it close about your person at all times` · `I can’t think of a reason, actually` · `Transfigure the rock into a ring`
- 030: `to Transfigure his father’s rock` · `the steel ring on his left hand’s pinky finger`
- 043: `un-Transfigured his father’s rock`
- 070: `he gave me this big rock and told me it had belonged to my father`
- 089: `the rock expanded back into its old form`
- 091: `do you have the rock?`
- 094: `That’s my father’s rock`
- 097: `I had a weapon which Dumbledore gave to me`

Keep: One plain noun throughout, heavy and useless in 17, never gem-like. It must not be confused with Kamień Filozoficzny or Kamień Wskrzeszenia: lower case, always with „ojca” (arc readers differ: „kamień” or „głaz”; decide with the pet rock). In 97 it is only „broń” in dialogue.

Polish: kamień twojego ojca / kamień ojca | pierścień [Lower case „kamień”; „szary głaz” only as a description (043, 094). His ring is „pierścień” everywhere, also in 017. 097 only „broń”.]

### C33. The pet rock

Places:
- 006: `I had a pet rock once. It died.`
- 033: `remember what happened to our pet rock?`
- 119: `I smashed a rock that was on your windowsill` · `the one who killed my pet rock`

Keep: A deadpan joke with a 113-chapter fuse. One noun and an animal verb („zdechł”), then „zabił mój kamień” in 119. Never say who or how in 6 or 33. If possible the same noun as father's rock: both come from Dumbledore.

Polish: kamień do towarzystwa; „Zdechł.” | zabił mój kamień do towarzystwa [006, 033, 119. Father's rock is a different object: „głaz”. No hint of who or how in 006 and 033.]

### C34. Hermione's body: two rings

Places:
- 084: `also a toe-ring with an emergency portkey`
- 091: `noting the emptiness of the setting` · `Carrying something large Transfigured into something small` · `voice still odd`
- 093: `body was missing`
- 094: `his hands momentarily fiddling beneath the covers` · `It is no longer a clear diamond. It is brown` · `The empty ring went back on his finger.` · `take off the toe-ring that was his emergency portkey` · `the magic radiating from the toe-ring was indeed the magic of a portkey`
- 104: `the tiny jewel in the ring on his hand and the other one`
- 105: `I expect you Transfigured Granger’s remains into the ring itself` · `challenge him on the steel ring` · `It was a lie, for once`
- 111: `took off the toe-ring that was Hermione Granger`

Keep: Two fixed, distinct names: hand ring and toe-ring (84, 94, 111). In 94 the toe-ring is a dull item in a list; Harry's flat "No"s stay flat. In 104 "the other one" is the other Transfiguration: „i tę drugą”, no object named. 93 is passive: no „ktoś ukradł”.

Polish: pierścień (on the hand) | pierścionek na palec u nogi (toe-ring) | ciało Hermiony Granger zniknęło | i tę drugą [Never swap pierścień and pierścionek. 094: the toe-ring stays a dull item in a list. 104: do not name the second Transfiguration. 093: no thief.]

### C35. The ring and the emerald

Places:
- 105: `steel ring`
- 111: `the little jewel on Harry’s steel ring`
- 112: `The steel ring upon his left pinky finger`
- 115: `holding the tiny green emerald`
- 118: `a tiny emerald glowed bright beneath the morning sun` · `wherever, he is now` · `Professor Quirrell wasn’t all gone`
- 119: `silently pointed to the emerald on his ring`

Keep: 118 is quiet irony: Oliver speaks of the dead man and the narrator shows the emerald. Do not explain; „gdziekolwiek teraz jest”, not „w niebie”.

Polish: stalowy pierścień | maleńki (zielony) szmaragd | gdziekolwiek, teraz jest [118: keep the sobbing commas and add no explanation; the next line shows the emerald.]

### C36. The Cloak and its loan

Places:
- 014: `Your father lent it to me to study shortly before he died` · `not merely invisible`
- 017: `like a song forever being sung` · `hide the wearer from the gaze of Death himself`
- 056: `the Cloak kept you` · `the gaze of Death himself` · `had only loaned his Cloak, not given it`
- 072: `I do not give you, but loan you, my cloak, unto Hermione Jean Granger. Protect her well.` · `like she heard a song being sung, ever so faintly`
- 109: `fuliginous`
- 119: `it was like he heard a song`
- 122: `I do not loan you, my Cloak, but give you, unto Hermione Jean Granger. Protect her well for evermore.` · `It’s singing to me.` · `This is the True Cloak of Invisibility` · `fuliginous`

Keep: 72 and 122 are exact mirrors: only give/loan swap, a capital C and "for evermore". Harry speaks TO the Cloak, "her" is Hermione; both are feminine in Polish, so use a vocative („Peleryno”). „Pożyczyć” against „dać” already in 56. "Hidden" against "invisible" are two different words (14, 56). „Sama Śmierć” in 17 and 56. One rare adjective for "fuliginous". One noun for "song".

Polish: Nie oddaję cię, lecz użyczam, moja peleryno, Hermionie Jean Granger. Strzeż jej dobrze. | Nie użyczam cię, lecz oddaję, moja Peleryno, Hermionie Jean Granger. Strzeż jej dobrze po wsze czasy. | tylko użyczył swojej Peleryny, nie oddał jej | użyczył mi jej do zbadania | w ukryciu / ukryty (hidden), niewidzialny (invisible) | przed wzrokiem samej Śmierci | czarny jak sadza (fuliginous) | pieśń [072 and 122 are mirrors: same word order, only użyczam/oddaję swap, plus the capital P and „po wsze czasy”. użyczyć also in 014 and 056. Ordinary „pożyczać” stays in 072 after the vow.]

### C37. The Santa Claus notes

Places:
- 014: `Your father lent it to me to study shortly before he died` · `I confess that I have received much good use of it` · `he would never let it escape his grasp until the day he died`
- 017: `never let it escape his grasp`
- 021: `Santa Claus` · `Dumbledore only pretends to be insane` · `Your father was no match for you.`
- 063: `Santa Claus` · `A little bird told me` · `tear in half the King of Hearts` · `If I stood in Dumbledore’s place, I might well do the same.`
- 065: `it did not \emph{explicitly} say that the portkey would take him`
- 072: `It wasn’t from Santa Claus, was it?`
- 079: `signed ‘Santa Claus’` · `did you leave those notes under Mr~Potter’s pillow?`

Keep: The writer is Dumbledore, speaking of himself in the third person. No gender anywhere: avoid „otrzymałem”, „myślałem”; people speak of „ktoś”, „nadawca”. The 14 sentence is quoted in 17. "A little bird" is Fawkes: keep a bird. 63 never says that the card leads to the Institute; 65 depends on that gap.

Polish: Święty Mikołaj | nie wypuściłby go z rąk | Pewien ptaszek wyćwierkał mi | przedrzyj na pół króla kier [The writer shows no gender in 014, 021, 063: no past tense or adjective about himself. Ty, Ci, Twój are capitalised in all three notes, as in Dumbledore's letters of 119. 063 never says where the card leads.]

### C38. The notes signed "S"

Places:
- 071: `Then her ears caught up with the words`
- 072: `Potions classroom—S.` · `whoever had cast the tripping Jinx on her` · `I guess someone thought they were being funny`
- 076: `why} you were helping her` · `after what you did to Granger in the Great Hall`
- 079: `signed only with an elaborate ‘S’` · `I did not send them` · `does not seem to me like the act of a villain` · `the Potions Master left to report the failure of his mission`
- 086: `I learned something that made me worry`
- 091: `put the notes under Miss~Granger’s pillow`

Keep: Snape. A lone „S”, no gendered verb in the note. „Święty Mikołaj” also begins with Ś/S, enough for Harry's confusion. In 72 the caster of the Jinx is not hinted at; watch the small clap just before.

Polish: — S. | ozdobną literą „S” [No gendered verb in the note. 072: „tego, kto w ogóle zaczął”, no hint at the caster of the Jinx.]

### C39. The forged note of 104

Places:
- 091: `I’ve wandered into a bloody stupid fantasy novel`
- 104: `Beware the constellation,` · `and help the watcher of stars.` · `Pass unseen by the life-eaters’ confederates,` · `Six, and seven in a square,` · `in the place that is prohibited and bloody stupid` · `there was a constellation named Draco` · `You encode 6:49 as ‘six, and seven in a square’` · `The note I sent myself said to help the watcher of stars` · `It was parchment instead of the Muggle paper`

Keep: Fix the lines once; the chapter quotes them back. The note sounds slightly wrong for Harry; never signal it. The constellation is Smok in Polish: say „gwiazdozbiór, który nazywa się Draco” in the explanation, not „Strzeż się Smoka” in the note. "Six, and seven in a square" must read as a place and as 7². "Prohibited" should first suggest the Forbidden Forest, then the corridor.

Polish: Strzeż się gwiazdozbioru / i pomóż obserwatorowi gwiazd. | Przemknij niewidziany przez sprzymierzeńców życiożerców, / przez mądrych i tych, co chcą dobrze. | Sześć, i siedem w kwadracie, / w miejscu, co zakazane i cholernie głupie. | „Miejsce, co zakazane” | gwiazdozbiór, który nazywał się Draco [104 quotes the note many times: change all quotes or none. No „Smok”. 091 has „cholernie głupią powieść fantasy”.]

### C40. Quirrell's plan at the final game: distraction

Places:
- 090: `the troll was but a distraction`
- 104: `makes for the best distraction` · `a \emph{disturbance}`
- 110: `I suppose my little distraction was for naught` · `You killed Master Flamel for a distraction?`

Keep: One word for "distraction" in 90, 104, 110; "disturbance" is a different, vaguer one.

Polish: odwrócić uwagę / odwrócenie uwagi / manewr dla odwrócenia uwagi | zamieszanie (disturbance) [090, 104, 110 share „odwrócić uwagę”. 088 may keep „dywersja”, tied by „od czego miała ona odwracać uwagę”. „Zamieszanie” only for the vaguer word.]

### C41. The holder of the Stone: Perenelle behind "Flamel"

Places:
- 061: `Flamel assures me`
- 077: `the hoarded lore of Flamel himself`
- 084: `I asked as much of Flamel`
- 102: `Stone’s supposed maker was not one who made it` · `One who holds it now, was not born to name now used` · `One who holds Stone is repository of much lore`
- 108: `a witch named Perenelle` · `assumed the guise and name of Nicholas Flamel` · `drop of her hoarded lore`
- 109: `Master Flamel has kept it safe`
- 110: `I did not kill the one you know as Flamel` · `He was the library of all our lore!`

Keep: Quirrell never gives a gender: „osoba, co strzeże Kamienia”, „osoby, którą znasz jako Flamela”. Dumbledore, who is deceived, always says "he". One word for "lore", with "hoarded" in 77 and 108.

Polish: zazdrośnie strzeżona wiedza (hoarded lore) | Kto dzierży Kamień | osoby, którą znasz jako Flamela [Quirrell never gives the holder a gender in 102 and 110. Dumbledore always says he. hoarded lore: 077 and 108.]

### C42. What the Stone does

Places:
- 015: `Transfiguration is not permanent!`
- 087: `not because there’s a single magical discovery that would produce both of those effects` · `It’s not a \emph{secret}.`
- 105: `It can make Transfigurations permanent.` · `I can stop that spell using the Stone`
- 108: `Stone of Permanency`
- 115: `Stone of Permanency`
- 119: `the Stone made one Transfiguration permanent`

Keep: Added link. In 87 Harry scoffs that gold and eternal life cannot come from one discovery; 105 names it: permanent Transfiguration. „Trwała / trwałość” is reserved from 15 on for this. 87 must stay a confident joke, with "single discovery" intact.

Polish: Transmutacja nie jest trwała | jedno magiczne odkrycie | utrwalać transmutacje | Kamień Trwałości [trwały / utrwalać / trwałość is reserved for this thread. 087 stays a confident joke.]

### C43. The rules of Transfiguration

Places:
- 014: `one kilogram of antimatter`
- 015: `I will never Transfigure anything into a liquid or gas` · `anything that looks like food or anything else that goes inside a human body` · `that is to be burned because it could make smoke` · `If I am not sure whether a Transfiguration is safe`
- 018: `supposed to Transfigure things that were to be burned`
- 023: `the rule against Transfiguring things to be burned`
- 028: `I will never Transfigure anything into liquid or gas` · `anything that looks like food or anything else that goes inside a human body`
- 114: `One cubic millimetre of antimatter`

Keep: A school chant in short first-person oaths; copy 15 into 28. The antimatter joke of 14 returns seriously in 114.

Polish: Nigdy nie będę transmutować niczego w ciecz ani w gaz. | Nigdy nie będę transmutować niczego w coś, co wygląda jak jedzenie, ani w nic innego, co trafia do ludzkiego ciała. [028 copies 015. The infinitive keeps the oath free of gender. antymateria in 014 and 114.]

### C44. Partial Transfiguration and the black thread

Places:
- 028: `connected by a long black thread` · `carbon nanotubes` · `Things were made of atoms.` · `Harry didn’t see any reason why it would be unsafe the other way around` · `It may prove to be your critical advantage, Harry` · `do not tell anyone else`
- 104: `growing out the lead first`
- 114: `Voldemort didn’t know about partial Transfiguration` · `couldn’t be Transfigured` · `braided carbon nanotubes` · `black threads already in the form of nanotubes`

Keep: „Częściowa transmutacja”, „nanorurki węglowe” and the failed attempt on air must match in 28 and 114. 104 plants control over the ORDER in which a shape grows: do not shorten it. In 28 do not reveal the friend's sex before Dumbledore names her.

Polish: częściowa transmutacja | nanorurki węglowe | czarna nić / nitka | najpierw wyrastał grafit [104: keep the order graphite, wood, eraser. 028: „jeszcze komuś z uczniów”, no sex before Dumbledore names her.]

### C45. The Swerving Stunner

Places:
- 086: `Stuporfy!` · `the incantation sounds very close to ‘Stupefy’` · `turns in mid-air and heads straight for the target` · `none of us talk about his special move`
- 114: `Stuporfy!` · `secret Swerving Stunner turned in mid-air and slammed into Voldemort`

Keep: It is also the "word" screamed in 1. The deformed spell must look like a misprint of canon „Drętwota” and be identical in both chapters (proposal: „Drętwrota!”). Do not leave "Stuporfy" beside „Drętwota”. Fix the hex's name too.

Polish: Drętwolta! | Drętwota | Zwrotny Oszałamiacz | zawraca / zawrócił w powietrzu [Looks like a misprint of Drętwota; same in 086 and 114. „zawrócić w powietrzu” links plant and payoff.]

### C46. "I'm not serious" = "I'm not Sirius"

Places:
- 058: `I’m not serious, I’m not serious, I’m not serious` · `endless dead mutter` · `hovering before the metal door`
- 119: `screaming about it over and over again until his voice wore out` · `An innocent man has been in Azkaban`

Keep: The prisoner is Pettigrew in Black's shape. It must sound like nonsense and, on rereading, like a denial of a name. Literal „nie żartuję / nie jestem poważny” kills it. Try a slurred „ja nie serio, ja nie serio…” (serio/Syriusz). Never print „Syriusz”, no note, no „więzień” or „męski głos”; keep Fawkes's refusal to leave the door. 119 does not quote the line, so 58 is free to choose.

Polish: Ja nie serio, ja nie serio, ja nie serio… [Do not correct to „nie żartuję”. serio is there for Syriusz. No name, note, „więzień” or „męski głos”; the phoenix refuses to leave.]

### C47. Black, Pettigrew and the family rat

Places:
- 006: `No-one has ever escaped from Azkaban, and I doubt that`
- 007: `Where’s the famous Weasley family rat?` · `Buried in the backyard`
- 029: `why you never ask the Weasleys about the family rat` · `sneaked around and found things out` · `not a double agent` · `a girl in Hufflepuff who’s a Metamorphmagus` · `he was standing there laughing in a street`
- 032: `at least you didn’t suggest getting them a pet rat`
- 038: `Sirius Black and Peter Pettigrew were secretly the same person?`
- 042: `I don’t know why Black went after Peter instead of running` · `They were lovers, weren’t they?` · `Something flickered in Remus’s eyes`
- 119: `Was Peter Pettigrew a secret Metamorphmagus?` · `sneaked around and found things out` · `not a double agent` · `surrounded by bodies, laughing` · `Sirius Black Confunded Peter Pettigrew`

Keep: Played as a crackpot theory, and its facts return almost word for word in 119: translate the pairs together. „Szczur”, never „Parszywek”. No „rzekomy Black”. The Quibbler headline stays absurd and exact. The stress in 6 is on "he": someone else will escape.

Polish: rodzinny szczur Weasleyów | szpiegiem Jasnej Strony | nie podwójnym agentem, po prostu kimś, kto węszył i dowiadywał się różnych rzeczy | tak naprawdę jedna i ta sama osoba [The spy sentence is the same in 029 and 119. „domowy szczur” only for pet rat (029). Never „Parszywek”.]

### C48. "A person by the name of Black"

Places:
- 027: `somewhere in Azkaban was a person who was entirely innocent`
- 042: `There was no hint, no warning, we all thought`
- 051: `There is an innocent person in Azkaban` · `The one of whom I speak` · `who never once chose to serve the Dark Lord` · `There was no hint, no warning, we all thought` · `A person by the name of Black` · `that I was talking about Bellatrix`
- 054: `Only time for one desperate wish that an innocent man should not die`
- 119: `An innocent man has been in Azkaban`

Keep: Harry means Sirius, Quirrell means Bellatrix. Until the last line everything must fit a man or a woman: „osoba” with feminine agreement throughout, never „człowiek”, „więzień”, „kobieta”. The 42 sentence is quoted word for word in 51.

Polish: niewinna osoba | Osoba o nazwisku Black | Nie było żadnej wskazówki, żadnego ostrzeżenia, wszyscy myśleliśmy… [051: „osoba” with feminine agreement until the name Bellatriks; no człowiek, więzień, kobieta. The last sentence is word for word the same in 042 and 051.]

### C49. Nobody has ever escaped from Azkaban

Places:
- 006: `No-one has ever escaped from Azkaban`
- 027: `that place from which no-one had ever escaped`
- 051: `no-one has ever escaped from Azkaban`
- 053: `no-one had ever escaped`
- 061: `Bellatrix Black having escaped from Azkaban`
- Term also in: 079

Keep: One sentence: „Nikt nigdy nie uciekł z Azkabanu”.

Polish: nikt nigdy nie uciekł z Azkabanu [Same words in 006 (twice), 027, 051, 053. 006: stress on „on”.]

### C50. Why Quirrell wanted Bellatrix: the wand and the grave

Places:
- 051: `most terrible want of your help`
- 053: `under the tombstone to the right of your father’s grave` · `I took it from the Potters’ house and hid it`
- 059: `to a certain grave` · `the flesh of the Dark Lord’s most faithful servant` · `the blood of the Dark Lord’s greatest foe`
- 060: `some part of the lost lore of Slytherin` · `Call it a whim`
- 061: `the flesh of his servant, willingly given; the blood of his foe, forcibly taken; and the bone of his ancestor, unknowingly bequeathed`
- 108: `Finding out where Bellatrix had put my wand` · `take that wand to a certain graveyard` · `a certain portion of her`
- 112: `holding a human arm, severed near the shoulder`
- 119: `thin witch missing her left arm`

Keep: In 53 she tells Harry where the wand is while the real owner listens; the narration must not underline it. „Pewien grób” stays vague in 59 and 108. The ritual echoes Polkowski (HP4): „kość ojca, dana nieświadomie; ciało sługi, dane z ochotą; krew wroga, odebrana siłą”; HPMOR has *ancestor*. Do not say „ręka” before 112, and there give no owner or sex.

Polish: ciało sługi, dane z ochotą; krew wroga, odebrana siłą; i kość przodka, dana nieświadomie | pewien grób | pewien cmentarz | pewna jej część [061 follows Polkowski in HP4, with przodek for ojciec. No „ręka” before 112; there no owner or sex.]

### C51. One of two people

Places:
- 059: `One of two people` · `If the first, then we are in trouble` · `we are all in far greater trouble`
- 061: `I can think of only two wizards` · `Harry James Potter-Evans-Verres`

Keep: The second suspect is Harry. „Jedna z dwóch osób… jeśli pierwsza… jeśli druga”; no „człowiek”, „dorosły”, „czarodziej” in 59.

Polish: Jedna z dwóch osób | Jeśli ta pierwsza… Jeśli ta druga… [059: only „osoba”; no wizard, man or adult. 061 may say „dwóch czarodziejów”, as the source does.]

### C52. How many people is he

Places:
- 035: `a mask behind the mask`
- 059: `How many different people are you, anyway?` · `I cannot say that I bothered keeping count` · `You’re not Mister Jaffe`
- 063: `How many different people are you, anyway?` · `I cannot say that I bothered keeping count` · `Jeremy Jaffe`
- 086: `a mask behind the mask`
- 108: `I have put on more faces than I bothered counting`

Keep: 63 quotes 59 word for word; „Ile osób w panu siedzi?” gives possession away. One wording for "a mask behind the mask" in 35 and 86, one verb for "bothered counting".

Polish: Iloma różnymi osobami pan właściwie jest? | Nie powiem, żebym zadawał sobie trud liczenia. | Przybierałem tyle twarzy, że nie zadawałem sobie trudu liczenia. | maska pod maską [063 quotes 059 word for word; 108 echoes „trud liczenia”. „maska pod maską” in 035 and 086.]

### C53. Playing the hero: the false Monroe

Places:
- 060: `It has sometimes amused me to play the part of a hero` · `Who knows but that You-Know-Who would say the same`
- 068: `I thought, once, that I knew such a man, but I was mistaken`
- 084: `gratitude is fleeting` · `any lasting gratitude` · `I was going to be a hero, once` · `there was a man who was hailed as a saviour` · `that one realized he might do better` · `went off to do something else I found more pleasant` · `leave to that man all burdens` · `I would believe that man died years ago` · `Born 1927, entered Hogwarts in 1938` · `disappeared while visiting Albania`
- 086: `never came back from Albania?` · `he went too far over the top in setting up his new identity` · `someone else pretending to be David Monroe pretending to be Quirinus Quirrell`
- 092: `Has your confederacy deduced who I really am?` · `I am David Monroe, who fought Voldemort`
- 104: `playing both sides of the Wizarding War`
- 108: `They wept tears of gratitude for me` · `both David Monroe and Lord Voldemort` · `I never tried to play the hero, just to see how it would feel` · `making the game less pleasant for me` · `Step into the role of a saviour out of plays`
- 117: `his true name was David Monroe`
- 122: `he said he’d been a hero once`

Keep: 84 slides between "I" and "that man": copy every switch and do not repair it. The name Monroe is not given in 84. The enemy there is „czarnoksiężnik”, never „Czarny Pan”: he played both parts. One phrase for "play the hero" (60, 108), one noun for "saviour" and one for "gratitude" (84, 108), one adjective for "pleasant". The witnesses of 117–119 still believe in Monroe.

Polish: odgrywać / odegrać rolę bohatera | zbawca | wdzięczność | przyjemniejszy / psuł mi przyjemność z gry | czarnoksiężnik [084: keep every switch between I and „ten człowiek”; no name Monroe and no „Czarny Pan” there. Decline: Davida Monroe’a, Davidem Monroe’em, ród Monroe’ów.]

### C54. The next Dark Lord and the dojo

Places:
- 019: `wanted to be the next Dark Lord when` · `when \emph{I} was a Dark Lord` · `another would-be student came to that hidden place` · `The Master told him he had no patience` · `You have no patience.`
- 020: `His goal was to learn martial arts` · `the mind of my child self`

Keep: Every sentence is defensible: „kolejny chętny” is enough, never „inny człowiek”. "You have no patience" matches the Master's reported words. „Jakiś / kolejny Czarny Pan” (a type) must be told apart from „Czarny Pan” (Voldemort).

Polish: następny Czarny Pan | jeszcze jeden kandydat na ucznia | nie ma cierpliwości / Nie ma pan cierpliwości. [019: Harry hears the Master's words, so the verb must match. No „inny człowiek”.]

### C55. Slytherin's Monster and the Dark Lord's rules

Places:
- 019: `was number two`
- 020: `thirty-seven items on the list` · `violate rule two`
- 049: `What were the Dark Lord’s parting words to Slytherin’s Monster?` · `Rule Twelve` · `Never leave the source of your power lying around` · `number thirty-four: Become Animagus` · `In the end it is only a guess`
- 090: `Rule Eight`
- 108: `beneath the eyes of Slytherin’s basilisk` · `interdicted secrets to which Slytherin’s Monster gave me keys` · `Rule Ten`
- 112: `Thirty-seven pops`
- 113: `thirty-seven skull masks`

Keep: He remembers, he does not guess: keep his third person and conditionals. No „bazyliszek” in 49. One noun for all numbered rules, and the number 37 everywhere.

Polish: zasada (numer dwa, dwunasta, ósma, dziesiąta) | trzydzieści siedem | Potwór Slytherina [One noun for all rules; 37 in 020, 049, 112, 113. No „bazyliszek” in 049; he only guesses.]

### C56. Merlin's Interdict and one living mind

Places:
- 023: `from one living mind to another` · `There’s something called the Interdict of Merlin`
- 049: `bypass the Interdict of Merlin` · `from one living mind to another`
- 102: `from one living mind to another`
- 108: `interdicted secrets`
- 119: `The Line didn’t let you bypass the Interdict of Merlin either`

Keep: Added link. "From one living mind to another" is the legal formula of the Interdict: identical in 23, 49, 102. „Interdykt” and the adjective in 108 share a root.

Polish: z jednego żywego umysłu do drugiego | Interdykt Merlina | sekrety obłożone interdyktem [Formula identical in 023, 049, 102. 108 keeps the root interdykt.]

### C57. Dumbledore's wand

Places:
- 043: `His long black wand`
- 056: `his long black wand`
- 057: `his fifteen-inch wand of unidentifiable dark-grey wood` · `I’m invincible`
- 077: `Grindelwald possessed an ancient and terrible device` · `his long dark-grey wand` · `a wand of dread power`
- 080: `His left hand holds a short rod`
- 094: `his long dark-grey wand`
- 110: `his long, dark-grey wand` · `a short rod of dark stone` · `threw these both violently aside`
- 122: `gazed again at the dark-grey wood` · `made its holder invincible`

Keep: It is the Elder Wand. Never „Czarna Różdżka” or „czarny bez”: „długa, czarna różdżka”, with words between. "Invincible" is literally true: same adjective in 57 and 122. "Device" is neutral. The rod is the Line of Merlin: describe it alike in 80 and 110. He throws both clear („odrzucił”), so Harry inherits them.

Polish: długa, czarna różdżka | długa, ciemnoszara różdżka | niezwyciężony | narzędzie (Grindelwald's device) | krótki pręt | odrzucił od siebie [Never „Czarna Różdżka” before it is named. niezwyciężony in 057, 077, 122. The Line of Merlin is „atrybut”, not „insygnium”, which would suggest a Hallow.]

### C58. A device and a ritual nobody will name

Places:
- 039: `his immortality was born of a ritual terrible and Dark` · `poor sweet Myrtle, who died for it`
- 079: `there is usually a device, of that Dark Lord` · `would not speak that word in front of Harry` · `that thing which Voldemort desires` · `It belongs to another, and is held here by`
- 086: `what the horcrux looked like`
- 102: `Horcrux. It requires a death`
- 108: `using the death of Abigail Myrtle`

Keep: Harry first hears „horkruks” in 86. In 79 keep „przedmiot”, „ta rzecz”, „do kogoś innego”. Use one Polish name for Myrtle in 39 and 108 (canon Marta).

Polish: przedmiot wielkiej mocy | ta rzecz | biedna, słodka Marta [079 and 086 share „przedmiot (wielkiej mocy)”. Harry first hears „horkruks” in 086. Myrtle = Marta in 039, 049, 108, 110.]

### C59. Roger Bacon's diary

Places:
- 026: `the diary of Roger Bacon` · `You could toss this diary in a fireplace and it would emerge unscathed` · `That of a famous person`
- 037: `the experimental diary of Roger`
- 111: `Do you still have the diary I gave you, boy?` · `the diary would emerge` · `Diary was exactly what it seemed, a gift meant to seduce you to my side.`
- 112: `the diary of Roger Bacon flew to him`
- Term also in: 027

Keep: „Dziennik” everywhere (it echoes Riddle's diary; the false scent is intended). In 26 a harmless boast; same verb phrase in 111. No „zaklęty”, „niezniszczalny”.

Polish: dziennik Rogera Bacona | wyszedłby z tego bez szwanku / wyjdzie bez szwanku z ognia [026 and 111 share „bez szwanku”. No „zaklęty”, no „niezniszczalny”.]

### C60. The Resurrection Stone, the tea saucer and the ring half remembered

Places:
- 026: `a peculiar ring you saw on the finger of a man you met only once`
- 039: `a triangle, with a circle drawn inside, and a line dividing them both`
- 040: `drew on his saucer the symbol` · `Not that I can recall` · `I fear we shall have to cut short today’s visit` · `That is the Resurrection Stone?`
- 056: `a peculiar ring you saw on the finger of a man you met only once…`
- 108: `one finger drawing wetness on a tea-saucer` · `I learned where to find the Resurrection Stone`

Keep: His denial is natural but hedged: „O ile sobie przypominam, nie”, not „nigdy nie widziałem”. The sudden end of the outing gets no reason. Same „spodek” in 40 and 108; "stone", never "ring", in 40. Added link: 56 quotes 26 while Harry gropes for a memory: identical.

Polish: osobliwy pierścień, który widziało się na palcu człowieka spotkanego tylko raz | Nic takiego sobie nie przypominam | spodek [056 quotes 026 exactly. 040: he denies only remembering; „kamień”, never „pierścień”.]

### C61. Lucius thinks Harry is Voldemort

Places:
- 038: `Is that your pose, then` · `If my suspicions are true` · `to understand whose interest was being served` · `My son is my heart`
- 047: `threatened to throw away all his other plans to take vengeance on me`
- 063: `I know it was you.`
- 080: `You should know that full well` · `as you lied to my son!`
- 097: `I’m not You-Know-Who, like you thought I was` · `which would account for her power`

Keep: They talk past each other; never name the subject or fill in objects. 63: bare „Wiem, że to byłeś ty”, no vocative. „Zemsta” and „Lucjusz” recur. Harry's bare „Lucjuszu” (38, 80) is a master's address to a servant: do not normalise it.

Polish: Wiem, że to byłeś ty. | Lucjuszu | zemsta / zemścić się [063: no vocative. Harry's bare „Lucjuszu” in 038 and 080 stays. Do not name what they misunderstand.]

### C62. Who burned Narcissa

Places:
- 022: `they’d lost, what if it had all been for`
- 023: `Draco would sooner have been burned alive`
- 047: `Dumbledore burned her to death in her own bedroom` · `whoever actually did kill Narcissa` · `Condition three is that Narcissa has to have been` · `was tricked somehow into doing it` · `got her own hands dirty`
- 080: `Confess your own crime to the Wizengamot, as you confessed it to me`
- 082: `That was when you burned Narcissa Malfoy alive in her own bedroom` · `To that question only a fool would say yea or nay` · `What matters is that the Death Eaters believe I killed her`
- 085: `Dumbledore hadn’t \emph{actually} confessed` · `maybe-done to Narcissa` · `never dirtied her own hands` · `if the killer hadn’t been tricked` · `were all the conditions Harry could remember making`
- 120: `Are you Nancy Manson?` · `Lucius?” she whispered` · `If you were a good person who never killed or lied, but you had to do one or the other, which would be worse?`
- 121: `Narcissa/Nancy`

Keep: She is alive. Every claim stays hearsay; no „zwłoki”, no witness. Dumbledore never says „zabiłem ją”: 85 analyses that evasion, 120 depends on it. 23 is literal burning, not another idiom. One idiom for "dirty hands" and one verb for "tricked" in 47, 82, 85. In the last scene of 120 only "she" until the door; „Lucjusz?” in the nominative.

Polish: spalił ją żywcem w jej własnej sypialni | ubrudzić sobie ręce | oszukać | przyznać się | Lucjusz? [„przyznać się” links 080 and 085; 082 never says „zabiłem ją”. 120: „Lucjusz?” in the nominative, only „ona” until the door.]

### C63. Aberforth and the ransom

Places:
- 018: `since the day his brother died`
- 047: `Dumbledore murdered his little sister`
- 062: `I have taught him that I do not give in to blackmail` · `The Death Eaters learned, toward the end of the war, not to attack the Order’s families.`
- 082: `You ransom Aberforth, you lose the war`
- 109: `Dumbledore’s image of Aberforth` · `Ariana`
- 110: `I would give you nothing for any hostages you had taken` · `Allow me to introduce you to my hostage`
- 111: `the piece you gave up everything to save was already in my possession`

Keep: 18 says „od dnia śmierci brata” and no more: no name, no „zamordowany”. Aberforth is dead here; not an error. 62 states and does not explain. 110: plural hostages, then a singular shock; do not hint at who it is.

Polish: od dnia śmierci jego brata | nic by ode mnie nie dostał / nic ode mnie nie dostaniesz | zakładnik [018: no name, no murder. 062 and 110 share „nic ode mnie”. 110: plural zakładników, then the singular.]

### C64. Azkaban: the voice behind the door

Places:
- 055: `No, I didn’t mean it, please don’t die!` · `I can’t remember my children’s names any more` · `don’t go, don’t take it away, don’t don’t don’t`
- 060: `No, I didn’t mean it, please don’t die`
- 063: `No, I didn’t mean it, please don’t die`
- 085: `No, I didn’t mean it, please don’t die!` · `Don’t take it away, don’t don’t don’t`

Keep: Freeze one text for 55, 60, 63, 85: short, speakable, feminine speaker („nie chciałam”), addressee of unknown sex („nie umieraj”).

Polish: Nie, ja nie chciałam, proszę, nie umieraj! | nie zabieraj tego, nie, nie, nie… [Identical in 055, 060, 063, 085 (060 ends in …). Feminine speaker, addressee of unknown sex.]

### C65. Harry forgets the Patronus

Places:
- 054: `(Even then it might not have been too late.)` · `(The last seconds ticked away.)` · `(And then it was already too late.)`
- 055: `he’d forgotten to recast the Patronus Charm`

Keep: The brackets are a countdown. The cause is named only just before the third; do not mention dementors earlier.

Polish: (Nawet wtedy mogło jeszcze nie być za późno). | (Upływały ostatnie sekundy). | (A potem było już za późno). [054: full stop after the bracket, as elsewhere in the book; a countdown. No dementors and no Patronus before the paragraph just above the third line.]

### C66. The Killing Curse in Azkaban: bluff or murder

Places:
- 054: `Surrender`
- 055: `Professor Quirrell had to know I would turn against him`
- 058: `Knew he would dodge`
- 060: `you might bluff using a Killing Curse`
- 101: `it is useful to know some green stunning hexes`
- 102: `Requires true hate to cast` · `was that lie?` · `What is deadlier than hate, and flows without limit?` · `Indifference` · `they would…get bored`
- 106: `with a real Avada Kedavra, not a fake one`

Keep: In 54 the reader must believe in the murder. In 102 ask „Co jest…”, never „jaka / która”: the answer „obojętność” is feminine. Boredom in the same scene is a clue: keep „znudzić się”.

Polish: mordercze zaklęcie | blefować za pomocą morderczego zaklęcia | kilka zielonych zaklęć oszałamiających | Co jest bardziej śmiercionośne niż nienawiść i płynie bez ograniczeń? | Obojętność | w końcu by ich to… znudziło | prawdziwym zaklęciem Avada kedavra, nie udawanym [054 stays a real killing for the reader. 102 asks „Co jest”, never „jaka/która”. Keep the boredom.]

### C67. The centaur is dead

Places:
- 101: `acceptable to kill non-human creatures` · `it is useful to know some green stunning hexes` · `The horse-form wasn’t breathing` · `And the centaur rose, eyes blank, breathing once more` · `moving in strange synchrony`
- 106: `Inferius` · `its six eyes dull and blank` · `he’d seen and sensed this procedure before` · `He hadn’t even learned the centaur’s name`

Keep: Quirrell never says that it lives. „Podniósł się”, not „ocknął się”, „ożył”; the same adjective for the eyes in 101 and 106. Never name him (probably Firenze, who "went back to sleep" in 85).

Polish: Końskie ciało nie oddychało | centaur podniósł się, z pustymi oczami, znów oddychając | poruszały się dziwnie równo | zmętniałymi, pustymi oczami | takie czary kiedyś widział i wyczuwał [101: no „ożył”, „ocknął się”. „Puste oczy” must stand in both 101 and 106. The centaur has no name.]

### C68. The stars and the centaur's warning

Places:
- 085: `time to shift in their constellations` · `tilting the stars a little in his vision`
- 101: `The stars themselves proclaim your innocence` · `soon the skies will be empty` · `sworn not to set ourselves against the heavens’ course`
- 119: `though the stars should die in heaven`

Keep: Warnings about the second prophecy that Harry misses. „Niebo opustoszeje”, with no word of destruction; in 85 nobody tears or breaks stars. The oath parodies canon (HP1): „Nie możemy sprzeciwiać się wyrokom nieba”.

Polish: Same gwiazdy, jak na ironię, głoszą twoją niewinność | niebo wkrótce opustoszeje | zostaliśmy zaprzysiężeni: nie możemy sprzeciwiać się wyrokom nieba | choćby gwiazdy na niebie pogasły [101: no word of destruction. The oath copies HP1 (Zakała). 119 keeps „gwiazdy na niebie”, as in the prophecy.]

### C69. Unicorn's blood

Places:
- 100: `The power of unicorn’s blood is to preserve your life for a time` · `Because there are permanent side effects`
- 101: `slain to save oneself`
- 102: `to slay something innocent to save oneself, that is a very grave sin` · `after drinking his unicorn’s blood in May`
- 111: `Power of unicorn’s blood to preserve life` · `Unicorn’s blood has side effects—` · `had spare unicorn left over, might as well use`
- 122: `my teeth being pearly white` · `alicorn} my fingernails are made of?`

Keep: Added link: what Quirrell drinks in 100 becomes Hermione's gift in 111 and her joke in 122. Same verb "preserve life", same "side effects", same „alikorn” as Hagrid's unicorn in 100. Canon base (HP1): „zabije coś niewinnego i bezbronnego”.

Polish: moc, która (na pewien czas) zachowuje życie | skutki uboczne | krew czegoś niewinnego, co zabito, by ocalić siebie | zabić coś niewinnego, by ocalić siebie | alikorn [„coś niewinnego, by ocalić siebie” links 101 (twice) and 102. „Zachowuje życie” and „skutki uboczne” link 100 and 111.]

### C70. Lesath under the Cloak

Places:
- 027: `Help me, Lord` · `my life will be yours and my death as well` · `I’ll be your loyal servant forever`
- 063: `My life is yours, my Lord, and my death as well.` · `I was not involved in any way.`
- 092: `My lord, did I do the right thing` · `I will follow your orders if I can, my lord`
- 104: `Harry murmured to the empty air` · `murmured to the seemingly empty air` · `whispered Lesath Lestrange beneath Harry’s Cloak of Invisibility` · `Yes, my lord`

Keep: The first "empty air" in 104 looks like self-talk: no plural, no companion. „Mój panie” in 27, 63, 92, 104, as Death Eaters say it: not „lordzie”, not „Panie” as to God.

Polish: mój panie | moje życie będzie należeć do ciebie i moja śmierć także (027) | Moje życie należy do ciebie, mój panie, i moja śmierć także (063) | w puste powietrze (104, first) | w pozornie puste powietrze (104, second) | Nie byłem w to w żaden sposób zamieszany [104: the pair „puste” / „pozornie puste powietrze” is the payoff; no plural or companion in the first.]

### C71. Quirrell's cryptic farewell

Places:
- 058: `What do you mean, goodbye?` · `It is good to have the chance to say this much: goodbye`
- 095: `This is the last time that I shall be able to do this for you` · `Good—” and the Defence Professor hesitated.` · `Good day, Mr~Potter.`
- 110: `You mustn’t rescue me. Goodbye.`

Keep: In 95 he almost says goodbye and swaps it for an ordinary greeting with the same opening. „Żeg…” gives it away. Proposal: broken-off „Do…”, then „Dobrego dnia, panie Potter”.

Polish: żegnaj (058) | Do… — Dobrego dnia, panie Potter (095) | Do widzenia (110) [095: „Do…” must fit both „Do widzenia” and „Dobrego dnia”; never „Żeg…”.]

### C72. The exam that may come at any time

Places:
- 102: `Why did I assume the Muggle arts…must not be mine?`
- 103: `The only important test…may come at any time` · `That she was not told…that the exam was coming on that day` · `It is the same grade…that I received in my own first year` · `Harry had in fact exceeded the Defence Professor’s expectations`
- 113: `The Muggle Arts I have now learned of from you`

Keep: The murderer speaks of his victim: keep the exam metaphor whole, never „atak”. EE+ is also literal: canon „powyżej oczekiwań (P)”. "Muggle arts" one term.

Polish: mugolskie sztuki | Jedyny ważny test… może nadejść w każdej chwili | egzamin odbędzie się tego dnia | Powyżej Oczekiwań / wypadł powyżej oczekiwań [„Mugolskie sztuki” in 102 and 113, not „sztuki mugoli”. Keep the exam metaphor whole; never „atak”.]

### C73. The forbidden corridor and the mirror

Places:
- 012: `the third-floor corridor on the right-hand side` · `dangerous and potentially lethal traps`
- 017: `you don’t know the spell` · `Alohomora`
- 027: `quick trip to the magic mirror`
- 104: `The third-floor corridor, on the right-hand side.` · `dangerous and potentially lethal traps` · `magic mirror that would show your reflection`
- 109: `I didn’t know the spell` · `on the first Thursday of this year` · `who I’d just seen incinerate a chicken`

Keep: Dumbledore plainly invites them. Canon: „korytarz na trzecim piętrze, ten po prawej stronie”. 109 needs the Thursday, the spell and the chicken of 17.

Polish: korytarz na trzecim piętrze, ten po prawej stronie | niebezpiecznych i potencjalnie śmiercionośnych pułapek | magiczne zwierciadło | nie znasz zaklęcia Alohomora | podpalić kurczaka [104 copies 012. „Zwierciadło” also in 027, not „lustro”. „Podpalił kurczaka” in 017 and 109.]

### C74. The Mirror's inscription

Places:
- 109: `noitilov detalo partxe tnere hoc ruoy tu becafruoy ton wo hsi` · `the rune for noitilov` · `whether the ton wo was ruoy or becafruoy` · `Mirror of Perfect Reflection` · `Words of False Comprehension` · `trapped by Merlin’s method`
- 110: `Merlin’s old method of sealing`

Keep: Printed backwards: "I show not your face but your coherent extrapolated volition". Compose the Polish first, then reverse and break it oddly. Canon model: „Odbijam nie twą twarz, ale twego serca pragnienia”. The pieces quoted after it must be pieces of the Polish string, matched by function. Check by reversing. No footnote. Never „Ain Eingarp” here; „odbicie” serves the Mirror and the chapter title.

Polish: Zwierciadło Doskonałego Odbicia | ęlow ąnawolop artske ąnj óps ąwt zcel zrawtąwt ein maj ibdo | Słowa Fałszywego Zrozumienia | metoda Merlina [Reversal checked. Do not retype it; the pieces quoted after it (ęlow, ąnawolop-, artske, ąnj, óps, ein maj, ąwt, zrawtąwt) must stay pieces of it. No footnote.]

### C75. The Vow and what it takes

Places:
- 074: `The Unbreakable Vow requires three participants and three sacrifices.` · `they sacrifice that possibility of trust` · `they sacrifice that capacity for choice`
- 113: `The potential for trust must exist, to be sacrificed` · `the capacity for choice must also exist, to be sacrificed` · `not to destroy the world, to take no risks when it comes to not destroying the world` · `By my trust that I hold for you` · `it was just a thing-Harry-Potter-would-do` · `Like water flowing downhill`
- 114: `Vow does not oblige me to any positive action` · `Would need to awaken and consult girl-child friend. Vow requires.`
- 119: `Harry Potter would take no chances when it came to not destroying the world` · `It wasn’t a thing-Harry-Potter-would-do.` · `Like water flowing downhill, Harry Potter would take no chances`
- 122: `the Vow wouldn’t have stopped him`

Keep: Canon „Wieczysta Przysięga”; "sacrifice" = „poświęcić” in 74 and 113. Write the oath in 113 first and quote it after. The "trusted friend" has no sex in 113 („przyjaciel” generic). One hyphenated coinage and one simile; in 119 do not add the word „Przysięga”.

Polish: Przysięga Wieczysta | poświęcić | możliwość zaufania | zdolność wyboru | nie podejmować żadnego ryzyka, gdy chodzi o to, by świata nie zniszczyć | ktoś z przyjaciół, komu uczciwie się zwierzyłem (113: „komuś z przyjaciół, komuś, komu ufasz”; never „przyjaciel… on”: the friend will be Hermione) | coś-co-zrobiłby-Harry-Potter | Jak woda spływająca w dół (113), Tak jak woda spływa w dół (119) [113 is the source; 119 copies the simile, the coinage and the vow clause and does not name the Vow there.]

### C76. The Death Eaters' code names

Places:
- 113: `Mr~White` · `Mr~Grim` · `Mr~Honour` · `Mr~Counsel` · `Mr~Friendly` · `I came here in haste, forsaking` · `I fled from Britain in cowardly fear of him` · `You knew the boy’s forebears, did you not?` · `thirty-four-fold chorus`
- 117: `Thirty-seven bodies were found`
- 119: `the head and the body of Sirius Black`
- 120: `Mr~White was Lucius`

Keep: Translate the names and use the same „pan” + name in 120. Grim = Sirius: Polkowski's „ponurak” gives fans the same clue. White = Lucius: do not supply the object of "forsaking" and no word like „syn”. "Forebears" is not „ojciec”. The numbers must add up.

Polish: pan Honor (panie Honor) | pan Mecenas (panie Mecenasie) | pan Życzliwy (panie Życzliwy) | pan Biały (panie Biały) | pan Ponurak (panie Ponurak, pana Ponuraka) [„Porzucając…” in 113 has no object. „Przodkowie”, not „ojciec”. „Ponurak” is the canon clue. Numbers 37 and 34 stay.]

### C77. The faked end of Voldemort

Places:
- 115: `his wand in his right hand` · `maybe as loud as a sonic boom`
- 116: `Blood of his servants!` · `She whom Voldemort slew!` · `it looked like he was prodding at his forehead scar` · `It was Professor Quirrell’s last plot`
- 117: `All that remained of him was his hands clutched around Miss~Granger’s throat` · `Professor Quirrell died with his wand in his hand`
- 118: `If you don’t know, don’t just make stuff up.` · `It should have been true.`
- 119: `his head spontaneously fell off` · `the damage he’d done by picking at it yesterday until it bled`
- 122: `killed them all`

Keep: Harry acts; the narrator never winks. "Prodding" is the clue that the scar is faked: not „chwycił się z bólu”. "Plot" suits an intrigue and an epitaph. In 122 Hermione is wrong and Harry neither confirms nor corrects.

Polish: maca bliznę | Ta, którą Voldemort zgładził! | ostatni plan profesora Quirrella | dłonie zaciśnięte na gardle | Powinna być prawdziwa [116: the narrator never winks; „maca”, not „chwycił się z bólu”. „Plan”, not „intryga”, in both sentences of 116.]

### C78. "He knows"

Places:
- 121: `He knows.` · `the prophecy fulfilled by that story you recounted before the crowd` · `the last that anyone ever heard of Severus Snape` · `take a new name`

Keep: No object for "knows". The last line is final in form and open in fact: „nikt już nigdy nie usłyszał o Severusie Snapie”, not „nie zobaczył”.

Polish: On wie. | przyjmę nowe nazwisko | nikt już nigdy nie usłyszał o Severusie Snapie [„Wie” has no object. „Usłyszał”, not „zobaczył”.]

### C79. Hermione's horcrux and what Harry avoids saying

Places:
- 111: `It shall not kill him, as I promised you.`
- 112: `This is, indeed, horcrux of girl-child, my superior version.`
- 119: `She can’t die. I have her horcrux.`
- 122: `if not for Hermione having a horcrux` · `Harry didn’t nod, because that would have been outright lying.` · `Are you willing to risk the life you just got back?`

Keep: Harry avoids outright lies in 122: his words must stay literally true in Polish, and the question stays a question.

Polish: horkruks dziewczynki | Mam jej horkruksa | Czy jesteś gotowa zaryzykować życie, które dopiero co odzyskałaś? | Czy jesteś na to gotowa? [122: Harry only asks; do not turn a question into a statement, because that would be a lie.]

### C80. Dumbledore's confession: the odd interventions explained

Places:
- 001: `the world would end if she were nice to her sister, or a centaur told her not to` · `I was sick for weeks`
- 017: `your mother’s fifth-year Potions textbook` · `potion of eagle’s splendour` · `I wonder what would happen if you used Thestral blood here` · `You’d get sick for weeks and maybe die.` · `I am responsible for virtually everything bad that has ever happened to you` · `since they all think I’m insane`
- 119: `I wrote a strange hint in your mother’s Potions textbook` · `this proved to show Lily how to help her sister` · `Dumbledore was the only sane person, in all of this, all along`

Keep: "Sick for weeks" links 17 to 1: same words. The margin notes show no sex: impersonal („można całymi tygodniami chorować…”), since Lily thought she answered a girl. Petunia's "ridiculous excuses" stay short and literal. In 17 he neither admits nor denies; one pair of words for sane/insane. The potion is not a „eliksir piękności”.

Polish: chorowałam całymi tygodniami (001) | Można by po tym chorować całymi tygodniami, a może i umrzeć (017) | albo że jakiś centaur jej zabronił | eliksir orlej wspaniałości | wszyscy uważają mnie za szaleńca [„Chorować całymi tygodniami” links 001 and 017. The margin notes stay impersonal.]

### C81. The sleep cycle and the Time-Turner

Places:
- 002: `My sleep cycle is twenty-six hours long` · `I’ll find a solution in time` · `I always go to sleep two hours later`
- 007: `Harry slept on a 26-hour cycle`
- 014: `time machine`
- 018: `a potion which lengthens their sleep`
- 119: `to extend your day’s cycle by two hours`
- 122: `to treat my sleep disorder`

Keep: McGonagall has thought of a Time-Turner. The line needs the word „czas” and must sound like a cliché („na czas znajdę jakieś rozwiązanie”). Same „cykl” and „dwie godziny” in 2, 7, 119.

Polish: cykl snu / cykl dobowy | dwie godziny | na czas znajdę jakieś rozwiązanie | maszyna czasu | leczyć (moje) zaburzenia snu [002: „na czas” hides the Time-Turner and means "before it is too late"; do not replace it with „na pewno” or „wkrótce”.]

### C82. McGonagall's joke that is true

Places:
- 006: `His spirit lingers, whispering to people in nightmares` · `the winner shall lose and the loser shall win` · `Then a smile was put on` · `there are only two other people in the whole world who know about this matter`
- 046: `two who knew of the prophecy were Albus Dumbledore and Severus Snape`

Keep: Harry improvises a cliché and she freezes. "A smile was put on" has no agent on purpose: „na jej twarzy pojawił się uśmiech”.

Polish: Jego duch trwa, szepcze do ludzi w koszmarach | zwycięzca przegra, a przegrany zwycięży | A potem na jej twarzy pojawił się uśmiech [The smile has no agent; not „uśmiechnęła się”.]

### C83. Dumbledore let the prophecy be heard

Places:
- 027: `I know of another fifth-year Slytherin`
- 046: `who had arranged for Severus Snape to somehow learn of the prophecy` · `begged the Dark Lord to spare Lily’s life`
- 076: `it was I who was overheard` · `I thought I had merely happened to overhear it`
- 086: `I was the one meant to hear that prophecy and become its fool` · `The voice of a seer has a quality`
- 110: `I allowed it to happen`
- 119: `I ensured that Voldemort discovered a certain one of those prophecies`

Keep: In 46 the beggar has no sex until Severus is named: „ktoś… ubłagał”. 76 is a pair: „podsłuchałem” / „to mnie podsłuchano”. 110 "allowed", not "arranged".

Polish: Sądziłem, że tylko przypadkiem ją podsłuchałem, a w rzeczywistości to mnie podsłuchano | stać się jej igraszką | Pozwoliłem, żeby tak się stało | Sprawiłem, że Voldemort poznał pewną z nich [110 „pozwoliłem”, not „zaaranżowałem”. 046 does not hint who the „ktoś” is before the name.]

### C84. Snape and Lily

Places:
- 027: `that you resemble—` · `She was shallow, in other words` · `You cannot learn from stories what it is like to lose the one you love` · `never understand without feeling it yourself`
- 028: `Severus was still in love with his mother`
- 076: `I was not loyal to the one person I called friend` · `could never have put me in her House` · `that boy`
- 086: `my helpful relationship advice` · `the bond which held Severus to Albus’s cause`
- 091: `Your books betrayed you, Potter.` · `You cannot learn from books what it is like to lose the one you love` · `never know without experiencing it for yourself`
- 121: `one mistake upon a muddy field` · `no reason but shallowness` · `Lily was a fine upstanding witch` · `I hope your books have also told you why`

Keep: 27 is wholly third person until the slip; "that you resemble—" breaks before any case ending. "The one you love" = „kogoś, kogo się kocha” (must fit Hermione in 91). 91 is a near miss of 27: keep the small differences. One root for shallow (27, 121). In 76 „osoba” hides the sex and "her House" shows it; Rianne must be able to think he means her.

Polish: Książki cię zdradziły, Potter | Z opowieści (027) / Z książek (091) nie da się nauczyć, jak to jest stracić kogoś, kogo się kocha | Tego nigdy nie można zrozumieć, dopóki się samemu tego nie poczuje (027) | Tego nigdy nie można się dowiedzieć, dopóki się samemu tego nie doświadczy (091) | płytka / płytkość | przypominasz… | do tego samego domu co ją (076) [091 is a near miss of 027: keep the differences. 076: „osoba” hides the sex, „co ją” shows it; „do jej domu” would point to the Hat.]

### C85. The Marauders' Map

Places:
- 025: `Still on the blink` · `Intermittent one fixed itself again. Other one’s same as ever.`
- 079: `Find Tom Riddle` · `their precious piece of the Hogwarts security system`
- 088: `we’re both sure of it`
- 094: `that magic map you said was stolen`
- 097: `hadn’t had their magic map stolen`
- 108: `it showed my name and yours correctly!` · `Obliviated them afterwards`

Keep: In 25 "one" is an unnamed *error*; „nazwisko”, „kropka”, „ktoś” gives it away. 79 gives no result. In 88 the twins must not name the map („musi być jakiś szybki sposób”).

Polish: Dalej szwankuje | To, co przerywało, znowu samo się naprawiło. To drugie po staremu. | musi być jakiś szybki sposób | Znajdź Toma Riddle’a | Mapa (capital in 079 and 108 where the source has it) [025: no „nazwisko”, „kropka”, „ktoś”. 079 gives no result. 088: the twins do not name the map.]

### C86. Rita Skeeter, the beetle and the hum

Places:
- 025: `she had a time and a place and a beetle to be` · `a beautiful blue beetle` · `simply crushing you` · `the man was whistling a tune as he walked away` · `for certain purposes`
- 026: `she could be an Animagus with a tiny form, perhaps` · `humming a small tune` · `suddenly lurching into the wall` · `the crushed remains of a beautiful blue beetle` · `certain purposes`
- 084: `just by humming at them`
- 111: `making a high humming sound in his throat`

Keep: Same insect noun and adjectives in 25 and 26 (check HP4). "Simply crushing you" later becomes literal: zmiażdżyć → zmiażdżone. "A beetle to be" passes as a slip. The stagger allows an accident („zatoczył się”), the last line has no agent. Humming means that he has had a terrible thought: nucić in 26, 84, related in 111.

Polish: piękny niebieski żuk | przytulony do ściany | do pewnych celów | zwyczajne zmiażdżenie pani | zmiażdżone szczątki | zataczając się na ścianę | nucić [„Do pewnych celów” word for word in 025 and 026. „Zmiażdżenie” (025) becomes „zmiażdżone” (026). The stagger looks accidental.]

### C87. The False Memory Charm

Places:
- 026: `viewed the original proceedings` · `personally verified that seal`
- 027: `they wouldn’t have agreed to be Obliviated afterwards`
- 079: `you’ve been False-Memory-Charmed` · `False Memory Charm`
- 081: `a woman who’d been False-Memory-Charmed` · `allegedly owed James Potter a debt`
- 098: `who you went to for the False Memory Charm on Rita Skeeter`
- 108: `False Memory Charm`
- Term also in: 007, 080, 088, 090, 091, 097, 100, 101, 104, 105

Keep: The Skeeter prank is the key to the Hermione plot. State the false memories in 26 as fact, no „rzekomo”. Fixed term, different from „zaklęcie zapomnienia”, and screamable in 79. The invented debt returns at the trial: „dług”, „ród Potterów”.

Polish: zaklęcie fałszywych wspomnień | rzucili na ciebie zaklęcie fałszywych wspomnień | wszczepiono fałszywe wspomnienia | wymazanie pamięci | dług | ród Potterów [026 states what Skeeter saw as fact; no „rzekomo”. Different from „zaklęcie zapomnienia”.]

### C88. "Susan" is Tonks: the double witch

Places:
- 070: `Nymphadora Tonks, in seventh-year Hufflepuff, is enchanting them`
- 072: `Hey, Susie`
- 073: `Am I here, really?` · `People don’t always behave like themselves, you know.` · `the girl who looked exactly like her` · `She’s a double witch!`
- 074: `to become a double witch` · `I’m sorry, Mad-Eye…`
- 104: `said the form of Susan Bones` · `Bones is a double witch?` · `Double witches get to graduate` · `not-Susan`

Keep: Until the reveal the narrator says Susan: no „rzekoma”, „ta druga”. One childish coinage for "double witch" („podwójna czarownica”). „Postać Susan Bones” in 104 must pass unnoticed at first.

Polish: podwójna czarownica | postać Susan Bones | nie-Susan | Ludzie nie zawsze zachowują się jak oni sami [Before the reveal the narrator writes „Susan”; no „rzekoma”, „ta druga”.]

### C89. Millicent the seer

Places:
- 062: `really good pieces of gossip “before” anyone else had heard`
- 071: `before they actually happen`
- 072: `With my Seer’s eyes that stare through Time Itself, I saw you` · `it probably makes being eaten by Lethifolds look like a tea party`
- 073: `What I See has to come to pass…it probably makes being eaten by Lethifolds look like a tea party…`
- 077: `Millicent had claimed to be a seer.`

Keep: Her sister has a Time-Turner. Keep the quotation marks on "before" and the literal time sense; „wszystko wie pierwsza” kills the clue. 73 quotes 72 word for word. Capitals of See/Saw/Seer are her pose.

Polish: „zanim” usłyszy je ktokolwiek inny | zanim się naprawdę wydarzą | to, co Zobaczę, musi się spełnić | pewnie pożarcie przez śmierciotule to przy tym miły podwieczorek [073 quotes 072 word for word. Keep the quotation marks on „zanim” (062) and the capitals of Zobaczyć, Jasnowidząca.]

### C90. Trelawney wakes

Places:
- 063: `She came awake with a gasp of horror` · `she could not understand what she had seen` · `What time is it?`
- 085: `She came awake with a gasp of horror` · `she could not understand what she had seen` · `What time is it?` · `Sybill Trelawney went back to sleep.`

Keep: Copy the Polish of 63 into 85; only the hour and the cuts differ. "She" stays unnamed until the last line: no „wróżbitka”, „profesor”.

Polish: Obudziła się, z przerażeniem łapiąc powietrze | obudziła się z niemym krzykiem na ustach | żadne słowa nie chciały przyjść | nie potrafiła zrozumieć tego, co zobaczyła | Która godzina? — szepnęła | Śpij dalej | Sybilla Trelawney znów zasnęła [085 copies 063 with the cuts of the source; only the hour differs. „She” has no noun before the last line. Harry's waking in 063 has the same opening.]

### C91. Riddle's own schooldays

Places:
- 074: `You have everything now that I wanted then.` · `a finger from my wand hand` · `decided after a visible hesitation not to eat him`

Keep: Quirrell remembers his own schooldays: translate "then" plainly, do not add „jako uczeń”. Keep the hesitation before he decides.

Polish: Ma pan teraz wszystko, czego ja wówczas pragnąłem | oddałbym palec z ręki, w której trzymam różdżkę | po wyraźnym wahaniu postanowił go nie zjadać [Do not add „jako uczeń”. Keep the hesitation.]

### C92. The phoenix comes only once

Places:
- 082: `The phœnix chooses but once`
- 084: `a distant cawing cry` · `But it wasn’t meant for her`
- 085: `A piercing cry split the night` · `the phœnix comes only once` · `One did send hers away`

Keep: One bird, one night. "It" stays unexplained in 84. „Tylko raz” in 82 and 85. "Hers" shows a girl, as in English.

Polish: Feniks wybiera tylko raz | feniks przychodzi tylko raz | daleki, kraczący krzyk (084) | przeszywający krzyk (085) | Jedna uczennica odesłała swojego [„Krzyk” in both 084 and 085. 084 does not name the bird.]

### C93. Nihil supernum

Places:
- 075: `No rescuer hath the rescuer` · `nihil supernum`
- 089: `nihil supernum`
- 094: `Nothing better` · `Nihil supernum` · `not \emph{quite} what it means`

Keep: Latin untouched. 75 is archaic and rhythmic and gives the true sense ("nothing above"); Harry's 94 version is a plausible mistranslation („Nie ma nic lepszego”). Dumbledore only says that it is not quite it.

Polish: nihil supernum | Nie masz wybawcy dla wybawiciela… niczego nie masz nad sobą | Nie ma nic lepszego | To nie całkiem to znaczy [Latin untouched. 094 is Harry's mistranslation; do not correct it to the sense of 075.]

### C94. The Peverells' line

Places:
- 096: `Thrayen beyn Peverlas soona ahnd thrih heera toal thissoom Dath bey yewoonen.` · `Three shall be Peverell’s sons and three their devices by which Death shall be defeated.` · `I accept my family’s quest`
- 102: `the Peverell brothers and the three Deathly Hallows`
- 108: `since I am one who has defeated death`
- 122: `had already defeated Death’s shadow`

Keep: The phonetic and the Old English lines stay exactly as printed, unexplained; translate only the modern version. "Devices": a word for cloak, stone and wand, not „Insygnia”. One verb for "defeat" in 96, 108, 122 (added link: Voldemort passes the test the brothers set).

Polish: podejmować misję (mojej / swojej) rodziny | pokonać Śmierć | Trzech będzie synów Peverella i trzy ich narzędzia, którymi Śmierć zostanie pokonana [„Podejmuję” (096) = „podejmuje” (122). „Pokonać” in 096, 108, 122. „Narzędzia”, not „Insygnia”. The two old lines stay as printed.]

### C95. "Undying"

Places:
- 012: `the quote undying unquote Baba Yaga`
- 017: `as close to undying`
- 021: `the undead Dark Lord`
- 045: `They are undying.`
- 070: `a single Dark Lady besides Baba Yaga`
- 108: `a Dark Lady called undying`

Keep: One adjective for "undying" in 12, 17, 45, 108, distinct from „nieumarły” in 21. „Baba Jaga”, a historical person.

Polish: nieśmiertelny | „nieśmiertelna” Baba Jaga | Czarna Pani, którą zwano nieśmiertelną | nieumarły (only 021) [108 repeats the epithet of 012; not „nieumierająca”.]

### C96. Mask and madness: Dumbledore's cover

Places:
- 012: `uses the insanity as a cover` · `will suspect it’s a secret!`
- 017: `since they all think I’m insane` · `Which holds a terrible secret`
- 021: `Dumbledore only pretends to be insane`
- 035: `insane pretending to be sane pretending to be insane`

Keep: One pair of words for sane/insane in all four; 35 must scan as a chain.

Polish: szaleństwem się maskuje | udaje szaleńca | uważają mnie za szaleńca | być szaleńcem, który udaje człowieka przy zdrowych zmysłach, który udaje szaleńca [One pair for Dumbledore: szaleniec / przy zdrowych zmysłach (012, 017, 021, 027, 035). „Jedyna normalna osoba w Hogwarcie” in 069 and 071 is Dafne's own line, and 119 repeats it: see E109.]

### C97. Sally-Anne Perks

Places:
- 009: `never be seen again or even remembered`

Keep: Never explained. Keep it eerie; do not smooth it. HP1 has „Perks, Sally Anna”.

Polish: Perks, Sally Anna | nikt by jej już nigdy nie zobaczył ani nawet o niej nie pamiętał [Never explain her. The name order follows HP1.]


## Echoes

### E1. "Of course it's my fault": heroic responsibility

Places:
- 002: `Of course it was my fault. There’s no one else here who could be responsible for anything.`
- 075: `heroic responsibility` · `get the job done no matter what`
- 087: `it’s not your fault, Harry`
- 089: `your…fault…` · `Not your fault.`
- 090: `Of course it’s my fault. There’s no-one else here who could be responsible for anything.` · `That’s not how responsibility works` · `responsible for student safety`
- 094: `It’s my fault if it’s anyone’s`
- 122: `a big responsibility that I didn’t choose`

Keep: The comic epigraph of 2 is the tragic line of 90: one sentence, flat enough for both (past in 2, present in 90). „Odpowiedzialny / odpowiedzialność” everywhere, not „obowiązek” or „winny”. In 89 Hermione's breath must sound like an accusation and be turned by one added word: „twoja… wina…” → „Nie twoja wina.”

Polish: Oczywiście, że to (była) moja wina. Nie ma tu nikogo innego, kto mógłby być za cokolwiek odpowiedzialny. | odpowiedzialność bohatera / bohaterki | …twoja… wina… → Nie twoja wina. | Odpowiedzialność tak nie działa [002 differs from 090 only by „była”. Keep „odpowiedzialność / wina”, not „obowiązek”. In 089 only „Nie” is added.]

### E2. "No matter what"

Places:
- 075: `whatever happens, no matter what`
- 082: `no matter what you say to him`
- 085: `save her no matter what`

Keep: Harry's formula; one Polish phrase („bez względu na wszystko”).

Polish: bez względu na wszystko | załatwić sprawę bez względu na wszystko | ocalę cię bez względu na wszystko | ją ratować bez względu na wszystko [Harry's formula: 053, 075 (three times), 085. „no matter what + clause” (082, 087) is ordinary speech and stays free.]

### E3. "Doing what is right"

Places:
- 068: `People become who they are meant to be, Miss~Granger, by doing what is right.` · `Hermione Granger, I shall be less subtle than is usual for a mysterious old wizard`
- 070: `I think you just have to do what’s right`
- 075: `for doing what is right`
- 084: `People become who they are meant to be, by doing what is right` · `Hermione Granger, I shall be less subtle than is usual for a mysterious old wizard`

Keep: 84 quotes 68. One phrase, „to, co słuszne”. Choose the form of address in 68 with 84 in mind.

Polish: Ludzie stają się tymi, kim mieli się stać, czyniąc to, co słuszne. | robić / czynić to, co słuszne | okażę się mniej subtelny, niż to mają w zwyczaju tajemniczy starzy czarodzieje [084 quotes 068 word for word. „to, co słuszne” also in 070, 075, 093 (letter and speech to the twins).]

### E4. Mysterious old wizard

Places:
- 068: `his mysterious old wizard`
- 069: `Dumbledore refused to be my mysterious old wizard`
- 070: `her mysterious old wizard`
- 122: `my mysterious old wizard` · `mysterious young wizard` · `the hero says to her enigmatic wizard`

Keep: Fixed phrase, „tajemniczy stary czarodziej”, with „stary” easy to swap for „młody”. Loving in 122.

Polish: tajemniczy stary czarodziej | tajemniczy młody czarodziej | zagadkowy czarodziej [Same three words in this order in 068, 069, 070, 084, 122. „zagadkowy” only in the last scene of 122.]

### E5. Godric's last words

Places:
- 043: `If it had been the right thing for \emph{him} to do, then he wouldn’t tell anyone else to choose wrongly, not even the youngest student in Hogwarts`
- 065: `if it had been the right thing for him to do, then he wouldn’t tell anyone else to choose wrongly, not even the youngest student in Hogwarts`

Keep: Added link. McGonagall cites Godric to block the Headmaster: 65 repeats 43 word for word.

Polish: jeśli dla niego był to słuszny wybór, to nikomu innemu, nawet najmłodszemu uczniowi Hogwartu, nie będzie doradzał, żeby wybrał źle [065 = 043; only the \emph on „niego” differs.]

### E6. How to lose

Places:
- 019: `learn how to lose` · `was how to lose` · `you win.`
- 020: `teaching him how to lose`
- 021: `learn how to lose`
- 027: `I need to learn how to lose`
- 030: `taught Harry how to lose`
- 051: `taught Harry how to lose`
- 058: `Losing was for House points` · `I can’t lose Professor Quirrell.`
- 060: `should pretend to lose to me` · `But I could not bring myself to lose` · `still cannot bring yourself to lose`
- 105: `you should certainly pretend to lose`
- 107: `no trouble losing to a plant`

Keep: One verb, „przegrywać”, usable without an object. 58 and 60 play on lose = be defeated / be bereaved (przegrać / stracić): bridge it once there.

Polish: (nauczyć się) przegrywać | udawać, że się przegrywa | przegrać i stracić przy tym pana [058: „Przegrywać można było punkty dla domu, nie ludzi” then „Nie mogę stracić profesora Quirrella”. The bridge przegrać / stracić in 060 is deliberate.]

### E7. Refusing death

Places:
- 089: `I do not accept this.` · `He would rip apart the foundations of reality itself`
- 093: `Never, ever, forever.`
- 095: `Friends don’t let friends stay dead.`
- 120: `tear apart the foundations of reality`

Keep: „Nie” stands bare; the third one in 89 has no full stop: keep it missing. Same verb in 89 and 120, close to the prophecy's "tear apart".

Polish: Nie | Nie. | Nie zgadzam się na to. | Rozerwie na strzępy same fundamenty rzeczywistości | Nigdy, przenigdy, po wsze czasy. [089: the first „Nie” has no full stop and follows a sentence cut off after „i”. „rozerwać na strzępy” is the verb of the prophecy (021, 086, 089, 119). The phrase in 120 is in an author note and stays in English.]

### E8. The last enemy

Places:
- 051: `Death might be the last enemy`
- 096: `THE LAST ENEMY THAT SHALL BE DESTROYED IS DEATH` · `The last enemy that shall be destroyed is death.`
- 102: `This is the true Enemy.`
- 104: `The Enemy was behind him, watching him`

Keep: Glossary (HP7): „Śmierć będzie ostatnim wrogiem, który zostanie zniszczony”. Harry argues from the future tense. „Wróg” with a capital serves Death in 102 and a person in 104; there avoid „on” until the reveal.

Polish: Śmierć będzie ostatnim wrogiem, który zostanie zniszczony | Oto prawdziwy Wróg. | Wróg stał za jego plecami i go obserwował. [Harry argues from „zostanie zniszczony” (future), so keep that verb. „Wróg” is capitalised in 102 and 104. In 104 add nothing that names the person.]

### E9. The wound in the world

Places:
- 045: `wounds in the world` · `Until the wound in the world is healed at last`
- 052: `the wounds in the world`
- 057: `the voids, the absences, the wounds in the world`
- 063: `the wounds in the world sliding after him`
- 081: `the wound in the world`
- 102: `unless the wound in the world can be healed`

Keep: One phrase that survives singular, plural and every case („rana w świecie”); „rany świata” loses the hole. No exclamation „Rany!” nearby.

Polish: rana w świecie (rany, ran, ranami w świecie) [Never „rana świata”. 045, 052, 057, 063, 081, 102.]

### E10. The children's children's children; Ancient Earth

Places:
- 045: `the children’s children’s children` · `won’t tell the children about the history of Ancient Earth` · `as they strode from star to star`
- 085: `the children’s children’s children` · `One more element of the sorrows of Earth; the Most Ancient Earth`
- 096: `their children’s children`
- 115: `the children’s children’s children` · `one more element of the sorrows of ancient Earth`

Keep: One formula and one adjective for "Ancient". 115 repeats 85's "one more element of the sorrows of" word for word.

Polish: dzieci dzieci naszych dzieci | Pradawna Ziemia (085: Najpradawniejsza Ziemia) | jeszcze jedna cząstka smutków Ziemi [The bare „dzieci dzieci dzieci” read as a misprint; do not restore it. 045, 085 (twice), 115 (twice). 096 „swoim dzieciom i dzieciom swoich dzieci” is another speaker. 115 repeats „jeszcze jedna cząstka smutków” and „istota rozumna” from 085.]

### E11. The stars of the True Patronus

Places:
- 020: `in the midst of the star-field`
- 039: `There \emph{is} light in the world, and it is \emph{us}!`
- 045: `from star to star`
- 046: `I thought of my absolute rejection of death as the natural order.`
- 055: `I thought of my absolute rejection of death as the natural order.` · `in the midst of the star-field`
- 057: `the Earth shone among the stars`
- 081: `the Earth among the stars`

Keep: 55 quotes 46 in italics: identical. The Earth-among-stars image keeps one noun phrase in 57 and 81.

Polish: płonąć przeraźliwie jasno i niewzruszenie | pośrodku gwiezdnego pola | Ziemia pośród gwiazd | absolutnie odrzucam śmierć jako naturalny porządek rzeczy | od gwiazdy do gwiazdy [020 = 043 (first), 020 = 055 (second), 057 = 081 (third), 046 = 055 (fourth).]

### E12. The value of every life

Places:
- 047: `But there are other lives that are still alive to be fought for` · `every life is precious` · `I have a dream`
- 055: `But there are other lives that are still alive to be fought for`

Keep: 55 quotes 47 exactly. The dream speech follows the known Polish wording of Martin Luther King.

Polish: Każde życie jest cenne | Ale inni wciąż żyją i o ich życie trzeba walczyć. Twojego życia i mojego życia, i życia Hermiony Granger, każdego życia na Ziemi i każdego życia poza nią trzeba bronić i strzec | Mam marzenie [055 quotes 047 word for word. Edit both or neither.]

### E13. The Silent Night of space

Places:
- 037: `the one true everlasting Silent Night` · `kept the spell of starlight going`
- 043: `terribly bright and unwavering in the Silent Night`
- 085: `steady brilliance in the Silent Night`
- 108: `when you cast the spell of starlight`

Keep: One capitalised name in 37, 43, 85 („Cicha Noc”), and one name for the starlight spell.

Polish: Cicha Noc | pośród Cichej Nocy | zaklęcie gwiezdnego światła [Capitals. 037, 043, 085; the spell in 037 and 108.]

### E14. "When this flawed world seems unusually hateful"

Places:
- 020: `when this flawed world seems unusually hateful, I wonder whether there might be some other place, far away, where I should have been` · `But the stars are so very, very far away` · `if I slept for a long, long time`
- 026: `would I still be`
- 027: `when this flawed world seems unusually hateful, I wonder whether there might be some other place, far away, where I should have been` · `Right now this flawed world seemed unusually hateful.`
- 040: `would I still be`
- 089: `the same flawed world`

Keep: Fix the speech in 20 and copy it into 27 with 27's cuts. Avoid gendered past forms („gdzie jest moje miejsce”). "Would I still be here?" (26, 40) reads as a joke: keep „tutaj” vague.

Polish: Czasami, kiedy ten ułomny świat wydaje mi się wyjątkowo nienawistny, zastanawiam się, czy nie istnieje gdzieś daleko jakieś inne miejsce, w którym powinienem był się znaleźć | Tylko że gwiazdy są tak bardzo, bardzo daleko | czy nadal byłbym tutaj? [027 = 020 with cuts. 089 „ten sam ułomny świat”. 026 = 040 „czy nadal byłbym tutaj?”: do not explain „tutaj”.]

### E15. Bright and remote

Places:
- 003: `piercingly bright and yet remote`
- 095: `piercingly bright and yet remote`

Keep: Added link. The narrator uses the same words for the bookshop sign on Harry's first day and for the stars of Quirrell's last starlight.

Polish: przenikliwie jasne, a przecież odległe [003 = 095, although one is a shop sign and the other the stars.]

### E16. "On the whole, a surprisingly good day"

Places:
- 046: `on the whole, this has been a surprisingly good day`
- 089: `on the whole this had been a surprisingly good day`

Keep: Quirrell's private refrain. The same words, or the horror of 89 is lost.

Polish: ten dzień miał swoje (drobne) wzloty i upadki, w sumie był zaskakująco dobry [046 = 089, word for word.]

### E17. The flaw, the crack, the fault-line

Places:
- 043: `a flaw, a crack, a fault-line` · `vast and unafraid` · `like an Occlumency barrier across his entire mind`
- 055: `like an Occlumency barrier across his entire mind`
- 056: `The flaw, the crack, the fault-line` · `vast and unafraid`

Keep: Three nouns in the same order; identical phrases.

Polish: skaza, pęknięcie, uskok | ogromne i nie znały lęku | niczym oklumencyjna bariera wokół całego umysłu [Order of the three nouns fixed. 043, 055, 056.]

### E18. "Oh, I feel a little better now"

Places:
- 054: `Oh, I feel a little better now, how strange…`
- 055: `Oh, I feel a little better now, how strange…`

Keep: Harry recalls Bellatrix's words and draws a conclusion from them: identical.

Polish: Och, czuję się teraz trochę lepiej, jakie to dziwne… [055 quotes 054 exactly.]

### E19. Bellatrix and love

Places:
- 054: `you would never love me back`
- 057: `was to believe that her Dark Lord could ever love her back`

Keep: Same verb phrase („odwzajemnić” or „pokochać”).

Polish: odwzajemnić (czyjąś) miłość [054 „nigdy nie odwzajemnisz mojej miłości”, 057 „mógłby kiedykolwiek odwzajemnić jej miłość”.]

### E20. The password of the darkness

Places:
- 053: `Those who do not fear the darkness` · `Will be consumed by it.`
- 081: `with the darkness would be consumed by it`

Keep: The halves have different speakers, so the second must stand alone. Same verb in 81.

Polish: Ci, którzy nie lękają się ciemności… | Zostaną przez nią pochłonięci. | zostaną przez nią pochłonięci [053 is a password in two voices: the second half must stand alone. 081 repeats it.]

### E21. "Used by a friend"

Places:
- 032: `a friend is someone you use over and over again`
- 051: `That was what it meant to be used by a friend`
- 097: `That’s what it means to be used by a friend.`

Keep: Harry repeats Quirrell's logic to Draco: one sentence. 32 is a Slytherin joke with the same verb.

Polish: Na tym właśnie polega(ło) bycie wykorzystanym przez przyjaciela | przyjaciel to ktoś, kogo wykorzystujesz wciąż od nowa [Verb „wykorzystać / wykorzystywać” in 032, 051, 097.]

### E22. The precipice

Places:
- 050: `Harry Potter stands on the precipice` · `Because some of us are standing on the precipice`
- 060: `over the precipice where lurked some vast abyss`

Keep: One noun in all places.

Polish: na skraju przepaści | za skraj przepaści [Not „krawędź” or „urwisko”. 050 (three times), 060.]

### E23. Salazar's ghost

Places:
- 050: `a person such as I could only wish to be` · `I have not always chosen rightly between Light and Dark`
- 071: `Salazar Slytherin’s ghost`
- 072: `Salazar Slytherin’s ghost`
- 073: `Salazar Slytherin’s ghost`
- 077: `his helpful ghost`

Keep: The hidden voice must fit Harry and Salazar: archaic, hissing, never named. „Duch”.

Polish: Nie zawsze wybierałem właściwie między Światłem a Ciemnością | ja mogę tylko marzyć, żeby być kimś takim | duch Salazara Slytherina | pomocny duch [The voice in 050 is never named by the narrator (only „głos”, „szept”). Masculine verbs fit both Harry and Salazar.]

### E24. "Come back from lunch"

Places:
- 048: `you into the darkness` · `Be nicer to everyone.`
- 050: `come back from lunch.` · `is sucking you into the darkness`
- 063: `I promised Hermione I’d come back from lunch!`

Keep: One word for this lunch, kept to 63. „Wsysać” allows the slurp that follows in 48.

Polish: wsysać w ciemność | siorrrrrb | wrócić z obiadu [„wsysa(m) cię w ciemność” in 048 (twice) and 050; the slurp needs it. „obiad”, not „lunch”, in 050 and 063.]

### E25. Azkaban oath

Places:
- 055: `I give my oath that some day I will end this place` · `leaving a piece of himself behind` · `I swear upon my life and my magic and my art as a rationalist`
- 056: `leave a piece of himself behind at each one`
- 063: `sworn upon his life and magic and his art as a rationalist` · `the important thing was to destroy Azkaban`
- 081: `You pretend you can destroy Azkaban`
- 085: `harrow Azkaban`

Keep: „Cząstka siebie”, not „cząstka duszy” (horcruxes). One oath formula in 55 and 63.

Polish: przysięgam na swoje życie, na swoją magię i na swoją sztukę racjonalisty | na wszystko, co uważam za święte, i na wszystkie swoje szczęśliwe wspomnienia | ślubuję / ślubował | cząstka siebie | zniszczyć Azkaban [063 reports 055 clause by clause. Not „złożył ślub” (wedding). Not „cząstka duszy” (horcruxes).]

### E26. Teleporting the prisoners to safety

Places:
- 027: `he wanted to teleport all of Azkaban’s prisoners to safety and call down fire from the sky` · `because he wasn’t God` · `Every time someone cries out in prayer and I can’t answer, I feel guilty about not being God` · `hurry up and become God`
- 052: `teleport \emph{all} of Azkaban’s prisoners to safety`
- 063: `because he wasn’t God`
- 090: `Become God`

Keep: „Bóg” kept blunt; 27 and 63 share a sentence. 52 repeats the wish of 27 (added link).

Polish: teleportować wszystkich więźniów Azkabanu w bezpieczne miejsce | bo nie był Bogiem | zostać Bogiem [„Bóg” with a capital and blunt. 027, 052, 063, 090.]

### E27. Saving everyone

Places:
- 027: `makes it possible to save everyone`
- 114: `no way at all left to save everyone`
- 122: `no way at all left to save everyone`

Keep: Same verb („ocalić wszystkich”).

Polish: ocalić wszystkich | nie ma już absolutnie żadnego sposobu, żeby ocalić wszystkich [Verb „ocalić” in 027, 114, 122; not „uratować” here.]

### E28. The feudal oath and its parody

Places:
- 080: `the end of the world and its magic`
- 081: `Upon my life and magic` · `I swear service to the House of Potter` · `until the day I die` · `until the end of the world and its magic`
- 096: `until the end of the world and its magic`
- 122: `Upon my life and magic I swear friendship to Harry Potter,` · `the end of the world and its magic` · `until death takes me` · `Till the day that death takes me for real` · `And if the world or its magic ends, we’ll deal with that together.`

Keep: 122 parodies 81 clause by clause and argues about its wording: write 81 first and copy the formulas. Keep Hermione's stumbles.

Polish: Na swoje życie i magię | Przysięgam służbę rodowi Potterów / przysięgam przyjaźń Harry’emu Potterowi | aż po dzień mojej śmierci / Aż po dzień, w którym śmierć zabierze mnie naprawdę | aż po kres świata i jego magii [122 parodies 081 clause by clause. Keep „hm” and „to znaczy, jeśli w ogóle zabierze”. „kres świata i jego magii” also in 080 and 096.]

### E29. Asking first

Places:
- 075: `you didn’t ask first!` · `I promise I won’t just say no`
- 084: `that he would never help me`

Keep: One verb („zapytać”) through the quarrel.

Polish: zapytać | nie zapytałeś najpierw! | obiecuję, że nie powiem po prostu „nie” [One verb through the quarrel in 075. 084 „jeśli mu zabronię” is right.]

### E30. Dumbledore's room and its passwords

Places:
- 077: `phœnix’s price` · `Phœnix’s fate` · `Silver light falling on shattered wands.` · `black metal`
- 082: `Phœnix’s price.` · `Phœnix’s fate.` · `silver light falling on shattered wands`
- 090: `that awful room of his`
- 119: `phœnix’s price` · `phœnix’s fate` · `phœnix’s egg`

Keep: They are passwords: letter for letter („cena feniksa”, „los feniksa”, „jajo feniksa”). "Price" is also an ordinary noun in the argument of 77. "Silver light falling on shattered wands" repeats (added).

Polish: cena feniksa | los feniksa | jajo feniksa | srebrne światło padające na strzaskane różdżki | postumenty z czarnego metalu [Passwords: letter for letter in 077, 082, 119. „postument”, not „piedestał”.]

### E31. Price and trade-offs

Places:
- 075: `Everyone’s got a price`
- 077: `you are not yet beyond prices`
- 080: `Not for any price will I sell the blood debt`
- 082: `put a price on Hermione Granger’s life` · `trade off a sacred value against a secular one` · `no longer willing to pay such prices`
- 119: `one piece whose value is beyond price`

Keep: „Cena” throughout. The verb in 82 matches the arc title of 78–85.

Polish: Każdy ma swoją cenę | za żadną cenę | musisz płacić cenę | ponad wszelką cenę | wycenić życie | kompromis między wartością świętą a przyziemną [„cena” in every place. „kompromis” matches the arc title „Zakazane kompromisy”.]

### E32. One hundred thousand Galleons

Places:
- 081: `One hundred thousand Galleons`
- 082: `One hundred thousand Galleons is nearly all we’ve got`
- 086: `a hundred thousand Galleons`
- 087: `a hundred thousand Galleons`
- 097: `a hundred thousand Galleons`

Keep: Same figure in the same form. "Blood debt" (79–81, 97) is one legal term.

Polish: sto tysięcy galeonów | dług krwi [Not „setka tysięcy”. 081, 082, 086, 087, 097.]

### E33. The king and the pieces: chess

Places:
- 018: `I am the primary piece opposing Lucius on the game board`
- 032: `with which to upset the game board`
- 077: `the black king slept` · `she’s just a pawn`
- 079: `Hermione was just a pawn`
- 080: `placed on this game board by force`
- 081: `a new piece has appeared upon the game board`
- 082: `There can only be one king upon a chessboard`
- 097: `removing him from the game board`
- 111: `the piece you gave up everything to save` · `The wrong sacrifice even at the finish`
- 119: `There can only be one king upon the chessboard.` · `There can only be one piece whose value is beyond price.` · `play to win`

Keep: „Król”, „pionek”, „figura”, „plansza / szachownica”, „poświęcenie”. 82 and 119 match. "Pawn" and "piece" are not interchangeable.

Polish: Na szachownicy może być tylko jeden król | tylko jedna figura | Może być tylko jedna figura, której wartość jest ponad wszelką cenę | pionek | plansza | poświęcenie [„game board” = „plansza”, „chessboard” = „szachownica”. „pionek” and „figura” are never swapped. 119 repeats 082; „wartość” leads to „Poznaj wartość…” below.]

### E34. "This day your war against Voldemort has begun"

Places:
- 062: `This day your war against Voldemort has begun` · `They are good, but not wise`
- 085: `This day your war against Voldemort has begun` · `Phœnixes are not wise`

Keep: Copy.

Polish: Dziś rozpoczęła się twoja wojna z Voldemortem | Są dobre, ale nie są mądre / Feniksy nie są mądre [062 = 085.]

### E35. Dumbledore on hatred and exhaustion

Places:
- 077: `There is nothing human left in him` · `Save your fury for that, and that alone` · `fight him for long hours until he fell in exhaustion`
- 085: `There is nothing human left in him` · `Save your fury for that, and that alone` · `fight him for long hours until he collapsed in exhaustion`

Keep: Copy; one verb differs in the source.

Polish: Nie zostało w nim nic ludzkiego | Zachowaj swoją furię na to, i tylko na to | mogłem tylko walczyć z nim długie godziny, aż padł z wyczerpania; a potem sam bym od tego umarł, gdyby nie Fawkes [077 = 085. The source changes „fell” to „collapsed”; Polish keeps „padł” in both.]

### E36. The greater good; "Why not?"

Places:
- 035: `For the greater good, you understand`
- 039: `For the greater good` · `his answer would be: why not?` · `Why not?” said the old wizard`
- 084: `I have sacrificed so many, for the greater good` · `It would say, \emph{Why not?}`
- 086: `for the greater good`
- 100: `for the greater good`
- 108: `Why not?`

Keep: Canon „dla większego dobra”. „Dlaczego nie?” must answer both "why did you do it" and "why will you not"; Voldemort himself says it in 108.

Polish: Dla większego dobra | Dlaczego nie? [„Dlaczego nie?” without „a” or „czemu” in 039 (twice), 084, 086 (Quirrell) and 108: he gives the answer that Dumbledore foretells. Do not vary or underline it.]

### E37. Innocence and resentment

Places:
- 082: `I should not, have resented, your innocence`
- 084: `resent the innocence that is no longer mine`
- 101: `A strange word, \emph{innocence}.` · `It means lack of knowledge`

Keep: „Niewinność” covers ignorance and lack of guilt. Same verb in 82 and 84; keep the sobs: pauses with „…” in 082.

Polish: niewinność | mieć (komuś) za złe [„mieć za złe” in 082 and 084. The sobs in 082 are ellipses. „niewinność” in 101 covers ignorance and lack of guilt.]

### E38. The next great adventure; pretending to be wise

Places:
- 039: `next great adventure` · `pretending to be wise`
- 040: `death is the next great adventure`
- 046: `Or are you just pretending to be wise`
- 056: `death was the next great adventure` · `not just pretending to be wise`
- 074: `I am not pretending to be wise`

Keep: Polkowski: „nowa wielka przygoda”. "Pretending to be wise" is also the title of 39–40 and a taunt: one formula.

Polish: (tylko początek) nowej wielkiej przygody | udawać mądrego | Mędrkowanie [Polkowski's HP1 wording. 039, 040, 046, 056, 074; „Mędrkowanie” is the title of 039–040 only.]

### E39. Dying alone

Places:
- 043: `the loneliest thing was to die alone`
- 046: `her terror of dying alone`
- 089: `was glad not to be dying alone`

Keep: One wording („umierać samotnie”).

Polish: umierać samotnie [043, 046, 089.]

### E40. Hello, Tom

Places:
- 104: `Hello, Lord Voldemort` · `Hello, Tom Riddle`
- 109: `Hello, Tom`

Keep: One greeting for all; it closes two parts.

Polish: Witaj, Lordzie Voldemort | Witaj, Tomie Riddle | Witaj, Tom [„Witaj” three times; not „Witam” or „Cześć”.]

### E41. "Why, Professor Quirrell, why"

Places:
- 105: `Why, Professor Quirrell, why, why did it have to turn out like this`
- 107: `Why, Professor Quirrell, why are you like this`
- 108: `Why, Professor Quirrell, why, why must you be this way` · `Why be Voldemort if it`

Keep: A refrain; same opening each time.

Polish: Dlaczego, profesorze Quirrell, dlaczego [Same opening in 105, 107, 108, 122. „pan” stays outside the refrain; 107 is Parseltongue and avoids it.]

### E42. Kindness as strategy

Places:
- 026: `I am a good boy` · `I deserve a special reward`
- 108: `cunning strategies that involve doing kindnesses for other people` · `Go and practise acts of goodwill`

Keep: Businesslike and innocent; the chill is the reader's. The lines in 26 have no speech tags.

Polish: Jestem grzecznym chłopcem. | Zasługuję na specjalną nagrodę. | wyświadczać innym uprzejmości | dobre uczynki [026: no speech tags and no hint of irony. 108: businesslike tone.]

### E43. "Works every single time on anything with a brain"

Places:
- 016: `unblockable, unstoppable, and works every single time on anything with a brain`
- 108: `works every single time on anything with a brain`

Keep: Harry recites Quirrell's own lesson back at him: copy.

Polish: nie da się zablokować, nie da się powstrzymać i działa za każdym razem na wszystko, co ma mózg [016 = 108. Harry recites the lesson; only „ono” / „które” may differ.]

### E44. The most dangerous

Places:
- 016: `a game called Who’s the Most Dangerous Student in the Classroom` · `makes Harry Potter the Most Dangerous`
- 118: `a game called Who’s The Most Dangerous Wizard In The World`

Keep: Oliver echoes the first lesson: same frame.

Polish: gra pod tytułem „Kto jest najniebezpieczniejszym uczniem w klasie” | gra pod tytułem „Kto jest najniebezpieczniejszym czarodziejem na świecie” [016 (three times), 021, 118. Keep „zagrać w grę pod tytułem” and no question mark.]

### E45. Quirrell's phrases in Oliver's eulogy

Places:
- 012: `your firm foundation in the arts of Defence`
- 019: `You can guess what happened next.`
- 118: `our firm foundation in the arts of Defence` · `we can guess what happened next`

Keep: Oliver quotes the Professor. Second pair added: the same storyteller's phrase in the dojo tale and in Oliver's false story.

Polish: na zawsze pozostanie mocnym fundamentem waszej (naszej) sztuki obrony | możecie (możemy) się domyślić, co stało się potem [012 = 118; 019 = 118. Only the pronoun and person change.]

### E46. Common sense and Legilimency

Places:
- 018: `Common sense is often mistaken for Legilimency`
- 020: `Legilimency is sometimes mistaken for common sense`

Keep: An exact mirror.

Polish: Zdrowy rozsądek często bywa brany za legilimencję | Legilimencja czasem bywa brana za zdrowy rozsądek [018 and 020 mirror each other. Do not swap „często” / „czasem”.]

### E47. "One level higher than you"

Places:
- 027: `One level higher than you`
- 086: `one level higher than you`

Keep: Identical.

Polish: O jeden poziom wyżej niż pan [027 = 086. 086 quotes it, so keep „pan” there.]

### E48. "But I digress", "obvious in retrospect"

Places:
- 012: `So very obvious in retrospect`
- 049: `But I digress`
- 058: `obvious in retrospect`
- 074: `But I digress`
- 101: `obvious in retrospect`
- 108: `But I digress` · `Yes, that is supremely obvious in retrospect`

Keep: Two fixed phrases. "But I digress" is Quirrell's; "obvious in retrospect" is Harry's and Quirrell's shared habit of mind (12 and 58 added).

Polish: Ale odbiegam od tematu | z perspektywy czasu (oczywiste) [First: Quirrell only, 049, 074, 108 (four times). Second: 012, 022, 031, 058, 101, 108; a plain "in retrospect" may also be „z perspektywy czasu”, but "obvious in retrospect" is never „patrząc wstecz” or „teraz widział”.]

### E49. "I notice that I am confused"

Places:
- 003: `note of confusion`
- 026: `I notice that I’m still confused`
- 027: `Harry noticed that he was confused`
- 031: `I notice that I am confused` · `Your strength as a rationalist is your ability to be more confused by fiction than by reality`
- 055: `I notice that I am confused`
- 104: `A small note of confusion` · `what do I notice I am confused by`
- 111: `note of confusion`

Keep: Must be sayable by a boy and inflect in the third person. One root for the family; not „zmieszanie” (embarrassment). "Fiction" = zmyślenie, and the maxim is the same in 26 and 31.

Polish: Zauważam, że czegoś tu nie rozumiem | nuta niezrozumienia | siła racjonalisty polega na tym, że fikcję trudniej mu zrozumieć niż rzeczywistość [Keep the root „rozum-” in 003, 026, 027, 031, 055, 104, 111. 031 repeats the sentence of 026, with „fikcją” in the next line. „Zbity z tropu” is free for ordinary confusion.]

### E50. What do you think you know

Places:
- 001: `Why do I believe what I believe?`
- 007: `What do you think you know and how do you think you know it?`
- 038: `What do I think I know and how do I think I know it?`
- 053: `What do you think you know, and how do you think you know it?`
- 077: `how do you think you know it, anyway?`
- 095: `tell me what you think you know and how you think you know it`

Keep: A creed: rhythmic, fixed, works in the first and second person.

Polish: Co ci się wydaje, że wiesz, i skąd ci się wydaje, że to wiesz? | Co mi się wydaje, że wiem, i skąd mi się wydaje, że to wiem? | Dlaczego wierzysz w to, w co wierzysz? [007 = 053 = 077; 038 first person; 095 polite form with „pan”; 001 and 007 share the third one.]

### E51. The litanies

Places:
- 022: `What’s true is already so` · `I want to believe that magic is fading out of the world`
- 023: `What’s true is already so, owning up to it doesn’t make it worse` · `that which can be destroyed by the truth should be`
- 060: `Litany of Tarski` · `Litany of Gendlin` · `whatever could be destroyed by the truth should be`

Keep: Tarski is a template with slots; Gendlin is short, rhythmic and identical in 22 and 23. One aphorism for "destroyed by the truth".

Polish: Co jest prawdą, już nią jest, a przyznanie tego niczego nie pogarsza | Jeśli X, chcę wierzyć, że X. Jeśli nie X, chcę nie wierzyć, że X | to, co może zostać zniszczone przez prawdę, powinno zostać zniszczone [022 = 023 (Gendlin); 022 (Tarski: „chcę nie wierzyć”, not „nie chcę wierzyć”); 023 = 060. Litania Tarskiego, Litania Gendlina.]

### E52. Five minutes by the clock

Places:
- 025: `thought about it for five minutes, by the motion of the minute hand`
- 026: `considering it for at least five minutes`
- 086: `think about it for at least`
- 096: `thinking for five minutes before giving up`

Keep: The short form must recall the long one.

Polish: pomyśleć przez pięć minut, odmierzonych ruchem wskazówki minutowej | co najmniej (przynajmniej) pięć minut | pięć minut namysłu, zanim się podda [Long form only in 025; short forms 026, 086, 096. Always „pięć minut”, never „chwila”.]

### E53. "Awakened as a scientist"

Places:
- 023: `You’re awakened as a scientist now` · `for ways, to test, your beliefs`
- 024: `You’re awakened as a scientist now` · `for ways, to test, your beliefs`
- 047: `after you awakened as a scientist`

Keep: 24 quotes 23 with the gasping commas.

Polish: Przebudziłeś się już jako naukowiec | zawsze… będziesz szukał… sposobów, żeby sprawdzić… swoje przekonania [023 = 024. The pauses are gasps; in 023 narration stands in place of the first one. 024 and 047 also „przebudzić się jako naukowiec”.]

### E54. "Only one thing that makes you a wizard"

Places:
- 023: `there being only one thing that makes you a wizard`
- 025: `There was only one thing that made you a wizard.`
- 078: `there’s only one thing that makes you a wizard`

Keep: Added link. Draco remembers Harry's sentence in 78 and it turns him: same wording.

Polish: tylko jedna rzecz czyni cię czarodziejem [023 (twice), 025 (past tense), 078. 023 test C has „jedno miejsce, które czyni cię czarodziejem”. In 078 Harry's voice says „Draco”, not „Draconie”.]

### E55. The experiment sheet

Places:
- 022: `Magic itself is fading`
- 023: `Magic itself is fading`

Keep: Added. Harry's list of hypotheses is printed in 22 and again with results in 23: copy every line.

Polish: Czary nie są dziś tak potężne jak wtedy, gdy zakładano Hogwart. | Zanika sama magia. [The observation and all six hypotheses are the same, letter for letter, in 022 and 023. Change both sheets or neither.]

### E56. Pretending to be pretending

Places:
- 022: `just pretend to be pretending to be a scientist`
- 024: `Just pretend to be pretending to be a scientist`

Keep: Identical, awkward on purpose.

Polish: po prostu udawaj, że udajesz naukowca [022 = 024.]

### E57. Wands that break, scratching at the dirt

Places:
- 007: `soon our wands will break` · `scratching at the dirt` · `The line of Francis Bacon and the blood of the Enlightenment` · `the blood of Atlantis`
- 022: `our wands will break in our hands`
- 025: `the blood of Atlantis`

Keep: Lucius's slogan needs one verb. Harry throws Draco's syntax back at him in 7. Lower-case „linia Merlina” (descent) is not the later device.

Polish: różdżki się połamią (połamią się nam w rękach) | grzebać w ziemi | linia Merlina, krew Atlantydy | linia Francisa Bacona i krew Oświecenia [007, 022, 025. Harry copies „linia … i krew …” and „grzebać w ziemi”. Lower-case „linia Merlina” is descent; the device is „Linia Merlina”.]

### E58. Permanent sacrifice

Places:
- 023: `a ritual that calls for a permanent sacrifice`
- 074: `a ritual requires permanent sacrifice`
- 090: `It requires the permanent sacrifice of a drop of blood`

Keep: Ritual term, one collocation.

Polish: rytuał, który wymaga trwałej ofiary | trwała ofiara z kropli krwi [023, 074, 090; 074 also „trwale poświęcony”. Not „stała” or „wieczna”.]

### E59. A potion's law

Places:
- 078: `A potion spends that which is invested in the creation of its ingredients` · `the sunlight which had been invested to create the acorns`

Keep: One crisp law; both verbs return in the same chapter.

Polish: Eliksir wydatkuje to, co włożono w stworzenie jego składników [078. „włożono w stworzenie” returns with the acorns.]

### E60. Who can do the impossible

Places:
- 025: `He can do the impossible. We can’t.` · `And we have to be \emph{more} impossible than him.`
- 078: `couldn’t do the impossible`
- 079: `If you think hard enough you can do the impossible.`
- 087: `part of the trick of doing the impossible`
- 114: `Shut Up and Do The Impossible`
- 115: `Shut Up and Do The Impossible`

Keep: Added link. One collocation, so that the title of 114–115 answers the earlier talk. The title is rude: „Zamknij się i…”, as 111 „Now shut up and think.”

Polish: dokonać niemożliwego | Zamknij się i dokonaj niemożliwego | niemożliwy [025, 078, 079 (twice), 087, titles of 114 and 115. 025 „jeszcze bardziej niemożliwi niż on” is a pun on it. 111 „A teraz zamknij się i myśl.”]

### E61. Something to protect

Places:
- 116: `Something to Protect`
- 117: `Something to Protect`
- 118: `Something to Protect`
- 119: `Something to Protect`
- 120: `Something to Protect`
- 121: `Something to Protect`
- 122: `Something to Protect` · `I had something to protect` · `The thing that you protect?`

Keep: The title of seven chapters is the phrase Harry says at the end, and Hermione asks about herself as "the thing": not „ktoś”. Decide in 122, then set the titles.

Polish: Coś, co trzeba chronić | miałem coś, co trzeba chronić | Czymś, co chronisz? [Titles 116–122 = Harry's sentence in 122. Hermione's question varies, as in English, but must keep „coś”, never „ktoś”.]

### E62. Roles, scripts, bounds

Places:
- 006: `step outside your own role as Professor McGonagall`
- 070: `drove you to break your bounds`
- 075: `carry out the \emph{role}`
- 086: `whether I’d carry out the`
- 090: `they just play roles` · `a picture in your head of a stern disciplinarian` · `she has given you a script to follow`
- 091: `reading from a script` · `the picture of a stern disciplinarian`
- 092: `break their bounds, since I never had them`
- 093: `breaking your bounds, or changing your role`
- 095: `role of Friend would require this of you` · `being a more logical creature than they` · `reading from a script`
- 096: `role of Friend ought to require this of you` · `being a more logical creature than they`
- 097: `We decide to screw the roles we’re supposed to play`

Keep: „Rola”, „scenariusz”, „obraz”, one phrase for "break one's bounds". 96 misquotes 95 slightly on purpose („approximate memory”).

Polish: odgrywać rolę | wyjść z roli | scenariusz, odstąpić od scenariusza | obraz surowej strażniczki dyscypliny | przekroczyć własne granice [006, 070, 075, 086, 090–097, 100. 096 misquotes 095 slightly on purpose: do not make them equal. Chapter title „Role”.]

### E63. PC and NPC

Places:
- 008: `PC or NPC, that is the question?`
- 075: `your PC self` · `turns you into an NPC`
- 080: `He is a PC, and they are wallpaper`
- 081: `did not consider her a PC`
- 088: `talking to NPCs again`

Keep: One pair of gaming terms, set in 8.

Polish: postać gracza | NPC (NPC-a, NPC-ami) [008, 075, 080, 081, 088.]

### E64. The rhythm of the play

Places:
- 075: `It’s just like a play!` · `before the end of Act~IV`
- 081: `The rhythm of the play demands it`
- 108: `Step into the role of a saviour out of plays`
- 109: `an actor in a play whose stupid author has never met a real eleven-year-old`

Keep: „Sztuka” (theatre), not „bajka”.

Polish: sztuka (sztuka teatralna) | Wymaga tego rytm sztuki | aktor w sztuce [075, 081, 108, 109. 108 „zbawca rodem z teatru”. Not „bajka”, „film”.]

### E65. Snapping fingers

Places:
- 008: `I can make anything I want happen just by snapping my fingers`
- 013: `I can make anything I want happen just by snapping my fingers`
- 018: `make absolutely anything happen by snapping his fingers`
- 019: `I snapped my fingers.`
- 072: `snap my fingers under the table`
- 074: `Tracey Davis snapped her fingers.`
- 075: `after that girl snapped her fingers`
- 081: `start snapping my fingers`
- 088: `snap your fingers, if you want to help her`

Keep: One phrase, „pstryknąć palcami”; 8 and 13 identical.

Polish: pstryknąć palcami | Mogę sprawić, że stanie się wszystko, co zechcę, wystarczy, że pstryknę palcami. [Full sentence identical in 008 and 013, reported in 018. Everywhere else „pstryknąć palcami”.]

### E66. The burning chicken

Places:
- 000: `setting fire to a chicken`
- 017: `Fawkes is a chicken` · `set fire to a chicken` · `there was no smell of burning`
- 018: `And the Headmaster had set fire to a chicken.`
- 070: `the Headmaster set fire to a chicken` · `smelled the chicken burning`
- 074: `set a chicken on fire`
- 075: `Now he sets chickens on fire.`
- 109: `incinerate a chicken`

Keep: One flat phrase, „podpalił kurczaka”. "No smell of burning" is a clue solved in 70. No „feniks” in 0.

Polish: podpalić kurczaka (dyrektor podpalił kurczaka) | nie czuło się swądu spalenizny [000, 017, 018, 070, 074, 075, 109. „swąd” in 017 is the clue that 070 solves. No „feniks” in 000.]

### E67. I bit a maths teacher

Places:
- 000: `He once bit a math teacher`
- 002: `I won’t bite anyone who doesn’t bite me first`
- 008: `I don’t bite anyone who doesn’t bite me first`
- 018: `bite anyone who didn’t bite me first`
- 020: `I bit a maths teacher`

Keep: The teacher is a woman: „nauczycielka” already in 0. „Nie gryzę” keeps the idiom.

Polish: ugryźć nauczycielkę matematyki | nie gryzę (nie ugryzę) nikogo, kto nie ugryzie mnie pierwszy [000, 002, 020: the teacher is a woman. 002 = 018 „nie ugryzę”; 008 „nie gryzę”.]

### E68. "Just kidding! RAVENCLAW!"

Places:
- 010: `Just kidding! RAVENCLAW!`
- 011: `Just kidding!`
- 016: `Just kidding! RAVENCLAW!` · `Slytherin! Just kidding! Ravenclaw!`

Keep: Quoted by speakers of both sexes; the Hat is feminine (Tiara): a genderless „To żart!” serves all.

Polish: Żartuję! [010, 011, 016 (twice). Present tense, because the Hat, Fred and Harry say it: no „żartowałam”.]

### E69. The impudent youngster

Places:
- 010: `an impudent youngster and told her to get off my lawn` · `You sly little bastard`
- 012: `she was an impudent youngster and she should get off its lawn`
- 061: `I’m an impudent youngster and I should get off its lawn.`

Keep: A feminine noun that McGonagall can say of herself („smarkula”). "You sly little…" must fit a boy and a Tiara.

Polish: bezczelna smarkula | wynosić się z mojego (jej) podwórka | Ty przebiegły mały draniu [010, 012, 061.]

### E70. The Sorting Hat's offer

Places:
- 010: `my conversation with the one who became the Dark Lord`
- 014: `I see why the Sorting Hat offered you Hufflepuff`
- 068: `the Sorting Hat offered you that House`
- 108: `the Sorting Hat offered you Hufflepuff` · `I received a similar offer and warning`

Keep: Added link: 108 reveals that Riddle got Harry's offer and warning. In 10 give no House, name or age for "the one who became the Dark Lord".

Polish: mojej rozmowie z tym, który został Czarnym Panem | Tiara Przydziału (za)proponowała panu Hufflepuff | podobną propozycję i podobne ostrzeżenie [010 must give no name, house or age. 014, 068, 108 share „proponować”.]

### E71. Turning into a cat

Places:
- 002: `You turned into a cat!`
- 014: `like he’d just turned into a cat`
- 020: `as if he’d just turned into a cat`
- 039: `as though he’d just turned into a cat`

Keep: One simile, always the same.

Polish: jakby właśnie zamienił się w kota | Zamieniła się pani w kota! [014 = 020 = 039; 002 and 014 „zamienić się”, not „zmienić się” or „przemienić się”.]

### E72. Taking over the world

Places:
- 004: `World domination is such an ugly phrase. I prefer to call it world optimisation.`
- 006: `World domination is such an ugly phrase. I prefer to call it world optimisation.` · `you’re trying to take over the world?`
- 008: `I’d like you to help me take over the universe`
- 070: `wants to take over the world`
- 073: `optimize`
- 086: `he wanted to take over the world`

Keep: Epigraph and line identical; świat and wszechświat distinct. In 73 the slip is covered with "optimize" (added): same root as in 6.

Polish: „Panowanie nad światem” to takie brzydkie określenie. Wolę to nazywać optymalizacją świata. | zawładnąć światem | zawładnąć wszechświatem | zoptymalizować [004 = 006 with the quotation marks. „zawładnąć światem” in 006, 024, 033, 047, 070, 073, 086; „wszechświatem” only in 008.]

### E73. "A little bit Dark and a whole lot Slytherin"

Places:
- 029: `He’s a little bit Dark and a whole lot Slytherin.`
- 122: `David Monroe was a little bit Dark and a whole lot Slytherin`

Keep: Added link. Hermione concedes Harry's old verdict just when it is wrong: same sentence.

Polish: odrobinę mroczny i okropnie ślizgoński | to samo co być złym [029 = 122.]

### E74. Light Lord, Light Side

Places:
- 020: `you’re a Light Lord`
- 034: `take the Mark of a single leader`
- 035: `endorsing a Light Mark`
- 055: `your credentials as a Light Lord`
- 087: `Light Side of the Force`
- 093: `the Light Side of the Force`

Keep: Pairs must stay audible: Czarny Pan / Jasny Pan, Mroczny Znak / Jasny Znak. Star Wars: „Jasna Strona Mocy”.

Polish: Jasny Pan | Jasny Znak | Jasna Strona (Mocy) [Pairs with Czarny Pan, Mroczny Znak, mroczna strona. 034 „przyjąć Znak” (capital).]

### E75. "It's not healthy for you"

Places:
- 090: `I don’t think it’s healthy for you`
- 122: `I don’t think it’s healthy for you`

Keep: Added link. McGonagall's helpless line returns as Hermione's gentle one, both about responsibility.

Polish: myślę, że to niezdrowe, żebyś… [090 = 122.]

### E76. "Awful" and "horrible" person

Places:
- 084: `Are you going to tell me, Miss~Granger, that I am an awful person?` · `I’m a horrible person`
- 122: `maybe he was an awful person` · `that’s horrible`

Keep: Hermione quotes her outburst from 84: same adjectives.

Polish: okropny człowiek | to okropne [084 (Hermione of herself, then Quirrell) = 122. „straszna” in 084 is Hermione's second adjective and stays different.]

### E77. "I'm just very creative"

Places:
- 016: `I’m not a psychopath, I’m just very creative`
- 039: `I’m not evil, I’m just very creative`

Keep: Same structure and adverb.

Polish: nie jestem psychopatą, jestem po prostu bardzo kreatywny | nie jestem zły, jestem po prostu bardzo kreatywny [016 (epigraph = text), 039.]

### E78. Books

Places:
- 001: `E}{very} inch of wall space is covered by a bookcase`
- 007: `You can never have enough books` · `Do you think I bought you enough books?`
- 036: `Every inch of wall space is covered by a bookcase`
- 043: `You can never have enough books…but you certainly tried` · `Do you think I bought you enough books?`

Keep: 36 reprints the opening of 1; 43 replays the farewell of 7: copy both.

Polish: Każdy cal ściany zasłaniają regały z książkami | Jak myślisz, kupiłem ci dość książek? | Książek nigdy nie dość [036 copies the paragraph of 001, now with „kawałków drewna” in both. 043 copies 007, also „ale na pewno się starałeś” and „porządna próba”.]

### E79. Books and stories betray you

Places:
- 027: `Your books betrayed you, Potter`
- 091: `Your books betrayed you, Potter.`
- 121: `I hope your books have also told you why`

Keep: Same sentence in 27 and 91; see also Snape and Lily.

Polish: Książki cię zdradziły, Potter. Nie powiedziały ci tej jednej rzeczy, którą musiałeś wiedzieć. | książki powiedziały panu również, dlaczego [027 = 091, but 027 has „Z opowieści” and 091 „Z książek”, as in English. 121 answers with the same verb, and Harry replies „Powiedziały”.]

### E80. Drop dead

Places:
- 022: `Drop dead.` · `Aw, you say the most romantic things.`
- 121: `Drop dead, Potter.`

Keep: Affectionate in 121. Same phrase; not a phrase of real anger.

Polish: Niech cię szlag trafi [022 = 121 („Niech cię szlag trafi, Potter.”). Dry in 121, never angry.]

### E81. No kissing!

Places:
- 036: `No kissing!`
- 044: `I told you, no kissing!`
- 046: `I told you, no kissing!`
- 047: `I told you, no kissing!`
- 122: `No kissing!`

Keep: A short cry fit for gossip and quotation („Żadnego całowania!”).

Polish: Żadnego całowania! | Mówiłem ci, żadnego całowania! [036 = 122; 044 = 046 = 047.]

### E82. Pregnant headlines

Places:
- 007: `Draco Malfoy Pregnant`
- 042: `Boy-Who-Lived gets Draco Malfoy pregnant?`
- 072: `GETS DRACO MALFOY PREGNANT`

Keep: The verb must work with a male and a female subject.

Polish: zrobił (zrobiła) dziecko Draconowi Malfoyowi [007, 042, 072. Not „zaszedł” or „jest w ciąży”.]

### E83. Comed-Tea

Places:
- 007: `something surprising is bound to happen which makes you spill it` · `Not really thinking about it, Harry pulled the ring on his next can`
- 008: `Unnoticed, the green drink once again rose to her lips` · `can of pop`
- 012: `the urge to drink another Comed-Tea`
- 014: `So that’s how the Comed-Tea works!` · `feel an impulse to drink`
- 040: `an impulse to drink a Comed-Tea first`
- 046: `This is the last of my supply`

Keep: The drink does not cause events, it makes you thirsty before them: keep the absent-minded reaching and one noun for "urge / impulse". In 8 Harry hides the name.

Polish: naszła go (mnie) ochota | nabiera się ochoty, żeby się napić | niepostrzeżenie [008 („naszła ją właśnie ochota, żeby się czegoś napić”), 012, 014, 040 share „ochota”: this is the clue to how Chicherbata works. Never say that the drink causes the event outside Harry's wrong theory. 008 „puszka oranżady” hides the name.]

### E84. Tick

Places:
- 088: `Tick.`
- 098: `Ting.`

Keep: Two different sounds. Do not vary the ticks or the refrain "he still didn't realize".

Polish: Tik. | Dzyń. | do Harry’ego nadal nie docierało [088 all ticks the same; 098 all „Dzyń.”. Do not vary the refrain.]

### E85. Doom doom doom

Places:
- 030: `Doom doom doom`
- 072: `Doom doom doom` · `They were all doomed`
- 078: `DOOM DOOM DOOM`

Keep: Sung to the Imperial March: a stressed syllable that can be chanted, not „zagłada”. Same in all; the pun with "doomed" if possible.

Polish: Zgon zgon zgon | zgubiony [030 = 072 = 078. „Zgubione” is Susan's running joke in 072 („zgubiony, i to na całej podłodze”): do not change one of the series alone.]

### E86. Marching songs and cries

Places:
- 019: `Blood for the blood god!`
- 030: `Blood for the blood god!` · `Don’t be frightened, don’t be sad` · `For Chaos!`
- 033: `Blood for the blood god!` · `Blubbled for the blubbled glub!` · `For Sunshine!`
- 078: `Our blood for Neville! Our souls for Neville!`

Keep: The Warhammer cry must allow a gargled version. The three army cries share one pattern.

Polish: Krew dla Boga Krwi! | Czaszki dla Tronu Czaszek! | Bulbew dla Bulbulga Bulbwi! | Za Chaos! / Za Słońce! / Za Smoki! | Nasza krew dla Neville’a! Nasze dusze dla Neville’a! | Nie bój się i otrzyj łzy, / Skrzywdzim tylko, gdyś jest zły [All cries keep „Za…!” or „… dla …”. The gargled line mirrors the cry word for word. The song in 030 is sung: keep the beat and the rhymes. The cry does not occur in 019 (map error).]

### E87. Merlin says

Places:
- 030: `Merlin says`
- 033: `Merlin Says on Three` · `Merlin says do not shoot`

Keep: The game Simon says; one phrase.

Polish: „Merlin mówi” [Never „Merlin każe”. The formula alone makes an order binding in 030 and 033.]

### E88. Be prepared

Places:
- 006: `That’s the Boy Scout’s marching song!` · `As through life you march along`
- 051: `that’s the Boy Scout’s marching song…` · `as through life you march along`
- 115: `be prepared for a life that includes mountain trolls`

Keep: Tom Lehrer. One singable line that 115 can extend.

Polish: Bądź gotów! Tak brzmi harcerski marsz! Bądź gotów! Maszeruj przez życie, ile sił w nogach masz! | Bądź gotów na życie, w którym trafiają się górskie trolle [006 is the source; 051 and 115 quote it. Not „Czuwaj!”: 115 must be able to extend the line.]

### E89. The Incidents

Places:
- 007: `the Incident with the Science Project` · `the Incident at the Potions Shop`
- 012: `the Incident with the Sorting Hat`
- 014: `the Incident with the Sorting Hat`
- 021: `the Incident with the Sorting Hat`
- 065: `the Incident with Rescuing Bellatrix`
- 085: `the Incident with Rescuing Bellatrix`
- 086: `the Incident with the Science Project`
- 093: `the Incident with the Science Project`

Keep: Capital „Incydent z…”; never explained.

Polish: Incydent z Projektem Naukowym | Incydent w Sklepie z Eliksirami | Incydent z Tiarą Przydziału | Incydent z Ratowaniem Bellatriks z Azkabanu | Incydent na eliksirach (021) [Capital I and capital nouns; never explain the Science Project.]

### E90. Get rid of the Snitch; buy a clock

Places:
- 007: `Get rid of the Snitch` · `Buy…a…clock.`
- 027: `added directly onto the House points total.`
- 034: `play Quidditch without the Snitch` · `just buy a clock`
- 104: `JUST BUY A CLOCK` · `eliminating the Snitch`
- 116: `give up on those gibbering slow-coaches`

Keep: One phrase, „kupić zegar”. The scoring rule of 27 returns in 104 as the mechanism of Quirrell's plot (added).

Polish: Pozbyć się znicza | Kupcie… sobie… zegar | kupić zegar | KUPCIE SOBIE ZEGAR | likwidacja znicza | dolicza się bezpośrednio do punktacji domów [The banner in 104 repeats 007. 104 and 116 share „likwidacja znicza”.]

### E91. Three wishes, one plot

Places:
- 031: `Professor Quirrell’s Christmas wish`
- 034: `I shall grant three wishes using a single plot` · `Slytherin to win the House Cup` · `Ravenclaw to win the House Cup`
- 035: `teach Battle Magic again next year`
- 100: `teach Battle Magic next year`
- 104: `he had promised that three wishes would be granted`

Keep: „Puchar Domów” distinct from „Puchar Quidditcha”. The burned wish in 34 gives no hint.

Polish: gwiazdkowe życzenie | spełnię trzy życzenia za pomocą jednej intrygi | obiecał spełnić trzy życzenia | Puchar Domów | uczyć magii bojowej [Puchar Domów is not Puchar Quidditcha. 034 gives no hint of the burned wish.]

### E92. Ides of May

Places:
- 017: `Ides of May`
- 060: `the Ides of May`
- 100: `Ides of May`
- 102: `Ides of May`

Keep: „Idy majowe” everywhere; McGonagall's date for the Defence Professor comes true.

Polish: idy majowe [Lower case, in every place. In 102 the date is reached: „Gdy nadeszły idy majowe”.]

### E93. Thursdays

Places:
- 014: `endlessly repeating loop of Thursdays`
- 017: `There must have been something about Thursdays in Hogwarts.` · `There must have been something about Harry Potter.`
- 021: `let’s not even think about Thursday`
- 109: `on the first Thursday of this year`
- 111: `decision made on First Thursday`

Keep: Same refrain in 17; the day must be findable in 109 and 111.

Polish: Coś musiało być w tych czwartkach w Hogwarcie. | Coś musiało być w tym Harrym Potterze. | w pierwszy czwartek roku szkolnego | w Pierwszy Czwartek [The two sentences in 017 are parallel: „w tych”, „w tym”. The capitals in 111 stay.]

### E94. "Mess with time"; NO

Places:
- 017: `Do not mess with time`
- 060: `the single word “NO”`

Keep: Shaky, identical warnings.

Polish: Nie igraj z czasem | „NIE” [Both are complete messages on paper; add nothing.]

### E95. Constant vigilance

Places:
- 063: `So much for constant vigilance.`
- 086: `Constant vigilance!`
- 095: `The state of constant vigilance`
- 097: `Constantly Vigilant`

Keep: Canon „stała czujność”; 97 needs a form that serves as a label.

Polish: stała czujność | Stała czujność! | I tyle jest warta stała czujność. | Zachowuje Stałą Czujność [Never „nieustanna” or „ciągła”. Capitals in 097.]

### E96. Red slippers

Places:
- 017: `three red slippers for left feet`
- 062: `two umbrellas and three red slippers for left feet`
- 119: `three slippers for left feet`

Keep: Exact inventory.

Polish: dwa parasole i trzy czerwone kapcie na lewą nogę | trzy kapcie na lewą nogę (119) | czerwone kapcie (074) [Exact inventory; not „pantofle”, not „na lewe nogi”. 119 has no colour in English.]

### E97. Get off your rocker

Places:
- 057: `All right, you primitive screwheads! Listen up!`
- 058: `Broomstick!` · `All right, you primitive screwheads!`
- 061: `a Muggle artefact called a rocker, and they call it that because you’d have to be off your rocker to ride one` · `A rocket,” said the half-blood Potions Master`
- 063: `had ridden the rocker out of Azkaban`

Keep: A mishearing of „rakieta” that contains madness (proposal: „wariakieta”); 58 uses „rakieta”. Boomstick/broomstick: „miotła” last. 57 and 58 are one text.

Polish: Dobra, wy prymitywne zakute łby! Słuchać mnie! Widzicie to? To… Jest… Moja… Grzmiotła! | wariakieta | Rakieta (Snape, 061) [„Grzmiotła” = grzmot + miotła, for boomstick/broomstick; the next line is „I stał się huk”. It must come last. „Wariakieta” also in 063.]

### E98. Tolkien

Places:
- 006: `Like you’re Frodo Baggins`
- 017: `You cannot pass!`
- 018: `I am not a meek little Frodo` · `my Gandalf`
- 062: `when Gandalf first suspected`
- 098: `I come back to you now`
- 119: `rings that really should’ve been dropped into volcanos`
- 122: `the magnitude of his own folly was at last laid bare`

Keep: Known Polish Tolkien wording; 122 is misquoted on purpose.

Polish: Góra Przeznaczenia | Nie przejdziesz! | Drużyna | Wracam do ciebie… teraz, gdy odwrócił się… | Złość często sama siebie złością niszczy (017) | I ujrzał wreszcie cały ogrom własnego błędu [Wording after the published translation by Maria Skibniewska, also in 064; do not reword. The line in 098 is cut off on purpose. The quotation in 122 is inexact on purpose; do not correct it.]

### E99. Darth Vader

Places:
- 000: `like if Darth Vader were his doting father`
- 007: `be like if Darth Vader were his doting father`
- 021: `a boy raised by Darth Vader`
- 078: `I find your lack of skepticism disturbing`
- 097: `true from a certain point of view`

Keep: 0 and 7 match; the film lines follow the Polish version.

Polish: gdyby jego czułym tatusiem był Darth Vader | Twój brak sceptycyzmu jest niepokojący. | prawdziwe z pewnego punktu widzenia | Jasna Strona Mocy [000 and 007 share the clause.]

### E100. Genesis

Places:
- 015: `And there was evening and there was morning, the first day.`
- 047: `And there was light.`
- 058: `And there was noise.`
- 122: `it was evening and it was morning, the last day`

Keep: Genesis 1, Biblia Tysiąclecia; 58 parodies 47, 122 closes 15.

Polish: I tak upłynął wieczór i poranek — dzień pierwszy. | I tak upłynął wieczór i poranek — dzień ostatni. | I stała się światłość. | I stał się huk. [Biblia Tysiąclecia. 122 repeats 015 with one word changed, including the opening „I”.]

### E101. The tiniest smidgen

Places:
- 020: `the tiniest smidgen of common sense`
- 041: `tiniest smidgen of romance`
- 045: `the tiniest smidgen of romance`

Keep: One word for smidgen.

Polish: krztyna (choć krztynę, ani krztyny) [020, 041, 045. Not „odrobina”.]

### E102. Son of a mudblood

Places:
- 007: `son of a mudblood`
- 013: `Son of a mudblood`
- 027: `You son of a mudblood!`
- 033: `son of a mudblood`

Keep: „Syn szlamy”; it is about Lily and wounds Snape in 27. In 47 Draco moves from „szlama” to „mugolak”: never swap them.

Polish: syn szlamy | Ty synu szlamy! [Never „syn mugolaczki”. Snape repeats it in 027.]

### E103. The last scion

Places:
- 027: `last scion of the Noble and Most Ancient House of Longbottom—`
- 030: `I am Neville, last scion of Longbottom!`
- 038: `last scion of Longbottom`
- 067: `Last Scion of Longbottom`
- 078: `last scion of Longbottom`
- 080: `its last scion`
- 081: `heir and last scion of the Potters`

Keep: One noun („ostatni potomek”). Neville cannot say it in 27 and shouts it in 30.

Polish: ostatnia latorośl | Jestem Neville, ostatnia latorośl szlachetnego i starożytnego rodu Longbottomów… (027) | Jestem Neville, ostatnia latorośl rodu Longbottomów! (030) | ostatnia żyjąca latorośl starożytnego rodu (084) [030 opens like 027: „Jestem Neville”. „Jam jest” is kept for „hight” (E104). Without „last”, „dziedzic Malfoyów” is fine.]

### E104. Noble duels

Places:
- 067: `I hight Daphne, of the Noble and Most Ancient House of Greengrass!` · `Greengrass of Sunshine!`
- 069: `I hight someone knocking!` · `Greengrass of Sunshine and Blue Skies` · `the Sparkly Unicorn Princess`
- 122: `Sparkling Unicorn Princess`

Keep: One archaic verb for "hight" that can be misused on a door. Hermione half remembers the Princess in 122.

Polish: Jam jest Dafne ze szlachetnego i starożytnego rodu Greengrassów! Greengrass ze Słońca! | Jam jest słyszący, iż ktoś kołacze! Kołatanie z Wrót! | Pokaż, co potrafisz | Iskrząca Księżniczka Jednorożców [Goyle's line parodies the pattern „X z Y” („Greengrass ze Słońca”). Same Princess in 069 and 122.]

### E105. Hero, heroine, sidekick

Places:
- 068: `Can I be a hero too?`
- 069: `my name practically spells out ‘heroine’ except for the extra ‘m’` · `Society for the Promotion of Heroic Equality for Witches`
- 070: `I mean heroinic` · `NOBODY’S SIDEKICK` · `he said I should be happy to be just a sidekick`
- 122: `Remembered by history as the sidekick of Hermione Jean Granger` · `I’m done with trying to be a heroine`

Keep: HERMIONA minus M = HEROINA: use *heroina* here and „heroiniczny” in 70. Role = bohater, girls = bohaterka. One noun for sidekick. The society's initials should recall canon WESZ and match the \SPHEW macro.

Polish: bohaterka | heroina (only the name joke in 069) | heroiniczny | pomocnica, NICZYJA POMOCNICA | pomocnik (Harry, 122) | HECA [„Heroiczny / heroiniczny” is a slip in 070; do not smooth it. 122 answers 070.]

### E106. Only twelve

Places:
- 063: `I’m only twelve`
- 068: `I’m only twelve`
- 069: `You \emph{are} twelve.` · `She is a twelve-year-old girl, Albus!`

Keep: Short refrain.

Polish: Mam dopiero dwanaście lat | Pani naprawdę ma dwanaście lat | dwunastoletnia dziewczynka [„Dopiero”, not „tylko”.]

### E107. "You could not confirm or deny"

Places:
- 072: `you could not confirm or deny that the true master of the conspiracy` · `I cannot confirm or deny that I possess magical artifacts of incredible power.`

Keep: The formula returns within the chapter.

Polish: nie mógłbyś ani potwierdzić, ani zaprzeczyć | Nie mogę ani potwierdzić, ani zaprzeczyć [Formula repeated within 072.]

### E108. "Going to go horribly wrong"

Places:
- 069: `This is going to go horribly mind-bogglingly wrong somehow`
- 072: `predictably going to go horribly wrong` · `mind-bogglingly wrong`

Keep: Same comic adverbs.

Polish: potwornie, niewyobrażalnie źle się skończy (069) | potwornie źle się skończy (072) | pójdzie niewyobrażalnie źle (072) [Word order is free; the two adverbs are not.]

### E109. The only sane person in Hogwarts

Places:
- 069: `the only sane person in Hogwarts`
- 071: `the only sane person in Hogwarts any more`
- 119: `Dumbledore was the only sane person`

Keep: The joke turns into the truth: one phrase.

Polish: jedyna normalna osoba w Hogwarcie | jedyna normalna osoba (119) [Not „rozsądna” or „przy zdrowych zmysłach”: 119 turns the joke of 069 into the truth. 066 has „jedyna rozsądna osoba” for „sensible”.]

### E110. Nothing really bad happens in Hogwarts

Places:
- 006: `Hogwarts is the safest place for magical children`
- 014: `five decades ago was the last time a student died`
- 018: `No student has died in this castle for fifty years.`
- 035: `nothing \emph{really} bad ever happens to students in Hogwarts` · `the murder of one student five decades ago`
- 065: `falsely accused of murdering a student, five decades ago`
- 070: `nothing \emph{really} bad ever happens in Hogwarts, right?`
- 071: `0\% fatality rate`
- 090: `Nobody has died in Hogwarts in fifty years, you said that when you locked it`

Keep: Irony that ripens in 89. Keep "fifty years" and "really".

Polish: Od pięćdziesięciu lat żaden uczeń nie umarł w tym zamku | Od pięćdziesięciu lat nikt w Hogwarcie nie umarł | nigdy nie przytrafia się / nie dzieje się nic \emph{naprawdę} złego | zamordowanie kogoś z uczniów [Keep „pięćdziesiąt lat” and the stress on „naprawdę”. The victim has no gender in 014, 035 and 065.]

### E111. The cavern room

Places:
- 071: `an empty rock cavern with a single door, pierced by many dark openings` · `torch of ancient style`
- 076: `the empty rock cavern pierced by many dark openings, lit by a torch of ancient style`

Keep: Added link. The reader should recognise Snape's meeting place with Felthorne before it is named.

Polish: pusta skalna pieczara, podziurawiona licznymi ciemnymi otworami | pochodnia w starożytnym stylu, która buchnęła płomieniem [Same words in 071 and 076; 076 does not name the room.]

### E112. The fifty Galleons

Places:
- 071: `extremely generous pay of fifty Galleons`
- 076: `Your payment, Miss~Felthorne` · `Fifty facets`

Keep: Same number and noun for pay.

Polish: zapłata | pięćdziesiąt galeonów | pięćdziesiąt faset [The same noun „zapłata” in 071 and 076.]

### E113. Ravenclaw and evil: "Clever kids in Ravenclaw"

Places:
- 009: `Clever kids in Ravenclaw, evil kids in Slytherin`
- 010: `Clever kids in Ravenclaw, evil kids in Slytherin`

Keep: The Hat quotes Harry word for word.

Polish: Bystre dzieciaki do Ravenclawu, złe do Slytherinu, kandydaci na bohaterów do Gryffindoru, a wszyscy, którzy odwalają prawdziwą robotę, do Hufflepuffu [The Hat in 010 quotes 009 letter for letter.]

### E114. The epigraphs that return in their own chapters

Places:
- 003: `But then the question is—who?`
- 005: `required a supernatural intervention for him to have your morality given his environment`
- 006: `You think your day was surreal? Try mine.`
- 007: `Your dad is almost as awesome as my dad.`
- 008: `challenging my ingenuity is a dangerous sort of project` · `challenging my ingenuity is a dangerous project`
- 009: `You never did know what tiny event might upset the course of your master plan.`
- 012: `Wonder what’s wrong with`
- 013: `That’s one of the most obvious riddles I’ve ever heard`
- 017: `You start to see the pattern`
- 087: `supernatural intervention} for him to have`

Keep: Each opening quote equals the line in the text. The one in 5 is spoken only in 87, to Hermione about Draco: „twoja” is hers.

Polish: Ale w takim razie pytanie brzmi: kto? | Żeby w takim otoczeniu wyrosła w nim taka moralność jak twoja, musiałaby się wtrącić jakaś siła nadprzyrodzona | Zaczynasz dostrzegać wzorzec, słyszeć rytm świata. | To rzeczywiście brzmi jak coś w moim stylu, prawda? | Nigdy nie wiadomo, jaki drobiazg może pokrzyżować twój misterny plan. [Change an epigraph only together with the line in the text (003, 006, 007, 009, 012–018; 005 with 087). 008 varies in English too.]

### E115. Surreal life

Places:
- 006: `You think your day was surreal? Try mine.`
- 008: `tends to make your life a lot more surreal`
- 013: `making your existence more and more surreal`
- 025: `To make people’s lives`

Keep: „Surrealistyczny” throughout.

Polish: surrealistyczny | Myślisz, że to ty miałaś surrealistyczny dzień? Spróbuj przeżyć mój. [Feminine „miałaś”: Harry thinks it at McGonagall. Same form in the epigraph of 006.]

### E116. Child prodigies

Places:
- 006: `one of those child prodigies`
- 009: `To flash and fade like so many other child prodigies`
- 010: `of flashing and fading like so many other child prodigies`
- 122: `just being a child prodigy`

Keep: „Cudowne dziecko”; the Hat quotes 9 in 10.

Polish: cudowne dziecko | błysnąć i zgasnąć jak tyle innych cudownych dzieci [009 = 010 = 011.]

### E117. Gold and silver

Places:
- 004: `a ton of silver`
- 006: `delivering a ton of silver to Gringotts`
- 027: `trick with the gold and silver`
- 032: `The gold and silver trick would’ve taken work`

Keep: The same scheme: „sztuczka ze złotem i srebrem”.

Polish: tona srebra | sztuczka ze złotem i srebrem [027 and 032 name the scheme of 004.]

### E118. The perfect Occlumens

Places:
- 027: `Worse, you might not know you were dealing with a perfect Occlumens` · `good at pretending to be other people` · `exactly twenty-seven spells`
- 047: `I was trained by Mr~Bester`
- 049: `the full set of twenty-seven spells`
- 111: `perfect Occlumens`

Keep: A term: „doskonały oklumenta”. „Udawać” is the key verb. The number 27 recurs.

Polish: doskonały mistrz oklumencji | udawać innych ludzi | dwadzieścia siedem zaklęć [Glossary wins over the old proposal „oklumenta”. The number and „zaklęcia” link 027 and 049.]

### E119. Yermy Wibble

Places:
- 003: `An old and respected journalist, Yermy Wibble` · `found nailed to the newsroom wall`
- 034: `There was a man named Yermy Wibble` · `Their empty skins inspired nothing but fear`
- 039: `nailing the skins of Yermy Wibble’s family to a newsroom wall`

Keep: Same name, „skóra” and „redakcja”; leave the horror intact.

Polish: Yermy Wibble | skóra, skóry | przybita do ściany w redakcji [Do not soften „samą tylko skórę” or „puste skóry”.]

### E120. Evil Potions Master

Places:
- 018: `Hogwarts needs an evil Potions Master`
- 028: `evil Potions Master`
- 077: `evil Potions Master`
- 104: `evil Potions Master`
- 121: `evil Potions Master`

Keep: Fairy-tale adjective: „zły mistrz eliksirów”.

Polish: zły mistrz eliksirów [Fairy-tale adjective in every place; not „niedobry”, „podły”.]

### E121. Something wrong with

Places:
- 012: `Wonder what’s wrong with`
- 014: `There was something wrong with Harry Potter.`
- 017: `whatever’s wrong with Professor Quirrell`
- 020: `exactly what was wrong with me`

Keep: One idiom links Harry and Quirrell.

Polish: co jest nie tak z… | Z Harrym Potterem było coś nie tak. | cokolwiek jest nie tak z profesorem Quirrellem [One idiom for Harry and Quirrell; 000 and 049 also use it.]

### E122. Losing the first mentor

Places:
- 020: `you will lose him, and the manner in which you lose him`
- 063: `the manner in which he had lost his first mentor`

Keep: 63 answers 20: same verbs, and "one way or another" stays open.

Polish: pierwszy mentor | w taki czy inny sposób go utracisz, a od tego, jak go utracisz, może zależeć, czy kiedykolwiek będzie ci dane go odzyskać | a od tego, jak utracił swojego pierwszego mentora, mogło zależeć, czy kiedykolwiek będzie mu dane go odzyskać [Same verbs: utracić, zależeć, odzyskać. „Mentor”, not „mistrz” (019, 020, 024, 063, 076, 119).]

### E123. Rabbits and hats

Places:
- 078: `pull miracles out of his hat`
- 080: `I have no rabbits in my hat, Harry`
- 089: `amazing rabbit out of your hat`

Keep: „Królik z kapelusza”.

Polish: wyciągać cuda z kapelusza | wyciągnąć królika z kapelusza | Nie mam w kapeluszu żadnych królików [078, 080, 089.]

### E124. The infirmary at the end

Places:
- 065: `sky-lit on all four sides` · `White beds in long rows`
- 082: `sky-lit on all four sides` · `white beds in long rows`

Keep: Added link. In 82 the room is unnamed and known only by its description: repeat 65.

Polish: ze światłem padającym z okien w dachu ze wszystkich czterech stron | długie rzędy białych łóżek [082 does not name the room: do not add „skrzydło szpitalne”.]

### E125. The moon over the graveyard

Places:
- 113: `T}{he} gibbous moon riding higher in the cloudless sky, the stars and wash of the Milky Way visible in all their majesty within the darkness`
- 114: `T}{he} gibbous moon riding higher in the cloudless sky, the stars and wash of the Milky Way visible in all their majesty within the darkness`

Keep: Added link. 114 reopens the sentence that opens 113: identical.

Polish: Garbaty księżyc sunący coraz wyżej po bezchmurnym niebie, gwiazdy i jasna smuga Drogi Mlecznej w całym swym majestacie pośród ciemności [113 and 114 identical up to the colon.]

### E126. Snake words: a fixed vocabulary

Places:
- 049: `heir of Slytherin`
- 058: `the prison with life-eaters` · `probably the schoolmaster` · `my guardian Charm was dispelled` · `the protector man` · `If we never meet again, teacher`
- 065: `says he is not life-eater` · `Schoolmaster thinks that`
- 066: `girl-child friend think I am evil`
- 102: `In prison with life-eaters` · `I heard of from the schoolmaster` · `it should not matter now, teacher`
- 104: `the life-eaters’ confederates`
- 105: `I have plan to stop even schoolmaster` · `your girl-child friend` · `I’m sorry, teacher`
- 107: `Do not sense life-eaters`
- 108: `Potions-maker had to work in secret` · `Tell me, teacher`
- 109: `believe himself to be schoolmaster` · `Decision is up to you, teacher`
- 111: `your girl-child friend`
- 112: `horcrux of girl-child`
- 113: `Your power over life-eaters`
- 114: `Life-eaters will pursue you always` · `Guardian Charm secret` · `might not have considered, teacher`
- Term also in: 012, 047, 051, 052, 053, 054, 059, 106

Keep: Set once: life-eater (clearly not „śmierciożerca”), schoolmaster (not „dyrektor”), guardian Charm (not „patronus”), protector man, girl-child friend / boy-child friend (cold), Potions-maker, „nauczycielu” (carries the affection), „chłopcze”. Dropped articles become missing „być”, clipped order; never mistakes.

Polish: życiożerca | mistrz szkoły | zaklęcie strażnika | człowiek-obrońca, obrońcy | mała przyjaciółka | mały przyjaciel | warzyciel eliksirów | klepsydra | nauczycielu | chłopcze | dziedzic Slytherina [Never „dementor”, „dyrektor”, „patronus”, „auror”, „zmieniacz czasu” in snake speech, except „Rzuć patronusa” in 052, where the English has “Patronus”. Clipped syntax, no mistakes. „Życiożercy” in the note of 104 is a clue.]

### E127. "Doing science" as a romance

Places:
- 087: `You can’t do science with two people at once!`
- 093: `the Light Side of the Force`

Keep: "Doing science" is heard as having an affair: „uprawiać naukę” wherever they do science.

Polish: uprawiać naukę (z kimś) | Nie można uprawiać nauki z dwiema osobami naraz! [Also in 007 and 008, so that 087 can misfire.]

### E128. Dumbledore as a verb

Places:
- 024: `Dumbledoring`
- 119: `going to pull Merlin’s name on you`
- 122: `I’m going to have to Dumbledore you`

Keep: One coinage („zdumbledorować”) for 24 and 122.

Polish: dumbledorowanie | zdumbledorować | zasłaniać się / zasłonić się Merlinem [024 and 122 share one coinage. Not „po dumbledore’owsku”.]

### E129. The Girl-Who-Revived

Places:
- 118: `Girl-Who-Revived`
- 119: `Girl-Who-Revived`
- 122: `Girl-Who-Revived`

Keep: Mirrors „Chłopiec, Który Przeżył” (proposal: „Dziewczyna, Która Ożyła”); no „Zmartwychwstała”.

Polish: Dziewczyna, Która Ożyła [Declines: Dziewczyny, Dziewczynę, Dziewczynie, Która Ożyła. Mirrors „Chłopiec, Który Przeżył”. Not „Dziewczynka”, not „Zmartwychwstała”.]

### E130. Tragedy of Light

Places:
- 024: `The Tragedy of Light`
- 072: `The Tragedy of Light`

Keep: Light is a name (Death Note): „Tragedia Lighta”.

Polish: Tragedia Lighta [Light is a name (Death Note); never „Światła”.]

### E131. The lines of Lucius and Draco

Places:
- 007: `My beloved son:` · `flawless instrument of death`
- 019: `My beloved son:`
- 072: `What are you doing, my son?` · `What are you really doing?` · `Five words, carved in black ink`
- 078: `To Hermione, the first Granger`
- 080: `Hermione, the first Granger`

Keep: The Polish letter in 72 must have as many words as the narrator counts. One formula for "the first Granger".

Polish: Mój ukochany Synu! | bezbłędne narzędzie śmierci | Co robisz, mój synu? | A co ty naprawdę robisz? | pierwsza z Grangerów [007: Draco's letter quotes Harry, so „bezbłędnym narzędziem śmierci” is the same in both places. 072: the last letter must have exactly five words, the narrator counts them. 078 = 080 (twice).]

### E132. The coded message

Places:
- 062: `Silver on the tree` · `Z-P-G-B-S-Y, space, F-V-Y-I-R-E-B-A-G-U-R-G-E-R-R`

Keep: ROT13 of the password. Choose the Polish password, then encode it without diacritics. For „Srebro na drzewie”: MCDOFL SREBRONADRZEWIE → Z-P-Q-B-S-Y, F-E-R-O-E-B-A-N-Q-E-M-R-J-V-R.

Polish: „Srebro na drzewie” | Z-P-Q-B-S-Y, spacja, F-E-R-O-E-B-A-N-Q-E-M-R-J-V-R [ROT13 of MCDOFL SREBRONADRZEWIE. If the password changes, encode it again. Letters are never spelled with diacritics.]

### E133. Spelled words

Places:
- 018: `C-L-O-A-K`
- 111: `three English letters` (rendered „krótkie słowo”)
- 122: `C-L-O-A-K`

Keep: Decide once whether signed words are Polish. The hidden word in 111 is G-U-N; its secret holds until the shots (18 added).

Polish: P-E-L-E-R-Y-N-A | krótkie słowo [018 = 122, Polish letters. 111 says only „krótkie słowo”; the hidden word is the pistol. Do not name the word or the pistol before the shots.]

### E134. Good intentions

Places:
- 113: `good intentions`
- 120: `good intentions`

Keep: Voldemort's sneer returns as Harry's shame.

Polish: dobre chęci [113 = 120, both in \emph. The free uses in 017, 082 and 109 say „intencje”; 006 „dobre chęci”.]

### E135. Deontological protection

Places:
- 097: `deontological protection of an innocent`
- 117: `foregone the deontological protection of good people`

Keep: One term.

Polish: deontologiczna ochrona [097 „nie przysługuje ci już deontologiczna ochrona należna niewinnym” = 117 „wyrzekli się deontologicznej ochrony przysługującej dobrym ludziom”. Not „tarcza”.]

### E136. He frightens Dementors

Places:
- 057: `Turn and go and do not speak of this to anyone, little shadows` · `I scared the Dementors away, my dear Bella.`
- 058: `Facing down twelve Dementors without a Patronus Charm`
- 060: `That included facing down twelve Dementors without a Patronus Charm.`
- 063: `he’d faced down twelve Dementors and scared them away`
- 081: `What destroys Dark Lords, frightens Dementors, and owes you sixty thousand Galleons?` · `had told twelve Dementors to turn and go` · `I’m not threatening you` · `Boo!`
- 086: `Frighten a Dementor`
- 087: `I can’t scare Dementors.`
- 113: `The boy who frightens \emph{Dementors!}`

Keep: One root, „straszyć / przestraszyć”, against „grozić” (threaten). "Turn and go" the same in 57 and 81.

Polish: straszyć / przestraszyć dementora | odstraszyć (scare away) | grozić (threaten) | Zawróćcie i odejdźcie [One root: 057 „Odstraszyłem dementorów”, 063, 081, 086, 087, 101, 113 „straszy”, 119. Not „przepłoszyć”, not „przerażać”. 081 „Ja panu nie grożę. Ja pana straszę” needs both verbs. 057 = 081: zawrócić i odejść.]

### E137. The gestures and memories of the Patronus Charm

Places:
- 043: `Harry twitched his wand once, twice, thrice and four times`
- 045: `his wand twitched once, twice, thrice and four times`
- 047: `The wand twitched once, twice, thrice, and four times.`

Keep: Added link. A ritual formula, identical apart from the grammar.

Polish: różdżka drgnęła raz, drugi, trzeci i czwarty | palce przesunęły się dokładnie o tyle, o ile trzeba [043 (twice), 045, 047. The wand is the subject: „drgnąć różdżką” is not Polish.]

### E138. "One of the requisites for becoming a powerful wizard"

Places:
- 026: `one of the requisites for becoming a powerful wizard is an excellent memory. The key to a puzzle is often something you read twenty years ago in an old scroll`
- 056: `One of the requisites for becoming a powerful wizard is an excellent memory` · `The key to a puzzle is often something you read twenty years ago in an old scroll`

Keep: Added link. 56 quotes 26 in italics: copy.

Polish: Kto chce zostać potężnym czarodziejem, musi mieć między innymi znakomitą pamięć. Kluczem do zagadki często bywa coś, co przeczytało się dwadzieścia lat temu w starym zwoju, albo osobliwy pierścień, który widziało się na palcu człowieka spotkanego tylko raz [056 quotes 026 word for word. „Zagadka” and the ring are clues; keep them.]

### E139. "More than one plotter and more than one plan"

Places:
- 079: `when there is more than one plotter and more than one plan`
- 086: `there could be more than one plotter and more than one plan`

Keep: Added link. 86 cites Snape as "a cunning man": same words.

Polish: więcej niż jeden spiskowiec i więcej niż jeden plan [079 = 086. 086 credits „pewien przebiegły człowiek” (Snape), without naming him.]

### E140. "Positive and negative incentives"

Places:
- 031: `mixture of positive and negative incentives`
- 050: `a mixture of positive and negative incentives`

Keep: Added link. Quirrell's management jargon, dry and identical.

Polish: mieszanka pozytywnych i negatywnych bodźców [031 = 050; 050 has the instrumental.]

### E141. Monsters who give you chocolate

Places:
- 008: `You’re the one who gave me chocolate!` · `nightmares involving horrible monsters who give you chocolate`
- 013: `sometimes the monsters give you chocolate`

Keep: Added link. Harry's logic about Neville, repeated when he apologises.

Polish: potwory, które dają ci czekoladę | czasami potwory dają ci czekoladę | To ty dałeś mi czekoladę! [008 = 013: keep „ci” and the verb „dawać”.]

### E142. Contagious chaos

Places:
- 005: `Whatever dark power inhabits you, it is \emph{contagious}`
- 007: `joining the Order of Chaos`
- 008: `one of the Lords of Chaos`
- 009: `the Order of Chaos`
- 010: `Harry Potter’s contagious chaos`
- 017: `a chaos magnet`
- 025: `the Order of Chaos`
- 065: `Contagious Lies`
- 074: `learn the true meaning of Chaos`
- 077: `learn the true meaning of Chaos`

Keep: „Zakon Chaosu” mirrors Zakon Feniksa; „zaraźliwy” in 5, 10 and the title of 65.

Polish: Zakon Chaosu | Panowie Chaosu | zaraźliwy | magnes na chaos | poznać prawdziwe znaczenie słowa Chaos [„Zaraźliwy” in 005, 010, 011 and the title of 065. The threat is identical in 074 (twice) and 077.]

### E143. "Ten points from Ravenclaw for backchat"

Places:
- 018: `No, let us make it an even ten points from Ravenclaw for backchat.`
- 027: `No, let us make it an even ten points from Ravenclaw for backchat.`
- 039: `No, let us make it an even ten points from Ravenclaw for backchat.`

Keep: Replayed from memory in 27 and 39: identical.

Polish: I to będzie… pięć punktów? Nie, niech Ravenclaw straci równe dziesięć punktów za pyskowanie. [018 = 027 = 039, word for word.]

### E144. Fifty-one

Places:
- 018: `fifty-one unlit candles`
- 019: `Fifty-one points to Ravenclaw.` · `There are Slytherins, and then there are Slytherins.`
- 020: `Fifty-one points for Ravenclaw?`
- 030: `there are Slytherins, and then there are Slytherins`

Keep: Same number; Quirrell's aphorism is quoted in 30.

Polish: pięćdziesiąt jeden | Nie wszyscy Ślizgoni są jednakowi. Są Ślizgoni i są Ślizgoni. [Same number in 018, 019, 020. 030 quotes 019.]

### E145. "This is your punishment"

Places:
- 018: `This is not a request, Mr~Potter` · `This is not a request. This is your punishment.` · `This conversation grows private` · `This grows private.`

Keep: Harry throws Dumbledore's words back; identical apart from the form of address.

Polish: To nie jest prośba. To jest pańska kara. | Ta rozmowa staje się poufna. [018. Dumbledore is cut off at „pańska ka…”; Harry returns the whole phrase. Both say „pan” here.]

### E146. The first dead unicorn

Places:
- 099: `the first dead unicorn was found in the Forbidden Forest`
- 100: `the first unicorn I e’er met in these woods`

Keep: 99 is one sentence long: "first" must promise more. Impersonal: „znaleziono pierwszego martwego jednorożca”.

Polish: znaleziono pierwszego martwego jednorożca | pierwszy jednorożec [099 stays impersonal and one sentence long; „pierwszy” promises more.]

### E147. "Friendship and kindness"

Places:
- 025: `showing him true friendship and kindness`

Keep: Occurs twice in 25, for Draco and for Harry: identical.

Polish: okazując mu prawdziwą przyjaźń i życzliwość [025, both places identical.]

### E148. Ground up and fed to pet snakes

Places:
- 022: `ground up and fed to pet snakes`
- 025: `ground up and used to make chocolates`

Keep: Same verb.

Polish: zmielić i rzucić na pożarcie domowym wężom | zmielić i przerobić na czekoladki [022 (twice) and 025: the verb is „zmielić”.]

### E149. Fair and unfair

Places:
- 022: `Your father never told you that life isn’t fair?`
- 023: `It wasn’t fair.`
- 024: `I won’t even call it fair`
- 026: `That is \emph{not} fair.`
- 030: `She’s being fair.`

Keep: One word for "fair".

Polish: sprawiedliwy / niesprawiedliwy [022, 023, 024, 026, 030. Not „fair”, „uczciwy”, „w porządku”.]

### E150. "Language!"

Places:
- 022: `Language, Mr~Potter!`
- 104: `Language, Mr~Jordan`

Keep: One reproof („Proszę się wyrażać”). In 22 it follows the crap/carp pun.

Polish: Proszę się wyrażać, panie …! [022 = 104. 022 depends on „do dupy” / „do zupy”.]

### E151. "It's not what it looks like"

Places:
- 101: `It’s not what it looks like.`
- 104: `It’s not what it looks like`

Keep: Same words; the second is farce.

Polish: To nie tak, jak wygląda [101 = 104. The second is farce because the words are the same.]

### E152. Deligitor

Places:
- 079: `Deligitor prodi!`
- 089: `Deligitor prodeas!`

Keep: Latin unchanged; the two forms differ in the source.

Polish: Deligitor prodi! | Deligitor prodeas! [Latin; the two forms differ on purpose (079, 089).]

### E153. "Happy happy boom boom"

Places:
- 012: `Happy happy boom boom swamp swamp swamp! Thank you!`
- 017: `Happy happy boom boom swamp swamp swamp!`

Keep: A chant with rhythm (2+2+3). Do not use canon „Głupol! Mazgaj! Śmieć! Obsuw!”.

Polish: Hopsa hopsa bum bum bagno bagno bagno [012 = 017. No commas; rhythm 2+2+3. Not the canon „Głupol! Mazgaj!”.]

### E154. Patterns

Places:
- 017: `You start to see the pattern` · `That doesn’t fit the pattern`
- 018: `part of the pattern` · `not the only one who can see patterns`

Keep: One noun.

Polish: wzorzec | Zaczynasz dostrzegać wzorzec, słyszeć rytm świata. [017 and 018: only „wzorzec”, not „wzór” or „schemat”. The epigraph of 017 equals Dumbledore's line; „rytm świata” returns in 039.]

### E155. The brute fact

Places:
- 080: `it is simply a brute fact that the hall is well-lit`
- 081: `it is a brute fact, simple and unexplained, that the Boy-Who-Lived frightens Dementors`

Keep: Same phrase, set far apart on purpose.

Polish: nagi fakt [080 = 081. No explanation may be added; that is the point.]

### E156. The running moonlit squirrel

Places:
- 080: `a running moonlit squirrel`
- 081: `a running moonlit squirrel and fluttering silver sparrow`

Keep: Added link. The two weak Patronuses return before Harry acts: same words.

Polish: biegnąca księżycowa wiewiórka | srebrny wróbel [080 = 081.]

### E157. 31 October 1981

Places:
- 096: `On this spot, on the night of 31 October 1981` · `They were survived by their son` · `You were our miracle`
- 104: `the night of October 31st, 1981`
- 108: `Why was that night different from all other nights`

Keep: Monument text starts from Polkowski (HP7) and keeps HPMOR's differences. 108 is the Passover question: „Czym różni się ta noc od wszystkich innych nocy”.

Polish: W tym miejscu, nocą 31 października 1981 roku, stracili życie Lily i James Potterowie | Byłeś naszym cudem | Czym różniła się ta noc od wszystkich innych nocy [096 follows HP7 and keeps HPMOR's differences. 108 is the Haggadah question in the past tense.]

### E158. Riddles and Answers

Places:
- 104: `Riddles and Answers`
- 108: `Answers and Riddles`

Keep: Chapter titles that mirror each other; „zagadka” as in the riddle clue.

Polish: Zagadki i odpowiedzi | Odpowiedzi i zagadki [Titles of 104 and 108 mirror each other.]

### E159. The countdown of the potion

Places:
- 107: `fourteen times to add ‘a lock of bright hair’` · `potion of effulgence`
- 108: `the locks of bright hair were rarer than the bellflowers` · `Professor Quirrell dropped in the last bellflower`

Keep: The ingredients count down the conversation: fix the nouns and the count.

Polish: eliksir blasku | kwiat dzwonka / dzwonek | pukiel jasnych włosów [35 bellflowers and 14 locks (107). In 108 the count runs down: „jeden z ostatnich dzwonków”, „zostały już tylko dwa”, „przedostatni”, „ostatni dzwonek” (which also means the last chance; keep it).]

### E160. Eating souls

Places:
- 074: `I ate your soul.`
- 075: `to eat her soul`

Keep: Same verb and noun.

Polish: zjeść duszę | pożreć duszę [English varies: 074 „devour” = pożreć, „ate” = „Zjadłam ci duszę”; 075 „żeby zjadła jej duszę”.]

### E161. "Beat me and I'll stay beaten"

Places:
- 034: `Beat me once, and I’ll stay beaten`
- 041: `Beat me when I’m fighting seriously, and I’ll stay beaten`

Keep: Hermione's own words thrown back.

Polish: Pokonajcie mnie …, a zostanę pokonany na dobre [034 = 041; plural, Harry speaks to both generals.]

### E162. "Stopped a riot from breaking out"

Places:
- 047: `that time I stopped a riot from breaking out`
- 078: `stopped a riot from breaking out`

Keep: Added link. Draco counts his favours with the words Harry used of his own.

Polish: nie dopuścić, żeby wybuchły zamieszki [047 = 078.]

### E163. Canon scenes under parody

Places:
- 012: `a few words` · `very painful death`
- 018: `bottle fame, brew glory`
- 100: `hard work and pain are the best teachers` · `for what’s left of them` · `get behind that tree!` · `There’s summat in here that shouldn’ be`
- 101: `Mars has been dim of late, but it grows brighter`
- 102: `look at me.`
- 113: `I confess myself disappointed` · `Yet you answer my call as though it were yesterday`

Keep: Use Polkowski's wording and keep HPMOR's changes: „ciężka praca i ból to najlepsi nauczyciele”, „uwięzić w butelce sławę, uwarzyć chwałę”, „Spójrz… na… mnie”, „Muszę przyznać, że jestem rozczarowany”. Do not import canon lines that are not there.

Polish: ciężka praca i ból to najlepsi nauczyciele | żeby zabrać to, co z nich zostanie | migiem za to drzewo! | Tu jest coś, czego wcale nie powinno być | uwięzić w butelce sławę, uwarzyć chwałę | A jednak odpowiedzieliście na moje wezwanie, jakby to było wczoraj | muszę przyznać, że jestem rozczarowany | Niech pan na mnie spojrzy [HP1, HP4, HP7 wording with HPMOR's changes. 102 stays formal, because Quirrell says „pan” to Harry until 104; Harry then „spojrzał”.]

### E164. Names from other books

Places:
- 027: `I’ve read some Agatha Christie mysteries` · `And then there was one`
- 095: `the story of the Elric brothers`
- 096: `Elrin brothers?`
- 119: `Auror Nobbs and Auror Colon`

Keep: Keep the names of other authors' characters; Harry's misremembered "Elrin" stays wrong. Christie: the cadence of the Polish rhyme.

Polish: bracia Elric | bracia Elrin? | I został jeden. | auror Nobbs i auror Colon [096: Harry misremembers the name; do not correct it. Decline both: aurora Nobbsa i aurora Colona.]

### E165. Voices in the head and their cookie

Places:
- 048: `that the end justifies the meats` · `Cannibalism!`
- 049: `Cannibalism!`
- 056: `I want a cookie afterwards` · `took a cookie, and ate it`
- 057: `I quit` · `you’re fired`

Keep: Proposal: „cel uświęca skwarki”. One noun for the cookie, one shout for „Kanibalizm!”.

Polish: cel uświęca szprotki | Kanibalizm! | ciasteczko | Składam wypowiedzenie | jesteś zwolniony [Pun on „środki”; one sound differs. The voices are Ślizgon, Gryfon, Puchon, Krukon, as in the glossary, not house names (048, 049, 055, 059, 062, 111).]

### E166. "It had to be possible for magic to fix it"

Places:
- 089: `it had to be possible for magic to fix it`

Keep: Three times in one sentence in 89: keep all three.

Polish: magia musi umieć to naprawić [089: three times in one sentence, identical.]

### E167. Eaten by a troll

Places:
- 122: `I got eaten by a troll` · `get eaten by a troll again` · `being eaten by a troll which I am definitely not going to do again`

Keep: Comic refrain over a horror (89): one flat phrase.

Polish: zjadł mnie troll | nie dam się znowu zjeść trollowi [122: flat verb „zjeść”, not „pożreć”.]

### E168. Single-chapter puns that need an invented solution

Places:
- 016: `Gryffindorks`
- 017: `Slytherslime` · `Just call me Heh for short`
- 021: `The Science Eaters?`
- 022: `aren’t worth crap—`
- 041: `Dramione’s Sungon Argiment` · `the heir of Slipperin` · `The next Drop Lord!`
- 078: `Darke Lady spelled D-A-R-K-E, with an E!`
- 100: `You named a unicorn Alicorn`
- 108: `as the Apostrophe of Darkness instead`
- 119: `builds a castle out of the crap and lives there`

Keep: No link to other chapters, but each breaks if translated literally: House insults from Gryfon, Ślizgon; a nickname from „dyrektor”; „naukożercy” beside „śmierciożercy”; a swear word with an innocent sound-alike; scrambled Regiment Słońca + Armia Smoków; dropping puns on Slytherin and Czarny Pan; a mock-archaic spelling; the horn named Horn; Apostoł/Apostrof; a swear word that is also building material.

Polish: Gryfoniedojdy | Śluzgon | Dyr | Naukożercy | do dupy / do zupy | Słoncosmoczy Armiment Dramione | dziedzic Poślizgerina | Lord Upuszczamort | Mhroczna Pani, przez samo H | Alikorn | Apostoł / Apostrof Ciemności | szajs [Each is a pun; a literal correction breaks it.]

### E169. The omake of chapter 11 reuses the Sorting

Places:
- 009: `He swept a bow to the Order of Chaos at the Gryffindor table`
- 010: `Minerva McGonagall clenched the podium in a white-knuckled grip`
- 011: `He swept a bow to the Order of Chaos at the Gryffindor table` · `Minerva McGonagall clenched the podium in a white-knuckled grip`

Keep: Added link. The omakes restart from sentences of 9 and 10 and then go wrong: copy those sentences, or the parody is lost.

Polish: Złożył zamaszysty ukłon Zakonowi Chaosu przy stole Gryfonów | ściskała mównicę tak, że aż zbielały jej kostki | zaraźliwy chaos Harry’ego Pottera … udzielił się samej Tiarze Przydziału [011 copies sentences of 009 and 010. Any change in 009 or 010 must be made in 011 too. The cup is „kielich” in all three.]

### E170. Dominance: Quirrell's lesson and his explanation

Places:
- 018: `Dominance Hierarchies`
- 019: `There are many animals which have what are called dominance contests.`
- 108: `Wolves, dogs, even chickens, fight for dominance among themselves.`

Keep: The word of the chapter title and the lesson in 19 returns when Voldemort explains the clerk in 108.

Polish: Hierarchie dominacji | walki o dominację | dominować [One root in 018, 019, 108; not „władza”, „przewaga”.]

### E171. The cheer: "Huzzah" for Slytherin and for Professor Quirrell

Places:
- 019: `\emph{Huzzah`
- 118: `\emph{Huzzah`

Keep: In 19 few join in when Harry calls for the cheer; in 118 nobody is silent. Only these two chapters use the word.

Polish: trzykrotny wiwat na cześć … | wiwat [Never „hurra” in 118: that word is for the slap in 117.]

### E172. The smith: how a Metamorphmagus changes

Places:
- 108: `like a Muggle smith manipulates iron with hammer and tongs`
- 119: `rearranged flesh like a Muggle smith reshaping metal with hammer and tongs`

Keep: Harry recalls the sentence of 108 in 119 and solves a riddle with it: the same smith, the same tools.

Polish: przestawia materię ich ciała, tak jak mugolski kowal | młotem i szczypcami [119 „przestawia”, not „zmienia układ”; „szczypcami”, not „obcęgami”.]


## Voices

### V1. Harry

Chapters: all

Places:
- 006: `World domination is such an ugly phrase. I prefer to call it world optimisation.` · `How dare you!` · `I’m sorry, I’m sorry`
- 018: `Unacceptable`
- 038: `What do I think I know and how do I think I know it?`
- 043: `You’re annoying`
- 060: `you do not get to frame the conversation that easily, Professor`
- 080: `This folly does not become you, Lucius`
- 102: `I have a strong preference for your life, over your death`
- 122: `The power he knew not`

Keep:
- Default: fast, bookish, over-precise, self-interrupting; lists (a), (b); science similes; then a sudden childish outburst. A brilliant child, not an adult. Italics carry his sarcasm: move the stress by word order.
- Cold side (6, 18, 27, 38, 77, 80–81): quieter, shorter, more formal; no jokes, no fillers. The shift must be audible before the narrator names it. After the Dementor (43–44): bare childish sentences, and impersonal narration, because his name is dropped.
- Pain comes out short and plain. In shock (89–90) "Harry's voice said": keep the voice, lips or legs as the grammatical subject. Seen from outside he is "the boy", "the Boy-Who-Lived": do not restore „Harry”.
- As the Dark Lord (52–59): dry, high, bored, very short; „moja droga Bello”. Narration calls him the Dark Lord as if it were true. As a masked scientist (21): slow and ceremonial, then it collapses.
- Late book: 94–98 controlled, dry; 102 love in the vocabulary of decision theory, kept stiff; 104 runs on without commas on purpose; 105–110 stunned, then teasing; 119 „Um” and automatic cold sentences; 122 gentle and clumsy.
- Address: „panie profesorze”, „pani profesor”, „panie dyrektorze”, even when furious; the insult lies in the content or in a dropped title („panie Dumbledore” 18, „Severus”, „Minerwo” 46 and 65, „Lucjuszu” 38 and 80). To Quirrell the formal address holds to the end, gun and all; in Parseltongue „ty” and „nauczycielu”. Friends „ty”; "Miss Granger" is teasing. Mum, Dad = mamo, tato; "genetic parents" stays odd.

Polish: see `translation/voices/`

### V2. Harry's inner voices

Chapters: 012, 017, 026, 048, 049, 053, 055, 056, 057, 058, 063, 078, 081, 082, 085, 086, 089, 092, 096, 105, 108, 111, 112, 114

Places:
- 026: `The theft part`
- 056: `took a cookie, and ate it`
- 063: `My working hypothesis is that you’re stupid`
- 081: `Internal Consistency Checker`
- 082: `Voice of Economic Sensibility`
- 111: `the voice of hope`

Keep:
- Slytherin icy and sarcastic; Gryffindor blunt, reckless; Hufflepuff small, warm, moral; Ravenclaw technical, greedy for books; the Critic a reviewer. Each has its own rhythm, all say „ty” to Harry, all in italics.
- Names stay as in the first chapter that uses them: *Slytherin*, not „Ślizgon”. In 111–112 "the last voice" becomes "the voice of hope": a name, not a House.

Polish: see `translation/voices/`

### V3. Quirrell, the Defence Professor (1–104)

Chapters: 012, 016, 019, 020, 025, 026, 027, 029, 032, 033, 034, 035, 037, 040, 042, 043, 045, 046, 047, 049, 051, 054, 058, 059, 060, 063, 065, 066, 068, 070, 073, 074, 077, 078, 079, 084, 086, 088, 089, 090, 092, 095, 100, 101, 102, 103, 104

Places:
- 012: `Salutations, my young apprentices`
- 019: `You have no patience.`
- 025: `I find that I cannot deny myself the pleasure of simply crushing you`
- 035: `a mask behind the mask`
- 049: `Salutations,`
- 084: `with that strange fond smile`
- 090: `I have no great fondness for the universe, but I do live there.`
- 104: `It was the first time Professor Quirrell had ever called him by his first name`

Keep:
- Dry, elegant, exact. Long balanced sentences and one short verdict at the end. Politeness is the threat. "Indeed", "I assure you", "But I digress", a question with its answer. Never slang; "You are an idiot" is a measurement. Jokes with a straight face.
- "Salutations" (12, 49, and Slytherin's message in 12): one unusual greeting everywhere.
- Exceptions that mean something: stage speech in short antitheses (34); near-inaudible under the stars, where repetition is the music (20, 95); panting groups with ellipses when dying (102–104), each whole if the dots are removed; whisper and "boy" in human speech (74); fear, for the first time (92); tired and almost kind (84), neither signalled as false nor made tender. "Harry Potter" in full = real feeling (19, 20). "Us" means himself and Harry (90, 95).
- Address: „panie Potter”, „pan” until 104; where he says "boy" beside it, use impersonal syntax. „Harry” and „ty” first in 104, and the line that notices it must be true in Polish: no earlier „Harry” from him. To Hermione „panno Granger”; to Snape mock-collegial.
- Labels ("Professor Quirrell", "the Defence Professor", "the man") are information: copy each one. Never let the narrator hint who he is.

Polish: see `translation/voices/`

### V4. Voldemort (105–114)

Chapters: 043, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115

Places:
- 105: `I hope this is clear to you, Tom?`
- 107: `his voice was again that of a Hogwarts Professor lecturing` · `said a voice grown colder and higher`
- 108: `Killing idiots is my great joy in life`
- 111: `he sounded once more like Professor Quirrell`
- 112: `Every trace of Professor Quirrell was now gone`
- 113: `I did not do that to be funny`

Keep:
- 105–110: complete, unhurried sentences and no ellipses for breath: the contrast shows that the illness was partly acted. A lecturer with dry self-mockery and sudden rage. 111–114: high, cold, theatrical, sudden shrieks, then "coldly precise"; black comedy underneath.
- Address (settled, see `style.md`): „ty” + „chłopcze / dziecko” in 105–107; „panie Potter” and „pan” throughout 108–110, where the old Professor shows; „ty” from 111.
- To Death Eaters: „pan” + code name with contempt, „ty” verbs in rage; they answer „panie”, „mój panie”. To Dumbledore (110): „ty”, airy, "old man". Imitating Dumbledore (109): a little too sweet, a flat copy; the narrator says "the man".
- The labels Dark Lord / Defence Professor / Professor Quirrell / Lord Voldemort shift with meaning: never vary them for style.

Polish: see `translation/voices/`

### V5. Parseltongue

Chapters: 012, 047, 049, 051, 052, 053, 054, 058, 059, 065, 066, 102, 105, 106, 107, 108, 109, 111, 112, 113, 114

Places:
- 049: `You speak, I hear. I speak, you hear?`
- 058: `Witless dunce of a plotter`
- 105: `Snakes can’t lie`

Keep:
- Articles and subjects dropped, clipped orders. In Polish drop „być”, „się”, pronouns and conjunctions; use infinitives and nominal sentences; plain old words; keep it grammatical. Prefer words rich in s, sz, ś, but never double the s by hand.
- Always „ty”. Quirrell says „chłopcze”; Harry is slightly fuller and says „nauczycielu”. Vocabulary: see the entry on snake words. Truth rules: see the entry on Parseltongue.

Polish: see `translation/voices/`

### V6. Hermione

Chapters: 008, 009, 010, 014, 015, 016, 017, 018, 021, 022, 025, 027, 028, 029, 030, 031, 033, 034, 035, 036, 039, 041, 042, 043, 044, 045, 046, 048, 050, 063, 065, 066, 067, 068, 069, 070, 071, 072, 073, 074, 075, 077, 078, 079, 080, 081, 084, 087, 089, 122

Places:
- 008: `No thank you, I’m not evil` · `sad, lonely, gloomy, depressed, despairing`
- 050: `I was trying to help!`
- 075: `her voice said`
- 084: `I’m a horrible person`
- 122: `I’m perfectly peachy` · `But I won’t do any less than I can`

Keep:
- Correct, earnest, exact; facts in one breath without commas; numbered lists; indignation short and moral. When upset, run-on chains joined by commas and "and": do not chop them. Mock-innocent when she wins (15). Capitals on Good, Bad, Romance. One Polish root for her "nice".
- As General Granger: brief, calm orders; a sweet tone for murderous lines (41); mock-formal to Draco (29). After Snape's sentence her voice acts without her (75); 79–81 stammer and fragments; 122 ironic, polite, steady, funnier than before and no longer childish.
- "Mr Potter" to Harry = cross or performing: „panie Potter” beside „ty”. "The evil Professor Quirrell" is her fixed epithet. „Panie dyrektorze”, „panie profesorze”. To her parents a good girl („Herm”: a homely short form).

Polish: see `translation/voices/`

### V7. Draco

Chapters: 005, 007, 016, 017, 019, 021, 022, 023, 024, 025, 029, 030, 031, 033, 034, 035, 038, 040, 041, 042, 047, 063, 067, 068, 071, 072, 074, 077, 078, 079, 080, 082, 087, 097, 098, 100, 103, 104, 120

Places:
- 005: `Oh come on!`
- 007: `like Father says`
- 019: `Stop teasing me!` · `So he’d been promoted to`
- 023: `What about Father?`
- 024: `Now da boss ain’t in a good mood today`
- 047: `hating Muggle-borns`
- 074: `Why is my life like this?`
- 098: `Silvery Slytherins`
- 120: `You should die for having killed Father.`

Keep:
- Drawl, courtly formulas, borrowed adult phrases; then an eleven-year-old under pressure: short childish cries. Cheerful when he says monstrous things. When he imitates Lucius the syntax turns long and cold. 98: a politician's cadence, still rehearsed. 100: a detective from the theatre. 120: empty, few words.
- "Father" = „Ojciec”, always, capitalised in his point of view; never „tata”.
- Names are plot: "Potter" until 19, where he moves to "Harry" and Harry remarks on it; his narration says "Harry Potter" when wary and "Harry" when he forgets himself (22). "Granger" / "mudblood" becomes „mugolak” in 47, "Miss Granger", "Hermione Granger" in 98–103. Copy every switch.
- Gregory says „panie Malfoy” to him, Crabbe „szefie”.

Polish: see `translation/voices/`

### V8. Dumbledore

Chapters: 006, 012, 017, 018, 020, 021, 024, 025, 028, 032, 033, 034, 035, 039, 043, 044, 045, 046, 047, 056, 057, 059, 060, 061, 062, 063, 065, 068, 069, 070, 074, 075, 077, 078, 079, 080, 081, 082, 084, 085, 086, 089, 090, 091, 093, 094, 096, 101, 105, 109, 110, 119, 122

Places:
- 017: `Happy happy boom boom swamp swamp swamp!`
- 018: `one does not speak of a Hogwarts professor in such terms`
- 033: `I shall plot, of course`
- 059: `I know not, at this instant, who`
- 082: `I should not, have resented, your innocence`
- 085: `a foolish young boy who has become a foolish old man`
- 110: `He seemed sane.`
- 119: `Yours in death (or in whatever),`

Keep:
- Two instruments. Whimsical: cheerful non sequiturs, "Ah, Harry", in public. Grave: slow, archaic, inverted, whole sentences. When he breaks (39, 82, 89) the syntax breaks into commas: keep the sobbing (in 082 the pauses are „…”).
- „Ty” and „Harry”. He chills to „panie Potter” + „pan” in 18 and in the formal apology of 20; "Harry Potter" in full when he interrogates or is solemn (82, 94, 101). „Panno Granger” / "Hermione Granger" (68, 84). Staff by first name; "Quirinus"; „Tom” and „ty” in 110. He says „Voldemort” where others avoid it.
- Narration: "the old wizard" when he acts alone, "the ancient wizard", "Albus" only in Minerva's view. Letters of 119: first grave and prophetic, second frank and tired, with a joke.

Polish: see `translation/voices/`

### V9. McGonagall

Chapters: 001, 002, 003, 004, 005, 006, 009, 010, 011, 012, 013, 014, 015, 017, 018, 027, 028, 033, 034, 035, 045, 046, 061, 062, 063, 065, 068, 069, 070, 072, 077, 078, 079, 080, 081, 083, 084, 086, 088, 090, 091, 093, 094, 104, 116, 117, 118, 119, 121

Places:
- 002: `lips were twitching`
- 005: `I leave you alone for six minutes`
- 018: `What happened today, Harry?` · `I’m sorry too, Mr~Potter,`
- 062: `I will go yell at him for you`
- 081: `you vile little worm`
- 093: `I am ashamed that there were only two of you.`
- 094: `I extremely agree.`
- 117: `Acting Headmistress only—until Dumbledore’s return`

Keep:
- Crisp, formal, Scottish, legal; short declaratives; the comedy is in restraint and in the body. She evades instead of lying. Dry one-liners of despair. "I extremely agree" (94) is deliberately wrong: equally wrong Polish.
- „Panie Potter”, „pan” by default. "Harry" only when moved or frightened: mark each switch with „ty” (6, 18, 65, 90, 93), and not one line earlier. „Smarkula” for the Hat's joke.
- 93: plain words, anaphora on "ashamed": keep it. 117: grief as commas; Dumbledore is lost, not dead: no „zginął”. "Minerva" in her own point of view, "Professor McGonagall" otherwise. Settle the audible difference between Headmaster and Headmistress for 117–119.

Polish: see `translation/voices/`

### V10. Snape

Chapters: 009, 010, 018, 020, 027, 028, 046, 061, 063, 071, 072, 074, 075, 076, 077, 078, 079, 084, 086, 091, 094, 104, 106, 117, 121, 122

Places:
- 018: `how easily injured are the feelings of the young and immature`
- 027: `How shocking`
- 061: `It is he.`
- 076: `I have had two mentors`
- 086: `I have imagined it every night these last ten years.`
- 091: `I truly am sorry for your loss.`
- 104: `that you explain yourself, Potter` · `if you must be here, then hide!`
- 121: `Drop dead, Potter.`

Keep:
- Soft, contemptuous, economical; irony without exclamation marks; tension = shorter sentences. Private voice (76, 86, 121): slow, abstract, self-lacerating, no sarcasm. Under control he is a recording (106).
- He says "the Dark Lord", never "Voldemort": a Death Eater's habit.
- Bare "Potter" when he plays the evil Potions Master, "Mr Potter" when he drops the role (104, 121): keep the difference. The arc readers disagree on „ty” (Polkowski's Snape) or „pan” (style sheet) to pupils: decide once. „Panno Felthorne” in every speech. To Minerva first name, „ty”.
- The narrator says Severus or Snape according to the viewpoint, and in 121 downgrades him to "the free man": copy.

Polish: see `translation/voices/`

### V11. Lucius Malfoy

Chapters: 005, 007, 038, 047, 072, 078, 080, 081, 086, 097, 113

Places:
- 007: `My beloved son:`
- 038: `My son is my heart`
- 080: `what it means that he is my son!`
- 097: `You truly are mad`
- 113: `it sounded as though his heart were breaking`

Keep:
- Silk over steel: few words, long courteous periods, titles as weapons. It cracks only over his son: those lines are short and unguarded. Letters courtly and ironic; in 72 one bare line. Legal formulas in 80.
- "Harry Potter" in full, with the stress on a name he doubts. To Draco „synu”, real warmth. As Mr White (113) he pleads: do not give the identity away.

Polish: see `translation/voices/`

### V12. Moody

Chapters: 061, 063, 074, 082, 086, 097, 104, 117, 119

Places:
- 063: `Voldie’ll figure that Albus told`
- 086: `Checked his grades`
- 119: `the right kind of crazy for this crap`

Keep:
- Barks, dropped subjects, "Pfah". „Voldie”, „Grindie”: one mocking diminutive each for 63, 82, 86, 119. To Harry "boy" → "lad" → "son" as respect grows in 86: keep the climb.

Polish: see `translation/voices/`

### V13. Amelia Bones

Chapters: 055, 056, 057, 059, 061, 063, 078, 080, 081, 084, 098, 119

Places:
- 055: `people who did what they wanted instead of what was needed`
- 056: `old meddler`
- 063: `she says to tell everyone she’s called dibs`
- 119: `when I was your age, dear`

Keep:
- In the field barked imperatives; in office dry, clipped, legal, unhurried. "Wanted" against "needed" (55, 59): the same two verbs. „Albusie”, mostly angry. In 80 she is only "the stern old witch"; in 119 "the old witch".

Polish: see `translation/voices/`

### V14. Bellatrix

Chapters: 053, 054, 055, 056, 057, 058, 059

Places:
- 053: `little Bella is going mad`
- 054: `hurt me until I stop`
- 059: `And the fluffy things?` · `That is the Sun, dear Bella.`

Keep:
- 53 dead mutter with ellipses; 54 sobs broken by dashes; 57–58 hoarse, puzzled, obedient; 59 mad laughter, then a child's voice. „Mój panie”; herself in the third person. „Słońce” bare and short.

Polish: see `translation/voices/`

### V15. Neville

Chapters: 008, 013, 017, 018, 027, 030, 033, 038, 063, 067, 078, 094, 098, 103, 104

Places:
- 008: `p-prefect`
- 027: `It sounded too cool, like something Harry Potter would say`
- 033: `said Neville of Chaos`
- 094: `I betrayed you, General`

Keep:
- He grows through the book: whisper and stammer, then borrowed heroic words, then a deep comic-knightly voice in costume, small again beside his grandmother. Never comic at his expense. In 63 every sentence opens with "And Neville": keep the anaphora.

Polish: see `translation/voices/`

### V16. Fred and George Weasley

Chapters: 007, 009, 018, 021, 025, 026, 027, 028, 063, 079, 088, 089, 093, 098

Places:
- 009: `either Fred or George Weasley`
- 025: `said Fred, or possibly George`
- 079: `said Fred or George`
- 098: `They both just shook their heads.`

Keep:
- One voice shared by two: split sentences, equal length, strict alternation. The narrator often cannot tell them apart: never pick one, avoid „jeden z bliźniaków to…”. The pair breaks at „Fred!” in 89, where the narration first tells them apart.

Polish: see `translation/voices/`

### V17. The Sorting Hat

Chapters: 009, 010, 011, 012, 016, 076, 089, 097, 117

Places:
- 010: `I seem to have become self-aware` · `You sly little bastard` · `This day is a great fork in your destiny`
- 117: `HEADMISTRESS!`

Keep:
- Tiara: feminine verbs from its first line, „ty” to Harry. Borrows his vocabulary but is older, wearier, patient; says no more than it must. Warnings slow and grave. Its speech is in quotation marks and italics, Harry's thoughts in italics only: keep them visibly different.

Polish: see `translation/voices/`

### V18. Hagrid

Chapters: 065, 088, 100

Places:
- 088: `I can’t let yeh do that, Harry`
- 100: `Common courtesy, I call it`

Keep:
- Polkowski's Hagrid: colloquial, warm, „ty”, „cholibka”; not a regional dialect.

Polish: see `translation/voices/`

### V19. Ron Weasley

Chapters: 007, 033, 063, 067, 078, 081, 088, 093

Places:
- 007: `Er, what, mate?`

Keep:
- Colloquial, hot-headed; Polkowski's Ron, no caricature beyond the source.

Polish: see `translation/voices/`

### V20. Petunia and Michael Verres-Evans

Chapters: 001, 002, 003, 007, 017, 035, 036, 091, 093

Places:
- 001: `I wasn’t—always like this—` · `Oh, come now, Harry`
- 091: `won’t let us, Michael`
- 093: `You promised me that you wouldn’t let magic take you away from me`

Keep:
- Petunia: broken sentences, dashes, open feeling, plain short words; nothing of the canon Petunia. Michael: genial, condescending, lecturing, "son"; moved, he hides behind books; letters long and warm.

Polish: see `translation/voices/`

### V21. Remus Lupin

Chapters: 042, 043, 096

Places:
- 042: `Something flickered in Remus’s eyes`
- 096: `There is no magic which can undo death`

Keep:
- Quiet, hesitant, conventional; unfinished thoughts. „Harry” and „ty”. Harry says „panie Lupin”; the narration moves to "Remus" as they talk (42).

Polish: see `translation/voices/`

### V22. The girls of S.P.H.E.W. and Slytherin

Chapters: 018, 030, 031, 033, 041, 042, 043, 046, 050, 063, 065, 066, 067, 069, 070, 071, 072, 073, 074, 075, 077, 078, 079, 083, 086, 088, 098, 100, 103, 104

Places:
- 070: `We’ll come for the darkness—`
- 071: `She’d been collecting Ambitions`
- 074: `In a fight like that you are \emph{liabilities}`
- 100: `Especially if the chains are well oiled!`
- 104: `Because of, because of`

Keep:
- Daphne: aristocratic, wry, weighs advantages, "Lady her Mother"; hauteur that cracks. Tracey: breathless, melodramatic, innuendo she half understands, never vulgar; gothic in 74. Lavender slangy. Padma measured, dry. Hannah timid. Susan gloomy, "Auntie"; the false Susan (Tonks, 73–74, 104) brisk, military, adult. Millicent dramatic, poses as a seer. Pansy literal and cross. The Carrow twins in chorus.

Polish: see `translation/voices/`

### V23. Blaise Zabini

Chapters: 017, 029, 031, 033, 034, 035, 067, 077, 078, 108

Places:
- 033: `guess it’s all down to me`
- 035: `Nope`

Keep:
- Bored, superior, clipped, modern pupil speech; "Yes, General" said stiffly; frightened only with Quirrell and the mist.

Polish: see `translation/voices/`

### V24. Crabbe and Goyle

Chapters: 016, 017, 019, 024, 025, 030, 046, 063, 067, 069, 071, 072, 077, 078

Places:
- 016: `The boss told ya to shut it`
- 019: `can I ask what level`
- 030: `with no trace of his usual fake drawl`

Keep:
- Gangster-film patter as a role; Goyle speaks normally and politely when he forgets it. One comic idiolect set in 16. In Harry's chapters „pan Goyle”; Draco thinks „Vincent”, „Gregory”.

Polish: see `translation/voices/`

### V25. Lesath Lestrange

Chapters: 027, 063, 092, 104

Places:
- 027: `You think you know how it is?`
- 092: `I will follow your orders if I can, my lord`

Keep:
- Servile and archaic, „mój panie” in every line; one breathless sentence about his mother (27): do not split it.

Polish: see `translation/voices/`

### V26. Rianne Felthorne

Chapters: 071, 076

Places:
- 076: `totally pathetic?`

Keep:
- Nervous teenage monologue in slang against Snape's gravity.

Polish: see `translation/voices/`

### V27. Umbridge, Augusta Longbottom, the Wizengamot

Chapters: 038, 078, 080, 081

Places:
- 078: `Faint praise`
- 080: `Not that I’m implying anything, of course`
- 081: `woman in too much pink make-up`

Keep:
- Augusta: tart, imperious irony. Umbridge: sugary; the narration does not name her in 81. The hall speaks in legal archaisms.

Polish: see `translation/voices/`

### V28. Rita Skeeter, Flume, Bester, the Aurors, Bahry

Chapters: 025, 026, 027, 047, 054, 055, 056, 079, 084

Places:
- 025: `Out of my way, buster!`
- 054: `Shut it!` · `Son, I’m sorry for what you’ve been through`
- 084: `It’s really awful humming!`

Keep:
- Rita: tabloid bark, one contemptuous vocative. Flume: kindly shopkeeper. Bester: toneless, professional. Bahry: growl to a criminal, „synu” to Harry, crude oaths. Aurors in 84: bureaucratic farce.

Polish: see `translation/voices/`

### V29. Flitwick, Sprout, Trelawney, Hooch, Lee Jordan

Chapters: 013, 014, 015, 017, 024, 025, 028, 043, 044, 045, 046, 050, 062, 063, 070, 071, 072, 073, 075, 077, 078, 079, 088, 104, 116, 119

Places:
- 104: `Though it \emph{was} terrible play, I admit`

Keep:
- Flitwick squeaks and encourages. Sprout warm, "my Hufflepuffs"; under control in 104 her lines stay plausible. Hooch barks. Lee Jordan and McGonagall are a double act with quick cuts.

Polish: see `translation/voices/`

### V30. The centaur

Chapters: 101

Places:
- 101: `The wisdom of wizards` · `Of the magicless I know little` · `I am sorry, Harry Potter`

Keep:
- Slow, archaic, courteous, second person: „synu Lily”. His own words for Muggles („pozbawieni magii”, „bezróżdżkowi”), not „mugole”. No threat in the tone before he strikes.

Polish: see `translation/voices/`

### V31. Anna and Oliver Habryka

Chapters: 116, 118

Places:
- 118: `willingly going out, to face, the Dark Lord alone` · `It should have been true.`

Keep:
- Anna: a chatty Quidditch fanatic, breathless italics; the horror enters through her tone. Oliver (17): sincere, clumsy, choking; no irony in his lines.

Polish: see `translation/voices/`

### V32. The narrator

Chapters: all

Places:
- 001: `E}{very} inch of wall space is covered by a bookcase`
- 080: `it is simply a brute fact that the hall is well-lit`
- 084: `Was being detained.`
- 099: `the first dead unicorn was found in the Forbidden Forest`

Keep:
- Close to the viewpoint character: takes over his or her names for people, prejudices and rhythm. Dry, a little faster than Harry; jokes in brackets and capitals.
- Present tense only where the source has it: opening of 1, the essay-like passages of 80 and 81, the humming in 84. Direct address to the reader in 77 and 78 in one consistent form.
- Choice of name or epithet is information (boy, man, old wizard, voice, empty air): never vary it for elegance. In Polish repeat it or drop the pronoun.

Polish: see `translation/voices/`
