# 2. Mapa lokalnego systemu Linux

## ℹ️ Informacja · Cel lekcji

**Około 95 minut pracy.** Po tej lekcji będziesz umiał ustalić, na jakim koncie pracujesz, rozpoznać wydanie Linux Mint i uruchomionego jądra oraz wskazać katalogi z ustawieniami, programami i dziennikami zdarzeń.

Zapiszesz wyniki w pliku `~/kurs-linux/lekcja-02-mapa/mapa-systemu.txt`. Przykładowa mapa wygląda tak. U Ciebie część wartości będzie inna.

```text
Konto: ania (whoami)
Komputer: laptop (hostname)
Katalog domowy: /home/ania (pwd po cd bez argumentów)
Dystrybucja: Linux Mint 22.1 (PRETTY_NAME w /etc/os-release)
Jądro: Linux 6.8.0-57-generic (uname -s i uname -r)

Ustawienia systemowe: /etc
Programy dostępne jako polecenia: /usr/bin, np. /usr/bin/cat
Dzienniki zdarzeń: /var/log, np. podkatalog apt
```

Pracuj w terminalu Linux Mint na swoim zwykłym koncie. Przyda się poruszanie po katalogach z lekcji [Terminal i pliki](01-terminal-i-pliki.md). Do zapisu mapy użyjesz edytora tekstu.

## 📘 Teoria · 20 minut

### Konto użytkownika, komputer i Twoje pliki

