# Harry Potter i metody racjonalności

Polski przekład [„Harry Potter and the Methods of Rationality”](https://www.hpmor.com),
popularnej powieści fanowskiej Eliezera Yudkowsky’ego, złożony w systemie LaTeX.
Z tego repozytorium powstają:

* cała książka w jednym pliku PDF,
* e-book w formacie ePub,
* sześć tomów PDF do wydrukowania i oprawienia wraz z obwolutami.

Gotowe pliki: [najnowsze wydanie](https://github.com/filimonov/hpmor-pl/releases/latest).

## Zanim zaczniesz czytać

Zrobiłem ten przekład dla siebie i rodziny, a trochę też z ciekawości, co
potrafi sztuczna inteligencja. Wyszło chyba całkiem znośnie, więc się dzielę.
Jeśli ci się spodoba, bardzo się cieszę. Jeśli nie, nie miej żalu: zwrotów nie
przyjmuję, bo niczego nie sprzedaję.

Coś zgrzyta? [Zgłoś uwagę](https://github.com/filimonov/hpmor-pl/issues) albo
przyślij pull request z poprawką.

A teraz to samo głosem profesor McGonagall:

* **Projekt jest niekomercyjny i nieoficjalny.** Nie jest powiązany z J. K.
  Rowling, Eliezerem Yudkowskym, wydawnictwem Media Rodzina, Warner Bros. ani
  innymi uprawnionymi. Nikt z nich go nie zatwierdził.
* **Prawa pozostają przy właścicielach.** Prawa do świata Harry’ego Pottera,
  jego postaci, nazw i znaków oraz do książek i ich polskich przekładów należą
  do J. K. Rowling i innych uprawnionych, a prawa do tekstu „Harry Potter and
  the Methods of Rationality” do Eliezera Yudkowsky’ego. Nie roszczę sobie do
  nich żadnych praw i nie udzielam na nie licencji. Metody racjonalności nie
  należą do nikogo.
* **Tekst udostępniam takim, jaki jest, bez żadnej gwarancji.** Przełożyła go
  maszyna i mogą w nim być błędy. W granicach dozwolonych przez prawo nie
  odpowiadam za skutki korzystania z niego, w tym za nieudane zaklęcia.
* **Masz prawa do któregoś z tych utworów i zastrzeżenia do projektu?** Napisz
  w [zgłoszeniach](https://github.com/filimonov/hpmor-pl/issues), a zajmę się
  tym i w razie potrzeby usunę sporny materiał.

## Autorzy i podziękowania

* **[J. K. Rowling](https://pl.wikipedia.org/wiki/J.K._Rowling)** stworzyła Harry’ego Pottera i jego świat.
* **[Eliezer Yudkowsky](https://www.yudkowsky.net)** napisał „Harry Potter and
  the Methods of Rationality” i w latach 2010–2015 publikował tę powieść
  w internecie, rozdział po rozdziale. Jest amerykańskim badaczem sztucznej
  inteligencji, założycielem [Machine Intelligence Research Institute](https://intelligence.org).
  O sztuce jasnego myślenia pisze na stronie [LessWrong](https://www.lesswrong.com).
  Więcej: [Wikipedia](https://pl.wikipedia.org/wiki/Eliezer_Yudkowsky).
* **[Andrzej Polkowski](https://pl.wikipedia.org/wiki/Andrzej_Polkowski_(t%C5%82umacz))**
  (1939–2019) nauczył Harry’ego Pottera mówić po polsku. Przełożył wszystkie
  siedem tomów (wydawnictwo Media Rodzina), a także „Opowieści z Narnii”,
  „Hobbita” i wiele innych książek. Od niego ta książka uczyła się
  polszczyzny: jego są imiona, nazwy i zaklęcia, a niektóre znajome zdania
  powtórzono słowo w słowo. Nie mógł już jej przeczytać ani poprawić, więc
  wszystkie potknięcia są nasze. Dziękujemy, Panie Andrzeju.
* **[Torben Menke](https://entorb.net)** opiekuje się
  [angielskim wydaniem w LaTeX-u](https://github.com/hpmor-book/hpmor),
  z którego pochodzą skład, okładki i skrypty. Zapoczątkował też
  [wydanie niemieckie](https://github.com/entorb/hpmor-de): zebrał w nim
  i opracował przekłady kilkorga fanów.
* **[Bogdan Butnaru](https://github.com/bogdanb)** rozpoczął wydanie angielskie
  w 2013 roku, **[Josh Larios](https://github.com/rjl20)** rozwijał je w 2015,
  a **[Reuben Thomas](https://github.com/rrthomas)** pracuje nad nim od 2017
  i wniósł do niego najwięcej zmian. Pomagali im
  [inni miłośnicy tej opowieści](https://github.com/hpmor-book/hpmor/graphs/contributors).
* Tekst polski napisały modele Claude firmy Anthropic z udziałem modelu GPT
  firmy OpenAI.

Autorzy i licencje krojów pisma: [fonts/Licenses.md](fonts/Licenses.md).

## O tym wydaniu

* Rozdziały 11 i 64 (bonusy) przeniesiono na koniec jednotomowego pliku PDF
  i e-booka. Ich numery pominięto, więc po rozdziale 10 następuje rozdział 12.
* W sześciu tomach do druku nie ma bonusów. Rozdziały zachowują numerację
  całej książki.
* Uwagi autora z początków rozdziałów pozostały po angielsku w plikach
  źródłowych i nie są drukowane. Wydrukowano dwa przypisy autora
  (rozdziały 1 i 4) oraz jego pożegnanie z czytelnikami.
* Niektóre motta pominięto w druku, ale są w plikach źródłowych rozdziałów.
* Ostrzeżenia o treści są na początku jednotomowego pliku PDF
  (`layout/hp-warning.tex`).

| Tom | Tytuł | Rozdziały |
| --- | --- | --- |
| 1 | Harry James Potter-Evans-Verres i metody racjonalności | 1–21 |
| 2 | Harry James Potter-Evans-Verres i gry profesora | 22–37 |
| 3 | Harry James Potter-Evans-Verres i cienie śmierci | 38–63 |
| 4 | Hermiona Jean Granger i wezwanie feniksa | 65–85 |
| 5 | Harry James Potter-Evans-Verres i ostatni wróg | 86–99 |
| 6 | Harry James Potter-Evans-Verres i Kamień Filozoficzny | 100–122 |

## Budowanie książki

Potrzebne są git i Docker. Najpierw zbuduj obraz z TeX Live:

```sh
docker build -t hpmor-pl translation
```

Potem uruchamiaj `translation/build.sh`:

| Polecenie | Wynik |
| --- | --- |
| `translation/build.sh` | `hpmor.pdf`, cała książka |
| `translation/build.sh ebook` | `hpmor.epub`; wymaga gotowego `hpmor.pdf`, z którego bierze okładkę |
| `translation/build.sh hpmor-N` | `hpmor-N.pdf`, tom N (od 1 do 6) |
| `translation/build.sh layout/hpmor-dust-jacket-N` | `hpmor-dust-jacket-N.pdf`, obwoluta tomu N; wymaga gotowego `hpmor-N.pdf` |
| `translation/build.sh 17` | `chapters/hpmor-chapter-017.pdf`, jeden rozdział |

Skrypt wypisuje błędy LaTeX-a i brakujące znaki. Jeśli jakieś znajdzie, kończy
się kodem 1.

Bez Dockera wystarczy TeX Live z pakietami wymienionymi w
[translation/Dockerfile](translation/Dockerfile):

* `latexmk`: wszystkie pliki PDF.
* `latexmk hpmor`, `latexmk hpmor-N`, `latexmk layout/hpmor-dust-jacket-N`:
  pojedyncze pliki.
* `latexmk -c`: usuwa pliki pomocnicze, zostawia PDF-y.
* `latexmk -C`: usuwa także PDF-y.

### Wydanie na GitHubie

Tag `pl-v*` uruchamia [release-pl.yml](.github/workflows/release-pl.yml): testy,
budowanie wszystkich plików i publikację wydania.

```sh
git tag pl-vX.Y
git push filimonov pl-vX.Y
```

`filimonov` to nazwa zdalnego repozytorium `filimonov/hpmor-pl`.

## Druk

* **Tom i obwolutę bierz z tego samego wydania.** Szerokość grzbietu zależy od
  liczby stron.
* **Papier:** domyślnie zwykły, 80 g/m². Zmienisz go w
  `layout/hp-paper-type.tex`; lista papierów jest w `layout/papers.tex`.
* **Wymiary obwoluty** pochodzą z drukarni, z której korzystali twórcy wydania
  angielskiego. Inna drukarnia może wymagać innych; zmienisz je w
  `layout/hp-dust-jacket.tex`.
* **Teksty na skrzydełkach** są w tym samym pliku, w elementach `front flap`
  i `back flap`.
* **Tom bez okładki**, na przykład do oprawy z obwolutą:

  ```sh
  docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD:/app" -w /app \
      hpmor-pl latexmk -norc -e '$options="nocover"' -r latexmkrc -g hpmor-1
  ```

  Zamiast `hpmor-1` podaj inny tom.

## Pliki

* `hpmor.tex`, `hpmor-1.tex` … `hpmor-6.tex`: cała książka i tomy.
* `chapters/`: jeden plik na rozdział.
* `layout/hp-format.tex`: ustawienia składu (klasa memoir).
* `layout/hp-markup.tex`: polecenia używane w tekście.
* `layout/hp-intro.tex`, `layout/hp-colophon.tex`: strony tytułowe i stopka redakcyjna.
* `layout/hp-polkowski.tex`: strona poświęcona Andrzejowi Polkowskiemu.
* `fonts/`: kroje pisma. Polskie znaki dodaje `scripts/make_polish_fonts.py`.
* `latexmkrc`: konfiguracja `latexmk`.
* `translation/`: warsztat przekładu.
  * `glossary.tsv`: słownik nazw i terminów; rozstrzyga w razie wątpliwości.
  * `style.md`: zasady stylu i formy grzecznościowe.
  * `continuity.md`: powtarzające się zdania i ukryte wskazówki. **Zdradza całą fabułę.**
  * `glosy/`: jak mówią poszczególni bohaterowie. **Zdradza fabułę.**
  * `tools/`: testy i skrypt budujący e-book.

`spelling-list.txt`, `GNUmakefile` i `scripts/ebook/` należą do wydania
angielskiego. Polskie wydanie ich nie używa.

## Poprawki

Zgłaszaj zdania, które brzmią nienaturalnie, i niezgodności z polskimi
wydaniami „Harry’ego Pottera”. Wystarczy cytat i numer rozdziału.

Zanim zmienisz tekst:

1. Porównaj zdanie z oryginałem. Żart, aluzja i dwuznaczność muszą przetrwać.
2. Sprawdź nazwy w `translation/glossary.tsv`, a powtarzające się zdania
   w `translation/continuity.md`.
3. Uruchom testy:

   ```sh
   python3 translation/tools/check.py 017   # jeden rozdział; bez numeru wszystkie
   python3 -m pytest -q translation
   ```

`check.py` porównuje rozdziały z angielskimi z gałęzi `origin/main`, więc
gałąź `main` musi zawierać wydanie angielskie.

Błędy angielskiego tekstu i składu zgłaszaj w
[repozytorium angielskim](https://github.com/hpmor-book/hpmor/issues).

## Zasady składu

Używaj poleceń z `layout/hp-markup.tex` zamiast bezpośredniego formatowania,
na przykład `\shout` zamiast `\textsc`.

**Dialogi** zaczynają się od pauzy: `—~` na początku akapitu albo `\dial`, gdy
kwestia następuje zaraz po narracji.

    Harry łypnął gniewnie na rodziców.
    \dial Zgłaszam sprzeciw sumienia…

**Tytuły rozdziałów:** pojedynczy, część cyklu, część cyklu z własnym tytułem.

    \chapter{Tytuł}
    \partchapter{Tytuł cyklu}{I}
    \namedpartchapter{Tytuł cyklu}{SKRÓT}{VIII}{Tytuł części}

**Początek rozdziału** ma inicjał. Gdy rozdział zaczyna się od dialogu, użyj
`\lettrinepara`.

    \lettrine{P}{adma} Patil…
    \lettrinepara[ante=—~]{D}{obry} Boże — powiedział barman…

Jeśli cały pierwszy akapit jest kursywą, obejmij go razem z inicjałem
środowiskiem `em` i zakończ `\par`.

**Śródtytuły:** `\section{…}`. Nagłówki gazet, listy i inne szczególne elementy
mają własne polecenia; wzorów szukaj w rozdziałach, w których występują.

## Inne przekłady tego wydania

* francuski: [kamaradclimber/hpmor](https://github.com/kamaradclimber/hpmor)
  i [yeKcim/hpmor](https://github.com/yeKcim/hpmor)
* [niemiecki](https://github.com/entorb/hpmor-de)
* [wietnamski](https://github.com/MarkKoro/hpmor-vietnamese)
* [esperanto](https://github.com/norwd/hpmor) (w toku)
