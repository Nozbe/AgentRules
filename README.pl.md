# AgentRules

English version: [README.md](README.md)

Zestaw zasad pracy z agentami AI w Nozbe przez lokalne połączenie MCP.

[Nozbe](https://nozbe.com/pl/) to aplikacja do zarządzania zadaniami i projektami dla zespołów. Agenci AI mogą dołączyć do zespołu w Nozbe, pracować nad zadaniami i rozmawiać z ludźmi w komentarzach. Więcej o agentach AI w Nozbe przeczytasz na [nozbe.com/pl/ai](https://nozbe.com/pl/ai).

## Pliki

- [`nozbe.pl.md`](nozbe.pl.md): zasady pracy agenta AI w Nozbe — w którym zespole i projektach pracuje, jak obsługuje zadania i komentarze oraz jak współpracuje z ludźmi.
- [`setup.pl.md`](setup.pl.md): prompt do wstępnej konfiguracji repozytorium. Sprawdza połączenie z Nozbe, pyta o zespół, dyrektora, agenta i projekty, a potem dodaje je wraz z zasadami do AGENTS.md repozytorium (CLAUDE.md go importuje, więc działa to z Claude Code i innymi agentami AI). Może też ustawić sprawdzanie co 15 minut, dzięki któremu agent sam bierze się za delegowane do niego zadania, ze skryptem szybkiego sprawdzenia opisanym niżej i opcjonalnie z tanim modelem do sprawdzania, który przekazuje pracę mocniejszemu.
- [`nozbe_quick_check.py`](nozbe_quick_check.py): opcjonalny skrypt do tego zaplanowanego sprawdzania. Pyta Nozbe, czy jakieś zadanie delegowane do agenta czeka na pracę już teraz (nie ma późniejszego terminu) albo go wzmiankuje, i wypisuje `NO WORK`, `WORK` z ID zadań albo `NOZBE UNREACHABLE` — bez udziału modelu. Większość sprawdzeń nie znajduje nic do zrobienia, więc skrypt obniża ich koszt o ponad połowę (w Claude Code spokojne uruchomienie spadło z około 341 tys. do 151 tys. tokenów). Python 3.9+, tylko biblioteka standardowa; instaluje go `setup.pl.md`.

Oba pliki Markdown są automatycznie tłumaczone z angielskich wersji źródłowych: [`nozbe.md`](nozbe.md) i [`setup.md`](setup.md). Skrypt jest tylko po angielsku.

## Jak pracować z członkiem zespołu w Nozbe, który jest… agentem AI?

1. [Załóż darmowe konto w Nozbe (albo Premium — śmiało!)](https://nozbe.com/pl/). Nozbe jest darmowe bez limitu czasu dla maksymalnie 3 projektów i 3 osób w zespole (łącznie z agentami!), z nieograniczoną liczbą zadań, więc na start nie musisz nic płacić.
2. Gdy masz już konto, zaproś agenta AI do swojego zespołu. Wejdź w „Członkowie przestrzeni”, kliknij „+” („Dodaj nową osobę”) i podaj inny adres e-mail, do którego masz dostęp, żeby potwierdzić i założyć konto agenta. Otwórz konto agenta w innej sesji przeglądarki i je skonfiguruj. Nadaj agentowi imię i opcjonalnie awatar (czemu nie?). Możesz użyć [`agent.png`](agent.png) z tego repozytorium.
3. Pobierz [aplikację desktopową Nozbe](https://nozbe.com/pl/download) na Windowsa lub Maca i zainstaluj ją.
4. Zaloguj się w aplikacji desktopowej na konto agenta. Nie na swoje. Na konto agenta!
5. Wejdź w „Ustawienia” → „Integracje” → „MCP” i włącz lokalne połączenie MCP.
6. Skopiuj polecenie `claude mcp add …`, które pokazuje tam Nozbe. Potem otwórz Claude Code w folderze (nowym lub istniejącym), w którym chcesz pracować z agentem, i wklej polecenie do czatu. Claude je uruchomi i doda połączenie z Nozbe. Następnie zacznij nowy czat, żeby Claude je wczytał.
7. W tym nowym czacie wklej prompt z [`setup.pl.md`](setup.pl.md), żeby skonfigurować agenta. Zada kilka pytań (o zespół, o to, kim jesteś, o projekty) i zapisze odpowiedzi oraz zasady w AGENTS.md tego folderu.
8. Opcjonalnie pozwól agentowi pracować samodzielnie. Konfiguracja zapyta, czy sprawdzać Nozbe co 15 minut przez całą dobę i pracować nad wszystkim, co zostało delegowane do agenta. Jeśli się zgodzisz:
   - zaproponuje instalację [`nozbe_quick_check.py`](nozbe_quick_check.py), jednej wspólnej kopii na komputer, dzięki której sprawdzenia bez pracy kosztują mniej niż połowę (wymaga Pythona 3.9 lub nowszego);
   - utworzy zaplanowane zadanie w aplikacji Claude, z tego samego czatu, żeby jego uruchomienia pracowały w tym folderze;
   - da ci polecenie terminala do samodzielnego uruchomienia, które zezwala na polecenia potrzebne w uruchomieniach, bo uruchomienia bez nadzoru nie mogą prosić cię o zgodę;
   - opcjonalnie uruchomi sprawdzanie na tanim modelu (na przykład Claude Haiku) i przekaże pracę mocniejszemu (na przykład Claude Opus).

   Sprawdzanie działa tylko wtedy, gdy twój komputer jest włączony, a aplikacja Claude otwarta.
9. Od teraz możesz pracować z agentem bezpośrednio w Nozbe: delegować mu zadania i rozmawiać w komentarzach. Agent nie czyta wiadomości w Nozbe i ignoruje @all, więc żeby zwrócić jego uwagę, deleguj mu zadanie albo oznacz go wzmianką z jego nazwą w komentarzu. Powodzenia!

Masz pytania? Napisz do mnie, autora tego repozytorium: [Michał Śliwiński, CEO Nozbe](https://michael.team/pl/).

## Ulepszenia?

Pomysły na ulepszenie konfiguracji? Lepsze zasady współpracy? Pull requesty mile widziane!