Na jednym komputerze mogą pracować różne osoby. Przy logowaniu Linux Mint rozpoznaje, z którego [konta użytkownika](../glosariusz.md#konto-uzytkownika) (ang. *user account*) korzystasz. Konto ma własną nazwę i przypisany [katalog domowy](../glosariusz.md#katalog-domowy). Tam możesz przechowywać swoje dokumenty, a aplikacje mogą tam zapisywać Twoje ustawienia. Gdy po zalogowaniu otwierasz terminal z menu, wykonujesz w nim polecenia w ramach tego konta. `whoami` wypisuje nazwę konta używanego do wykonania polecenia.

Komputer ma z kolei własną nazwę przypisaną w systemie. To [nazwa hosta](../glosariusz.md#nazwa-hosta) (ang. *hostname*). Odczytasz ją, wpisując `hostname` bez argumentów. Na komputerze o nazwie `laptop` mogą istnieć na przykład konta `ania` i `bartek`. Każde z nich ma inną nazwę, ale na obu `hostname` pokaże `laptop`.

Jeśli widzisz [znak zachęty](../glosariusz.md#znak-zachety) w postaci `ania@laptop:~$`, przed `@` jest nazwa konta, a między `@` i `:` nazwa komputera. W tym przykładzie `~` oznacza, że katalog bieżący jest Twoim katalogiem domowym. Polecenie `cd` bez argumentów przechodzi do katalogu domowego z dowolnego miejsca. Następnie `pwd` wypisuje jego pełną ścieżkę.

### Co robi system, gdy zapisujesz plik

W pierwszej lekcji zapisujesz notatkę w edytorze tekstu. Edytor pozwala wpisać treść i wybrać katalog. Gdy klikasz **Zapisz**, edytor prosi system o zapisanie danych pod wybraną ścieżką. [System operacyjny](../glosariusz.md#system-operacyjny) (ang. *operating system*) to oprogramowanie, które organizuje pracę komputera i umożliwia programom korzystanie z jego sprzętu, na przykład zapisywanie danych na dysku.

Część systemu, która obsługuje takie żądania, nazywa się [jądrem systemu](../glosariusz.md#jadro-systemu) (ang. *kernel*). Przy zapisie jądro sprawdza [uprawnienia](../glosariusz.md#uprawnienia) (ang. *permissions*), czyli to, kto może wykonać daną operację na pliku lub katalogu. Edytor uruchomiony z Twojego konta może zapisać notatkę w Twoim katalogu domowym, bo Twoje konto ma tam prawo zapisu.

Jądro przydziela też programom pamięć na dane, z których korzystają podczas pracy. Z pomocą jądra programy dzielą między siebie czas procesora, czyli czas dostępny na wykonywanie instrukcji. Dzięki temu możesz mieć jednocześnie otwarty terminal i edytor tekstu.

### Co oznaczają nazwy Linux i Linux Mint

Jądro używane w tym kursie nosi nazwę **Linux**. Żeby po uruchomieniu komputera móc się zalogować, otworzyć terminal i zapisać notatkę, potrzebujesz także innych programów. [Dystrybucja Linuksa](../glosariusz.md#dystrybucja) (ang. *Linux distribution*) łączy jądro z dobranymi programami i ustawieniami w system gotowy do zainstalowania. **Linux Mint** to dystrybucja. W jej skład wchodzą między innymi programy, z których korzystasz w pierwszej lekcji, takie jak menedżer plików i terminal.

Numer wydania dystrybucji dotyczy całego zestawu przygotowanego przez jej twórców. Jądro ma własny numer wydania, więc w mapie zapiszesz obie wartości. Do ich sprawdzenia służą dwa różne źródła.

- `cat /etc/os-release` wypisuje treść pliku z informacjami o dystrybucji. Na przykład w wierszu `PRETTY_NAME="Linux Mint 22.1"` po znaku `=` znajduje się nazwa dystrybucji wraz z numerem wydania.
- `uname` odczytuje informacje o jądrze, które aktualnie działa. W `uname -s` opcja `-s` wybiera nazwę jądra, na przykład `Linux`. W `uname -r` opcja `-r` wybiera oznaczenie jego wydania, na przykład `6.8.0-57-generic`.

### Jak czytać mapę katalogów

[System plików](../glosariusz.md#system-plikow) (ang. *file system*) pozwala zapisywać pliki pod nazwami i porządkować je w katalogach. Katalogi są ułożone w drzewo, bo w każdym z nich mogą znajdować się kolejne. Początek drzewa to [katalog główny](../glosariusz.md#katalog-gowny) oznaczony `/`. W ścieżce `/var/log` pierwszy ukośnik wskazuje katalog główny, a drugi oddziela nazwy `var` i `log`. Najpierw wchodzisz z `/` do `var`, a potem z `var` do `log`.

```text
/
├── etc/
├── home/
│   └── ania/
├── usr/
│   └── bin/
└── var/
    └── log/
```

To fragment drzewa przykładowego komputera. Gdy wiesz, czego szukasz, możesz zacząć od katalogu przeznaczonego na dany rodzaj plików.

| Ścieżka | Co pomaga znaleźć |
| --- | --- |
| `/home` | Katalogi domowe zwykłych użytkowników. Plik zapisany przez Anię w jej katalogu domowym będzie gdzieś pod `/home/ania`. |
| `/etc` | Wiele ustawień wspólnych dla całego systemu. [Plik konfiguracyjny](../glosariusz.md#plik-konfiguracyjny) (ang. *configuration file*) przechowuje ustawienia, które program odczytuje podczas pracy lub uruchamiania. W `/etc` znajdziesz też pliki informacyjne, takie jak `os-release`. |
| `/usr/bin` | Pliki wielu programów uruchamianych z terminala. Na przykład `/usr/bin/cat` to plik programu, który wypisuje treść wskazanego pliku. |
| `/var/log` | Wiele [dzienników zdarzeń](../glosariusz.md#dziennik-zdarzen) (ang. *logs*). Program może zapisać w dzienniku, co i kiedy się wydarzyło, na przykład kiedy wystąpił błąd. |

`ls /var/log` wypisuje nazwy wewnątrz katalogu. Dodanie opcji `-d` w `ls -d /var/log` sprawia, że `ls` pokazuje sam wskazany katalog. Dzięki temu jednym wywołaniem `ls -d` możesz sprawdzić kilka ścieżek z mapy bez wyświetlania zawartości każdego katalogu.

### Jak Bash wykonuje polecenie

Terminal pozwala wpisać wiersz i zobaczyć wynik. Wpisany wiersz trafia do [powłoki Bash](../glosariusz.md#bash), która ustala, jak wykonać polecenie. Część poleceń uruchamia osobne programy. Każdy z nich ma na dysku plik z instrukcjami, które komputer wykonuje po uruchomieniu programu.

Gdy wpisujesz `cat /etc/os-release`, Bash rozpoznaje `cat` jako nazwę polecenia, a `/etc/os-release` jako [argument](../glosariusz.md#argument) do przekazania programowi. Bash szuka programu `cat` w katalogach, które ma na liście do przeszukiwania. Jednym z nich jest zwykle `/usr/bin`. Gdy Bash uruchomi odnaleziony program, przekazuje mu ścieżkę pliku. Program `cat` odczytuje tekst z tego pliku i wypisuje go w terminalu.

Gdy wpisujesz `cd /`, Bash sam zmienia swój katalog bieżący. Dzięki temu następne polecenie, na przykład `ls` bez argumentów, będzie wykonane w nowym miejscu. `cd` to [polecenie wbudowane](../glosariusz.md#polecenie-wbudowane) (ang. *shell builtin*), czyli część samej powłoki.

Polecenie `type` pozwala zapytać Bash, jak rozpoznaje daną nazwę. W wyniku `type cat` zobaczysz ścieżkę do programu, a przy `type cd` informację o poleceniu wbudowanym. Po wcześniejszym użyciu `cat` Bash może też poinformować, że pamięta już ścieżkę. `type -P cat` wyszukuje program w katalogach z listy Basha i wypisuje samą znalezioną ścieżkę.

> ❗ **Ważne.** W ćwiczeniu oglądasz katalogi systemowe i odczytujesz `/etc/os-release`. Własną mapę zapisujesz w katalogu `kurs-linux` wewnątrz swojego katalogu domowego. Dzienniki mogą zawierać informacje dostępne tylko dla wybranych kont. Do mapy wystarczy wynik `ls /var/log`, bez otwierania plików z dziennikami.

## ✍️ Praca własna · Przykłady do samodzielnej analizy · 30 minut

### 1. Odczytaj nazwę konta i komputera

Jeśli znak zachęty zawiera `@`, przewidź, które polecenie wypisze część przed tym znakiem, a które część po nim. Przed `pwd` przewidź też ścieżkę do swojego katalogu domowego. Wykonaj polecenia i porównaj wyniki z przewidywaniami.

```bash
whoami
hostname
cd
pwd
```

Przejdź do katalogu głównego poleceniem `cd /`, a potem ponownie wykonaj `whoami`, `hostname` i `pwd`. Wyjaśnij, które wyniki się zmieniły. Wróć do katalogu domowego poleceniem `cd` bez argumentów.

### 2. Odróżnij wydanie jądra od wydania dystrybucji

Przewidź, co pojawi się po zmianie opcji `uname` z `-s` na `-r`. Potem wykonaj oba polecenia i odczytaj plik opisujący dystrybucję.

```bash
uname -s
uname -r
cat /etc/os-release
```

Znajdź w wydruku wiersz zaczynający się od `PRETTY_NAME=`. Wyjaśnij, skąd weźmiesz odpowiedź na pytanie o wydanie Linux Mint, a skąd na pytanie o wydanie jądra. Porównaj oba wyniki z mapą na początku lekcji.

### 3. Zobacz katalog, jego zawartość i ścieżkę do programu

Przewidź, czy `ls -d` pokaże cztery podane ścieżki, czy pliki znajdujące się w każdym z katalogów. Uruchom polecenia i wyjaśnij różnicę między ostatnimi dwoma wynikami, gdzie zmienia się tylko opcja `-d`.

```bash
ls -d /home /etc /usr/bin /var/log
ls -d /var/log
ls /var/log
```

W `ls -d` opcja `-d` każe wyświetlić sam katalog wskazany jako argument. W `ls /var/log` zobaczysz nazwy wewnątrz katalogu. Zapisz jedną nazwę z tej listy, jeśli lista zawiera wpisy.

Przewidź teraz, jak zmieni się wynik `type`, gdy zamiast `cat` podasz `cd`. Wykonaj polecenia i wyjaśnij, dlaczego dla `cat` możesz wskazać plik programu. Ostatnie polecenie pozwala odczytać samą ścieżkę do niego.

```bash
type cat
type cd
type -P cat
```

## ✍️ Praca własna · Zadanie · 35 minut

Zacznij z otwartym terminalem, na zwykłym koncie w Linux Mint. Katalog bieżący może być dowolny. Przygotuj mapę własnego komputera.

1. Utwórz katalog `~/kurs-linux/lekcja-02-mapa`.
2. Sprawdź w terminalu nazwę konta, nazwę komputera, ścieżkę do katalogu domowego, nazwę dystrybucji z wydaniem oraz nazwę i wydanie uruchomionego jądra. Zanotuj obok każdej wartości polecenie lub pole pliku, z którego ją odczytujesz.
3. Wskaż katalogi z ustawieniami systemowymi, programami i dziennikami zdarzeń. Dopisz ścieżkę programu `cat` zwróconą przez Bash i jedną nazwę zauważoną w `/var/log`. Jeśli lista jest pusta lub polecenie zgłasza brak dostępu, zanotuj, co pokazał terminal.
4. Zapisz mapę jako `mapa-systemu.txt` w przygotowanym katalogu. Przejdź do `/` i odczytaj zapisany plik poleceniem `cat`. Następnie wróć do katalogu z mapą i odczytaj go ponownie, tym razem podając samą nazwę pliku.

??? tip "Wskazówka 1 · Zbierz wartości po kolei"

    Zacznij od czterech poleceń z pierwszego przykładu. Następnie odszukaj `PRETTY_NAME` w wydruku z `cat /etc/os-release`. Do zapisu o jądrze wykorzystaj oba wyniki `uname`.

??? tip "Wskazówka 2 · Ustal ścieżkę do mapy"

    Po `cd /` ścieżka względna `mapa-systemu.txt` prowadziłaby do `/mapa-systemu.txt`. Zacznij ścieżkę od `~/kurs-linux/`, żeby Bash podstawił Twój katalog domowy. Samą nazwę pliku podaj po przejściu do katalogu mapy.

??? success "Przykładowe rozwiązanie"

    Utwórz katalog na mapę i zbierz dane o komputerze.

    ```bash
    mkdir -p ~/kurs-linux/lekcja-02-mapa
    whoami
    hostname
    cd
    pwd
    cat /etc/os-release
    uname -s
    uname -r
    ```

    Sprawdź katalogi. Odczytaj ścieżkę do programu `cat` i obejrzyj listę w `/var/log`.

    ```bash
    ls -d /etc /usr/bin /var/log
    type -P cat
    ls /var/log
    ```

    W edytorze tekstu zapisz wyniki w `~/kurs-linux/lekcja-02-mapa/mapa-systemu.txt`. Skorzystaj z układu mapy z początku lekcji. Do wiersza o dziennikach dopisz nazwę z listy albo odnotuj, że katalog jest pusty lub że `ls` zgłosiło brak dostępu.

    Sprawdź zapis z dwóch miejsc.

    ```bash
    cd /
    cat ~/kurs-linux/lekcja-02-mapa/mapa-systemu.txt
    cd ~/kurs-linux/lekcja-02-mapa
    cat mapa-systemu.txt
    ```

    W pierwszym wywołaniu Bash rozwija `~` do ścieżki bezwzględnej Twojego katalogu domowego. W drugim nazwa pliku wystarcza, bo `cd` ustawiło katalog bieżący na ten, w którym jest mapa.

## ✍️ Praca własna · Sprawdzenie · 10 minut

- Oba odczyty mapy, z `/` i z katalogu `lekcja-02-mapa`, pokazują tę samą treść.
- W mapie są wyniki z Twojego komputera oraz informacje, skąd się wzięły. Potrafisz wskazać osobno wydanie dystrybucji i wydanie jądra.
- Potrafisz odczytać z mapy, gdzie zaczniesz szukać ustawień systemowych, pliku programu i informacji o zdarzeniach.

Wyjaśnij własnymi słowami, co Bash robi po wpisaniu `cd`, a co po wpisaniu `cat mapa-systemu.txt`. W następnej lekcji sprawdzisz, jak zobaczyć uruchomiony program, gdy jeszcze pracuje, i jak go zatrzymać.
