# Glosariusz

Pojęcia są ułożone alfabetycznie. Kolejne lekcje będą dodawały tu terminy, do których warto wracać podczas ćwiczeń.

## Argument

Argument (ang. *argument*) to wartość przekazana poleceniu. Na przykład w `ls /` argument `/` wskazuje katalog, którego zawartość ma wyświetlić `ls`.

## Bash

[Powłoka](#powoka), której używamy w kursie. Wykonuje polecenia wpisane w terminalu i może wykonywać polecenia zapisane w pliku, czyli w skrypcie Bash.

## Dystrybucja

Dystrybucja Linuksa (ang. *Linux distribution*) łączy [jądro Linux](#jadro-systemu) z dobranymi programami i ustawieniami w system gotowy do zainstalowania. Linux Mint to przykład dystrybucji. Jej nazwę i wydanie można odczytać z `/etc/os-release`.

## Dziennik zdarzeń

Dziennik zdarzeń (ang. *log*) to zapis zdarzeń zarejestrowanych przez system lub program. Wpis może zawierać czas zdarzenia i jego opis. Zapis dotyczący błędu może pomóc ustalić, kiedy wystąpił i czego dotyczył.

## GUI

Graficzny interfejs użytkownika (ang. *graphical user interface*). Pozwala obsługiwać komputer za pomocą elementów takich jak okna, menu i przyciski. Menedżer plików w Linux Mint to przykład aplikacji z GUI.

## Jądro systemu

Jądro systemu (ang. *kernel*) to część systemu operacyjnego, która zarządza zasobami komputera, na przykład pamięcią i czasem procesora. W Linuksie polecenie `uname -r` pokazuje wydanie aktualnie uruchomionego jądra.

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

## Konto użytkownika

Konto użytkownika (ang. *user account*) pozwala systemowi rozpoznać użytkownika i ustalić, do jakich plików ma dostęp. Konto używane na co dzień ma nazwę i przypisany [katalog domowy](#katalog-domowy). Polecenie `whoami` wypisuje nazwę konta, w ramach którego zostało wykonane.

## Menedżer plików

Menedżer plików (ang. *file manager*) to aplikacja do przeglądania katalogów i wykonywania operacji na plikach, takich jak kopiowanie lub zmiana nazwy.

## Nazwa hosta

Nazwa hosta (ang. *hostname*) to nazwa przypisana komputerowi w systemie. Polecenie `hostname` bez argumentów pokazuje bieżącą nazwę, która może też pojawić się w [znaku zachęty](#znak-zachety).

## Opcja

Opcja (ang. *option*) to element polecenia, który zmienia sposób jego działania. W `mkdir -p kurs-linux/przyklad` opcja `-p` pozwala utworzyć po drodze także brakujący katalog `kurs-linux`.

## Plik

Plik (ang. *file*) to dane zapisane pod nazwą w systemie plików. Plik może zawierać na przykład tekst, zdjęcie albo program.

## Plik konfiguracyjny

Plik konfiguracyjny (ang. *configuration file*) zawiera ustawienia programu lub części systemu. W Linuksie wiele ustawień wspólnych dla całego systemu znajduje się w katalogu `/etc`.

## Polecenie

Polecenie (ang. *command*) to instrukcja dla [powłoki](#powoka), na przykład `pwd` albo `ls /`.

## Polecenie wbudowane

Polecenie wbudowane (ang. *shell builtin*) jest wykonywane przez samą [powłokę](#powoka). Na przykład Bash obsługuje `cd`, aby zmienić własny [katalog bieżący](#katalog-biezacy).

## Powłoka

Powłoka (ang. *shell*) to program, który odczytuje polecenia i je wykonuje. Część poleceń, takich jak `cd`, obsługuje sama. Może też uruchamiać inne programy, na przykład `ls`.

## System operacyjny

System operacyjny (ang. *operating system*) to oprogramowanie, które organizuje pracę komputera i umożliwia programom korzystanie z jego sprzętu. Jego częścią jest [jądro systemu](#jadro-systemu), które między innymi przydziela programom pamięć i obsługuje zapis plików.

## System plików

System plików (ang. *file system*) to sposób organizowania i udostępniania plików i katalogów. Dzięki niemu można zapisać plik pod nazwą i później otworzyć go, podając jego [ścieżkę](#sciezka).

## Ścieżka

Ścieżka (ang. *path*) określa, jak dotrzeć do pliku lub katalogu. Zależnie od punktu startu jest [bezwzględna](#sciezka-bezwzgledna) albo [względna](#sciezka-wzgledna).

## Ścieżka bezwzględna

Ścieżka bezwzględna (ang. *absolute path*) to droga do pliku lub katalogu liczona od [katalogu głównego](#katalog-gowny), na przykład `/home/ania/kurs-linux`. W Linuksie zaczyna się od `/` i można jej użyć z dowolnego katalogu bieżącego.

## Ścieżka względna

Ścieżka względna (ang. *relative path*) to droga do pliku lub katalogu liczona od [katalogu bieżącego](#katalog-biezacy). Na przykład `robocze/notatka.txt` wskazuje plik `notatka.txt` w podkatalogu `robocze`. Po zmianie katalogu bieżącego ta sama ścieżka może prowadzić gdzie indziej.

## Terminal

Terminal (ang. *terminal*) to aplikacja, w której wpisujesz polecenia i widzisz tekst wypisywany przez powłokę oraz uruchamiane przez nią programy.

## Uprawnienia

Uprawnienia (ang. *permissions*) określają, kto może wykonać daną operację na pliku lub katalogu. Na przykład możesz mieć prawo odczytać plik i sprawdzić jego zawartość. Do zmiany treści tego pliku potrzebne jest prawo zapisu.

## Znak zachęty

Znak zachęty (ang. *prompt*) to tekst wyświetlany przez powłokę, gdy czeka ona na wpisanie polecenia. Może zawierać nazwę użytkownika, nazwę komputera i bieżący katalog, na przykład `ania@laptop:~$`.
