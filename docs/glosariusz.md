# Glosariusz

Pojęcia są ułożone alfabetycznie. Kolejne lekcje będą dodawały tu terminy, do których warto wracać podczas ćwiczeń.

## Argument

Wartość przekazana poleceniu. Na przykład w `ls /` argument `/` wskazuje katalog, którego zawartość ma wyświetlić `ls`.

## Bash

[Powłoka](#powoka), której używamy w kursie. Wykonuje polecenia wpisane w terminalu i może wykonywać polecenia zapisane w pliku, czyli w skrypcie Bash.

## GUI

Graficzny interfejs użytkownika (ang. *graphical user interface*). Pozwala obsługiwać komputer za pomocą elementów takich jak okna, menu i przyciski. Menedżer plików w Linux Mint to przykład aplikacji z GUI.

## Katalog

Miejsce w systemie plików, w którym mogą znajdować się pliki i inne katalogi. W menedżerze plików katalog jest zwykle przedstawiany jako folder.

## Katalog bieżący

Katalog, w którym w danej chwili pracuje powłoka lub program. Od niego liczy się [ścieżki względne](#sciezka-wzgledna). W Bashu `pwd` wypisuje jego ścieżkę, a `cd` pozwala go zmienić.

## Katalog domowy

Katalog przeznaczony na pliki i ustawienia danego użytkownika. Na przykład katalogiem domowym użytkownika `ania` może być `/home/ania`. W Bashu możesz do niego przejść poleceniem `cd` bez argumentu albo poleceniem `cd ~`.

## Katalog główny

Początek drzewa katalogów systemu, oznaczany jako `/`. Od niego liczy się [ścieżki bezwzględne](#sciezka-bezwzgledna).

## Opcja

Element polecenia, który zmienia sposób jego działania. W `mkdir -p kurs-linux/przyklad` opcja `-p` pozwala utworzyć po drodze także brakujący katalog `kurs-linux`.

## Powłoka

Program, który odczytuje polecenia i je wykonuje. Część poleceń, takich jak `cd`, obsługuje sam. Może też uruchamiać inne programy, na przykład `ls`.

## Ścieżka bezwzględna

Droga do pliku lub katalogu liczona od [katalogu głównego](#katalog-gowny), na przykład `/home/ania/kurs-linux`. W Linuksie zaczyna się od `/` i można jej użyć z dowolnego katalogu bieżącego.

## Ścieżka względna

Droga do pliku lub katalogu liczona od [katalogu bieżącego](#katalog-biezacy). Na przykład `robocze/notatka.txt` wskazuje plik `notatka.txt` w podkatalogu `robocze`. Po zmianie katalogu bieżącego ta sama ścieżka może prowadzić gdzie indziej.

## Terminal

Aplikacja, w której wpisujesz polecenia i widzisz tekst wypisywany przez powłokę oraz uruchamiane przez nią programy.

## Znak zachęty

Tekst wyświetlany przez powłokę, gdy czeka ona na wpisanie polecenia. Może zawierać nazwę użytkownika, nazwę komputera i bieżący katalog, na przykład `ania@laptop:~$`.
