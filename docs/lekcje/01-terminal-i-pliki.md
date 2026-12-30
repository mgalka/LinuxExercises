# 1. Terminal i pliki

## ℹ️ Cel lekcji

**Około 90 minut pracy.** W Linuksie [katalog](../glosariusz.md#katalog) (ang. *directory*) to to samo co folder w Windowsie. W tym kursie będziemy używać nazwy **katalog**.

### Po tej lekcji będziesz umiał

- wyjaśnić, do czego służą terminal i Bash
- przechodzić między katalogami oraz wskazywać pliki za pomocą ścieżek względnych i bezwzględnych
- tworzyć katalogi, kopiować pliki i zmieniać ich nazwy z terminala

Na koniec w `~/kurs-linux` utworzysz projekt z dwoma [plikami](../glosariusz.md#plik) (ang. *files*).

```text
lekcja-01-projekt/
├── materialy/
│   └── notatka zrodlowa.txt
└── robocze/
    └── notatka robocza.txt
```

Oba pliki będą miały tę samą treść. Sprawdzisz, czy z dowolnego miejsca w systemie potrafisz wskazać kopię jednym poleceniem, a potem otworzysz ją w [menedżerze plików](../glosariusz.md#menedzer-plikow) (ang. *file manager*).

Jeśli zaczynasz kurs, zajrzyj do przewodnika [Jak pracować z lekcją](../jak-pracowac-z-lekcja.md).

## 📘 Teoria · 15 minut

### Terminal, Bash i polecenie

W menu Linux Mint wyszukaj **Terminal** i otwórz go. [Terminal](../glosariusz.md#terminal) to aplikacja, w której wpisujesz [polecenia](../glosariusz.md#polecenie) (ang. *commands*) i oglądasz ich wyniki.

[Bash](../glosariusz.md#bash) to [powłoka](../glosariusz.md#powoka) (ang. *shell*) uruchomiona w terminalu. Odczytuje wpisany wiersz, rozpoznaje polecenie i przekazuje mu [argumenty](../glosariusz.md#argument) (ang. *arguments*), czyli informacje potrzebne do wykonania pracy.

Na przykład w wierszu `ls /` poleceniem jest `ls`, a argumentem `/`. Bash uruchamia program `ls`, który wyświetla zawartość wskazanego katalogu. Polecenie `cd` Bash obsługuje sam, ponieważ zmienia ono katalog bieżący powłoki.

Wykonuj polecenia po kolei i zatwierdzaj każde klawiszem **Enter**. Gdy po wykonaniu polecenia znów widzisz [znak zachęty](../glosariusz.md#znak-zachety) (ang. *prompt*), powłoka jest gotowa na kolejne. Niektóre polecenia, na przykład udane `cd`, wracają do znaku zachęty bez wypisywania wyniku.

### Katalog bieżący i ścieżki

[Katalog bieżący](../glosariusz.md#katalog-biezacy) (ang. *current working directory*) to miejsce, w którym teraz pracuje powłoka. `pwd` pokazuje to miejsce, `ls` bez argumentu wyświetla jego zawartość, a `cd` pozwala przejść do innego katalogu.

[Ścieżka](../glosariusz.md#sciezka) (ang. *path*) wskazuje drogę do pliku lub katalogu. Możesz podać ją od katalogu głównego albo od katalogu bieżącego.

| Zapis | Jak go czytać |
| --- | --- |
| `/` | [Katalog główny](../glosariusz.md#katalog-gowny) (ang. *root directory*) systemu plików. |
| `~` | [Katalog domowy](../glosariusz.md#katalog-domowy) (ang. *home directory*). Bash rozwinie `~` na początku ścieżki, np. `~/kurs-linux`, do ścieżki Twojego katalogu domowego. |
| `.` | Katalog bieżący. |
| `..` | [Katalog nadrzędny](../glosariusz.md#katalog-nadrzedny) (ang. *parent directory*). |
| `/home/ania/kurs-linux` | [Ścieżka bezwzględna](../glosariusz.md#sciezka-bezwzgledna) (ang. *absolute path*). Zaczyna się od `/` i wskazuje to samo miejsce z każdego katalogu. |
| `kurs-linux` | [Ścieżka względna](../glosariusz.md#sciezka-wzgledna) (ang. *relative path*). Wskazuje katalog `kurs-linux` wewnątrz katalogu bieżącego. |

Ścieżka względna opisuje drogę od miejsca, które pokazuje `pwd`. Jeśli jesteś w `/home/ania`, zapis `kurs-linux/lekcja-01-przyklad` prowadzi do `/home/ania/kurs-linux/lekcja-01-przyklad`. Po przejściu do `/home/ania/kurs-linux` wystarczy `lekcja-01-przyklad`. Ten sam dłuższy zapis prowadziłby teraz do `/home/ania/kurs-linux/kurs-linux/lekcja-01-przyklad`. Ścieżka względna zależy więc od punktu startu.

## ✍️ Przykłady do samodzielnej analizy · 25 minut

### 1. Zobacz ten sam katalog w terminalu i menedżerze plików

Wróć do katalogu domowego, sprawdź jego ścieżkę i utwórz katalog do przykładu.

```bash
cd ~
pwd
mkdir -p kurs-linux/lekcja-01-przyklad
ls
```

`cd ~` przechodzi do katalogu domowego, a `pwd` wypisuje jego ścieżkę. Zapisz ją do zadania. `mkdir -p` tworzy katalog przykładu i brakujące katalogi po drodze. `ls` pokazuje zawartość katalogu domowego, w której pojawił się `kurs-linux`.

W [interfejsie graficznym](../glosariusz.md#gui) (GUI, ang. *graphical user interface*) otwórz menedżer plików, przejdź do katalogu domowego i znajdź `kurs-linux/lekcja-01-przyklad`.

Zapisz, co według Ciebie pokaże każde z dwóch wywołań `pwd`. Porównaj przewidywania z wynikiem po wykonaniu poleceń.

```bash
cd kurs-linux/lekcja-01-przyklad
pwd
cd ..
pwd
ls .
```

Pierwsze `cd` przechodzi do katalogu przykładu i pierwsze `pwd` pokazuje jego ścieżkę. `cd ..` przechodzi o jeden poziom wyżej, do `kurs-linux`, co potwierdza drugie `pwd`. `ls .` wyświetla zawartość tego katalogu.

Teraz spróbuj ponownie wykonać `cd kurs-linux/lekcja-01-przyklad`. Przed wykonaniem ustal, w jakim katalogu Bash zacznie szukać `kurs-linux`. Po komunikacie o błędzie wykonaj `pwd`, żeby sprawdzić, gdzie nadal jesteś. Następnie wejdź do katalogu przykładu, podając `cd` ścieżkę zaczynającą się od `~`.

```bash
cd ~/kurs-linux/lekcja-01-przyklad
pwd
```

Tu Bash podstawia ścieżkę katalogu domowego w miejsce `~`, a `cd` przechodzi do katalogu przykładu. Wynik `pwd` powinien zgadzać się z pierwszym wynikiem z poprzedniego bloku.

Przewidź teraz, gdzie trafisz po samym `cd`, a gdzie po `cd -`. Wykonaj blok z katalogu przykładu.

```bash
cd
pwd
cd -
pwd
```

`cd` bez argumentu przechodzi do katalogu domowego. `cd -` wraca do poprzedniego katalogu, tutaj `lekcja-01-przyklad`, i wypisuje jego ścieżkę. Oba wywołania `pwd` pozwalają sprawdzić, gdzie jesteś po każdym przejściu.

### 2. Skopiuj plik i zmień nazwę kopii

Przygotuj w katalogu przykładu plik źródłowy i miejsce na kopię.

```bash
touch "plik zrodlowy.txt"
mkdir -p kopie
ls
```

`touch` tworzy pusty plik pod podaną nazwą, jeśli plik jeszcze nie istnieje. `mkdir -p` przygotowuje podkatalog `kopie`. Po `ls` zobaczysz obie pozycje w katalogu przykładu.

> ❗ **Ważne.** Ujmij ścieżkę zawierającą spacje w cudzysłowy. Dzięki temu Bash potraktuje `plik zrodlowy.txt` jako jeden argument.

`cp` przyjmuje źródło (ang. *source*) i cel (ang. *destination*). Gdy celem jest istniejący katalog, kopia trafia do niego pod nazwą pliku źródłowego.

```bash
cp -i "plik zrodlowy.txt" kopie/
ls kopie
```

`cp -i` kopiuje plik do `kopie/`. `-i` to [opcja](../glosariusz.md#opcja) (ang. *option*), dzięki której `cp` pyta o zgodę, jeśli plik docelowy już istnieje. `ls kopie` wyświetla zawartość podkatalogu i pozwala sprawdzić nazwę kopii.

Sprawdź też w GUI, czy plik jest w obu katalogach. Teraz użyj `mv` z dwiema ścieżkami w katalogu `kopie`. Przewidź, jakie nazwy zobaczysz, i sprawdź wynik.

```bash
mv -i "kopie/plik zrodlowy.txt" "kopie/kopia pliku.txt"
ls .
ls kopie
```

`mv -i` przenosi plik pod ścieżkę docelową. Obie ścieżki są w `kopie`, więc zmienia się nazwa kopii. `-i` działa tu tak samo jak w `cp`. `ls .` pokazuje plik źródłowy, a `ls kopie` pokazuje teraz `kopia pliku.txt`.

## ✍️ Zadanie · 40 minut

Zbuduj projekt z początku lekcji.

1. W terminalu utwórz `~/kurs-linux/lekcja-01-projekt` oraz znajdujące się w nim katalogi `materialy` i `robocze`.
2. Otwórz edytor tekstu z menu Mint. Wpisz zdanie `Pierwszy projekt z terminala.` i zapisz plik jako `notatka zrodlowa.txt` w katalogu `materialy`.
3. W terminalu skopiuj plik do `robocze`. Sprawdź, pod jaką nazwą pojawił się w tym katalogu. Następnie zmień nazwę kopii na `notatka robocza.txt`.
4. Przejdź do `/` i użyj `ls` ze ścieżką bezwzględną do kopii. Ścieżkę złóż z wyniku `pwd` dla katalogu domowego i dalszej drogi do pliku. Odnajdź plik także w menedżerze plików i otwórz go.

??? tip "Wskazówka 1 · Ustal miejsce i kolejność"

    Wejdź do katalogu projektu. Czy z tego miejsca możesz wskazać źródło ścieżką zaczynającą się od `materialy/`? Wykonaj kopiowanie, sprawdź zawartość `robocze` i dopiero wtedy zmień nazwę kopii.

??? tip "Wskazówka 2 · Ustal argumenty poleceń"

    W `cp -i` pierwszym argumentem po opcji jest ścieżka do pliku źródłowego, a drugim jest `robocze/`. W poleceniu `mv -i` obie ścieżki zaczynają się od `robocze/`. Ujmij każdą ścieżkę ze spacją w cudzysłowy.

??? success "Przykładowe rozwiązanie"

    Zacznij od przygotowania katalogów.

    ```bash
    mkdir -p ~/kurs-linux/lekcja-01-projekt
    cd ~/kurs-linux/lekcja-01-projekt
    mkdir -p materialy robocze
    ```

    Pierwsze `mkdir -p` tworzy katalog projektu. Po `cd` jesteś w projekcie, więc drugie `mkdir -p` tworzy w nim `materialy` i `robocze`. Zapisz plik źródłowy w edytorze tekstu, zgodnie z krokiem 2 zadania.

    Następnie skopiuj zapisany plik i zmień nazwę kopii.

    ```bash
    cp -i "materialy/notatka zrodlowa.txt" robocze/
    ls robocze
    mv -i "robocze/notatka zrodlowa.txt" "robocze/notatka robocza.txt"
    ls materialy
    ls robocze
    ```

    Pierwsze `ls robocze` pokazuje kopię pod nazwą `notatka zrodlowa.txt`. Po `mv -i` polecenie `ls materialy` pokazuje nadal plik źródłowy, a ostatnie `ls robocze` pokazuje kopię pod nazwą `notatka robocza.txt`.

    Jeśli `pwd` w Twoim katalogu domowym pokazał `/home/ania`, sprawdzenie z katalogu głównego wygląda tak. Podstaw ścieżkę do swojego katalogu domowego.

    ```bash
    cd /
    ls "/home/ania/kurs-linux/lekcja-01-projekt/robocze/notatka robocza.txt"
    ```

    `cd /` przechodzi do katalogu głównego. `ls` wskazuje kopię za pomocą pełnej ścieżki, więc działa także z tego miejsca.

## ✍️ Sprawdzenie · 10 minut

- `ls materialy` uruchomione z katalogu projektu pokazuje `notatka zrodlowa.txt`, a `ls robocze` pokazuje `notatka robocza.txt`.
- `ls` ze ścieżką bezwzględną wskazuje kopię także po przejściu do `/`.
- Po otwarciu obu plików w GUI widzisz w każdym zdanie `Pierwszy projekt z terminala.`.

Wyjaśnij własnymi słowami, dlaczego ścieżka `robocze/notatka robocza.txt` zaczyna wskazywać inne miejsce po przejściu do `/`, choć plik został w tym samym katalogu. W lekcji [Mapa lokalnego systemu Linux](02-mapa-systemu.md) wykorzystasz tę samą umiejętność do oglądania katalogów i plików własnego systemu.
