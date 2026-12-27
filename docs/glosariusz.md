# Glosariusz

Pojęcia są ułożone alfabetycznie. Kolejne lekcje będą dodawały tu terminy, do których warto wracać podczas ćwiczeń.

## Argument

Argument (ang. *argument*) to wartość przekazana poleceniu. Na przykład w `ls /` argument `/` wskazuje katalog, którego zawartość ma wyświetlić `ls`.

## Bash

[Powłoka](#powoka), której używamy w kursie. Wykonuje polecenia wpisane w terminalu i może wykonywać polecenia zapisane w pliku, czyli w skrypcie Bash.

## GUI

Graficzny interfejs użytkownika (ang. *graphical user interface*). Pozwala obsługiwać komputer za pomocą elementów takich jak okna, menu i przyciski. Menedżer plików w Linux Mint to przykład aplikacji z GUI.

## Katalog

Katalog (ang. *directory*) to miejsce w systemie plików, w którym mogą znajdować się pliki i inne katalogi. W menedżerze plików katalog jest zwykle przedstawiany jako folder.

## Katalog bieżący

Katalog bieżący (ang. *current working directory*) to katalog, w którym w danej chwili pracuje powłoka lub program. Od niego liczy się [ścieżki względne](#sciezka-wzgledna). W Bashu `pwd` wypisuje jego ścieżkę, a `cd` pozwala go zmienić.

## Katalog domowy

Katalog domowy (ang. *home directory*) to katalog przeznaczony na pliki i ustawienia danego użytkownika. Na przykład katalogiem domowym użytkownika `ania` może być `/home/ania`. W Bashu możesz do niego przejść poleceniem `cd` bez argumentu albo poleceniem `cd ~`.

## Katalog główny

Katalog główny (ang. *root directory*) to początek drzewa katalogów systemu, oznaczany jako `/`. Od niego liczy się [ścieżki bezwzględne](#sciezka-bezwzgledna).

## Katalog nadrzędny

Katalog nadrzędny (ang. *parent directory*) to katalog położony o jeden poziom wyżej w drzewie katalogów. Na przykład dla `/home/ania` jest nim `/home`. Zapis `..` oznacza katalog nadrzędny.

## Menedżer plików

Menedżer plików (ang. *file manager*) to aplikacja do przeglądania katalogów i wykonywania operacji na plikach, takich jak kopiowanie lub zmiana nazwy.

## Opcja

Opcja (ang. *option*) to element polecenia, który zmienia sposób jego działania. W `mkdir -p kurs-linux/przyklad` opcja `-p` pozwala utworzyć po drodze także brakujący katalog `kurs-linux`.

## Plik

Plik (ang. *file*) to dane zapisane pod nazwą w systemie plików. Plik może zawierać na przykład tekst, zdjęcie albo program.

## Polecenie

Polecenie (ang. *command*) to instrukcja dla [powłoki](#powoka), na przykład `pwd` albo `ls /`.

## Powłoka

Powłoka (ang. *shell*) to program, który odczytuje polecenia i je wykonuje. Część poleceń, takich jak `cd`, obsługuje sama. Może też uruchamiać inne programy, na przykład `ls`.

## Ścieżka

Ścieżka (ang. *path*) określa, jak dotrzeć do pliku lub katalogu. Zależnie od punktu startu jest [bezwzględna](#sciezka-bezwzgledna) albo [względna](#sciezka-wzgledna).

## Ścieżka bezwzględna

Ścieżka bezwzględna (ang. *absolute path*) to droga do pliku lub katalogu liczona od [katalogu głównego](#katalog-gowny), na przykład `/home/ania/kurs-linux`. W Linuksie zaczyna się od `/` i można jej użyć z dowolnego katalogu bieżącego.

## Ścieżka względna

Ścieżka względna (ang. *relative path*) to droga do pliku lub katalogu liczona od [katalogu bieżącego](#katalog-biezacy). Na przykład `robocze/notatka.txt` wskazuje plik `notatka.txt` w podkatalogu `robocze`. Po zmianie katalogu bieżącego ta sama ścieżka może prowadzić gdzie indziej.

## Terminal

Terminal (ang. *terminal*) to aplikacja, w której wpisujesz polecenia i widzisz tekst wypisywany przez powłokę oraz uruchamiane przez nią programy.

## Znak zachęty

Znak zachęty (ang. *prompt*) to tekst wyświetlany przez powłokę, gdy czeka ona na wpisanie polecenia. Może zawierać nazwę użytkownika, nazwę komputera i bieżący katalog, na przykład `ania@laptop:~$`.
