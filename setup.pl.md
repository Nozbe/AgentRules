# Konfiguracja repozytorium do pracy z Nozbe

> **Tłumaczenie — nie edytuj tego pliku bezpośrednio.**
> Wersją źródłową jest `setup.md` (angielski). Wprowadź zmiany tam, a następnie wygeneruj ten plik ponownie.

Użyj tego promptu w repozytorium, gdy Nozbe jest już połączone przez MCP. Sprawdza Nozbe, pyta mnie o to, czego brakuje, i zapisuje wynik w AGENTS.md repozytorium, żeby `nozbe.md` wiedziało, z jakiego zespołu, osób i projektów korzystać. AGENTS.md działa z każdym agentem AI; CLAUDE.md tylko go importuje, więc Claude Code też go czyta.

## Kroki

1. **Sprawdzasz połączenie.** Potwierdzasz, że masz dostęp do Nozbe, i sprawdzasz, które konto jest zalogowane. Jeśli nie masz dostępu, przerywasz i mówisz mi, żebym najpierw połączył Nozbe przez MCP.
2. **Agent.** Połączenie MCP musi korzystać z konta agenta, a nie dyrektora. Pokazujesz mi zalogowane konto i pytasz, czy to agent. Jeśli nie, mówisz mi, żebym wylogował się z aplikacji desktopowej Nozbe, zalogował jako agent i odświeżył połączenie MCP, a potem sprawdzasz ponownie. Gdy potwierdzę, że zalogowany jest agent, bierzesz z tego konta identyfikator użytkownika agenta. Jego identyfikator członka zespołu bierzesz w kroku 3.
3. **Zespół.** Wypisujesz zespoły (przestrzenie), do których należy agent, i pytasz, w którym z nich pracuje to repozytorium. Jeśli jest tylko jeden, prosisz mnie o potwierdzenie. Gdy zespół zostanie wybrany, bierzesz z zalogowanego konta identyfikator członka zespołu agenta w tym zespole.
4. **Dyrektor.** Wypisujesz pozostałych członków tego zespołu i pytasz, który z nich to ja, dyrektor.

   Dla obu osób zapisujesz nazwę użytkownika w Nozbe (tę, którą pisze się po „@” we wzmiance), identyfikator użytkownika (ich konto, takie samo w każdym zespole) i identyfikator członka zespołu w tym zespole (Nozbe używa go dla osób przypisanych do zadań i autorów komentarzy). Jeśli nazwa użytkownika nie jest widoczna, pytasz mnie o nią.
5. **Projekt.** Ustalasz nazwę repozytorium (nazwę jego folderu). Szukasz w zespole projektu o tej samej nazwie.
   - Jeśli taki jest, prosisz mnie o potwierdzenie, że to projekt tego repozytorium.
   - Jeśli go nie ma, proponujesz jego utworzenie. Gdy się zgodzę, tworzysz w zespole projekt o nazwie repozytorium, widoczny dla całego zespołu.

   To jest projekt główny. Potem pytasz mnie, czy agent ma pracować także w innych projektach zespołu. Każdy, który wskażę, odszukujesz w zespole i prosisz mnie o jego potwierdzenie.
6. **Zapisujesz AGENTS.md.** Pokazujesz mi, co dodasz, a gdy się zgodzę, dodajesz to do AGENTS.md repozytorium (tworzysz plik, jeśli nie istnieje):

   ```markdown
   ## Nozbe

   - Zespół: [nazwa zespołu] (ID: [team_id])
   - Dyrektor: @[nazwa_użytkownika] (identyfikator użytkownika: [user_id], identyfikator członka zespołu: [team_member_id])
   - Agent: @[nazwa_użytkownika] (identyfikator użytkownika: [user_id], identyfikator członka zespołu: [team_member_id])
   - Projekt: [nazwa projektu] (https://nozbe.app/teams/[team_id]/projects/[project_id])
   ```

   Dla każdego kolejnego projektu z kroku 5 dodajesz po pierwszym kolejny wiersz „Projekt” w tej samej postaci. Pierwszy wiersz „Projekt” to projekt główny (zasada 2.3 w nozbe.pl.md).

   Zachowujesz dokładnie tę postać wierszy: skrypt szybkiego sprawdzenia (`nozbe_quick_check.py`, krok 8) odczytuje z nich wiersz dyrektora, wiersz agenta, każdy wiersz „Projekt” oraz wiersz zadania Agent z kroku 10. Jeśli ten szablon się zmieni, razem z nim zmieniasz wzorce w skrypcie.

   Potem upewniasz się, że Claude Code czyta AGENTS.md: jeśli nie ma CLAUDE.md, tworzysz go z samym `@AGENTS.md`. Jeśli CLAUDE.md istnieje, ale nie importuje AGENTS.md, dodajesz `@AGENTS.md` na jego początku.
7. **Zasady.** Gdy konfiguracja Nozbe jest gotowa, pytasz mnie, jak dodać zasady, czyli `nozbe.pl.md` z https://github.com/Nozbe/AgentRules:
   - **Skopiować je.** Pobierasz `nozbe.pl.md` z repozytorium i wklejasz jego zawartość do AGENTS.md.
   - **Dodać odwołanie.** Dodajesz `@nozbe.pl.md` do AGENTS.md. Sam skopiuję `nozbe.pl.md` do repozytorium.
8. **Zaplanowane sprawdzanie.** Pytasz mnie, czy zadania delegowane do agenta mają być wykonywane samodzielnie (zasada 5.5 w nozbe.pl.md). Jeśli się zgodzę:
   - **Skrypt szybkiego sprawdzenia.** Proponujesz instalację `nozbe_quick_check.py` z https://github.com/Nozbe/AgentRules. Skrypt wykonuje szybkie sprawdzenie (zasada 7.8 w nozbe.pl.md) bez udziału modelu, więc uruchomienie, które nie ma nic do zrobienia, kosztuje mniej niż połowę (zmierzone w Claude Code: około 341 tys. → 151 tys. tokenów na spokojne uruchomienie). Wymaga Pythona 3.9 lub nowszego. Połączenie MCP z Nozbe odczytuje z konfiguracji Claude Code; w innej aplikacji AI zaplanowane zadanie ustawia zamiast tego `NOZBE_MCP_URL` i `NOZBE_MCP_HEADERS` (zobacz początek skryptu). Jeśli się zgodzę, pobierasz go do wspólnego folderu w moim folderze domowym, raz na komputer: działa tak samo z jednym repozytorium, jak i z wieloma, a jeśli już tam jest z innego repozytorium, korzystasz z niego.

     ```bash
     mkdir -p ~/.claude/scheduled-tasks && curl -fsSL https://raw.githubusercontent.com/Nozbe/AgentRules/main/nozbe_quick_check.py -o ~/.claude/scheduled-tasks/nozbe_quick_check.py
     ```

     Jeśli skrypt już tam jest, porównujesz `python3 [ścieżka skryptu] --version` z `SCRIPT_VERSION` w kopii z repozytorium i pobierasz go ponownie tylko wtedy, gdy jest starszy albo nie wypisuje wersji (kopie sprzed 1.0.0 nie znają `--version`). Potem raz uruchamiasz `python3 [ścieżka skryptu] [ścieżka repozytorium]` w tym repozytorium: powinien wypisać `NO WORK` albo `WORK`, bez wiersza z `check failed`. Jeśli `python3` nie jest dostępny albo skrypt wypisze coś innego (na przykład `NOZBE UNREACHABLE` albo `WORK` z wierszem `check failed`), mówisz mi, co wypisał, nie używasz skryptu i korzystasz z promptu bez niego. Poniżej `[ścieżka skryptu]` to pełna ścieżka skryptu (na przykład `/Users/[ja]/.claude/scheduled-tasks/nozbe_quick_check.py`).
   - Tworzysz w Claude (albo w aplikacji AI, której używam) na tym komputerze zaplanowane zadanie o nazwie „[nazwa projektu głównego]: praca nad zadaniami delegowanymi do agenta”, uruchamiane co 15 minut przez całą dobę (cron `*/15 * * * *`), z jednym z poniższych promptów: pierwszym, jeśli skrypt szybkiego sprawdzenia jest zainstalowany, w przeciwnym razie drugim. Wpisujesz w nim pełną ścieżkę repozytorium i ścieżkę skryptu. Jeśli podam inne godziny, używasz ich. Tworzysz je z tej sesji, otwartej w repozytorium: zaplanowane uruchomienia pracują w folderze sesji, która utworzyła zadanie, a nie w ścieżce podanej w prompcie, więc to tam czytają AGENTS.md i `.claude/settings.json`.
   - Dodajesz ten wiersz do sekcji Nozbe w AGENTS.md (z ostatnim zdaniem tylko wtedy, gdy skrypt szybkiego sprawdzenia jest zainstalowany):

     ```markdown
     - **Zaplanowane sprawdzanie:** co 15 minut przez całą dobę na komputerze dyrektora (sekcja 7 w nozbe.pl.md). Szybkie sprawdzenie wykonuje `[ścieżka skryptu]` (zasada 7.8).
     ```
   - Dodajesz `.scheduled/` do pliku `.gitignore` repozytorium (tworzysz go w razie potrzeby). Tam trafia plik blokady (zasada 7.2 w nozbe.pl.md).
   - Uruchomienia bez nadzoru nie mogą prosić o zgodę, więc każde polecenie powłoki, którego wcześniej nie dozwolono, zostaje odrzucone. Nie możesz zmieniać własnych uprawnień, więc dajesz mi polecenie terminala do samodzielnego uruchomienia, które tworzy plik `.claude/settings.json` repozytorium (albo odpowiednik w mojej aplikacji AI) z regułami zezwoleń dla poleceń potrzebnych w uruchomieniach. Wpisujesz pełną ścieżkę repozytorium i dodajesz polecenia budowania, testów i uploadów projektu oraz wszystkie inne polecenia, których wymagają jego zasady (zasada 7.9 w nozbe.pl.md), jeśli je ma. Zostawiasz `Bash(python3 [ścieżka skryptu]:*)` tylko wtedy, gdy skrypt szybkiego sprawdzenia jest zainstalowany. Pomijasz `git push`, jeśli tego repozytorium nigdy nie wypycha się bez mojej zgody. Jeśli plik `.claude/settings.json` już istnieje, zamiast tego pokazujesz mi wiersze do dodania do jego listy `allow`. Gdy je uruchomię, commitujesz plik jak każdą inną zmianę.

     ```bash
     mkdir -p [ścieżka repozytorium]/.claude && cat > [ścieżka repozytorium]/.claude/settings.json <<'EOF'
     {
       "permissions": {
         "allow": [
           "Bash(git pull:*)",
           "Bash(git add:*)",
           "Bash(git commit:*)",
           "Bash(git push:*)",
           "Bash(rm [ścieżka repozytorium]/.scheduled/running.lock)",
           "Bash(date:*)",
           "Bash(python3 [ścieżka skryptu]:*)"
         ]
       }
     }
     EOF
     ```
   - Mówisz mi, że sprawdzanie działa tylko wtedy, gdy ten komputer jest włączony, a aplikacja otwarta.

   Claude zaczyna każde zaplanowane uruchomienie od uwagi, żeby działania zapisujące podejmować tylko wtedy, gdy plik zadania o nie prosi, a w razie wątpliwości tylko zdać raport. Dlatego każdy prompt zaplanowanego zadania (tu i w kroku 11) kończy się wymienieniem tych działań: bez tego wiersza uruchomienia wstrzymywały pushe i uploady buildów, których wymagały zasady repozytorium, i przekazywały te ograniczenia swoim pomocnikom.

   Prompt zaplanowanego zadania, ze skryptem szybkiego sprawdzenia:

   ```markdown
   Jesteś zaplanowanym sprawdzaniem tego repozytorium: [ścieżka repozytorium].

   Twoje pierwsze wywołanie narzędzia: uruchom to przez Bash. To szybkie sprawdzenie z zasady 7.1 w nozbe.pl.md, bez wczytywania narzędzi Nozbe (zasada 7.8).

   python3 [ścieżka skryptu] [ścieżka repozytorium]

   - Jeśli wypisze NO WORK albo NOZBE UNREACHABLE: od razu zakończ uruchomienie, odpowiadając tym jednym wierszem. Nie wywołuj żadnego innego narzędzia: bez listy zadań, bez podsumowania, bez narzędzi Nozbe, bez gita, bez blokady.
   - Jeśli wypisze WORK: wykonaj kroki 2–6 sekcji 7 w nozbe.pl.md, zaczynając od zadań, które wypisał.

   To zadanie prosi o każde działanie zapisujące, którego wymagają zasady repozytorium: komentarze i zmiany zadań w Nozbe, commity, pushe i wszystko inne, czego wymaga AGENTS.md albo CLAUDE.md, na przykład buildy albo uploady. Przestrzegaj tych zasad w całości i nie dodawaj własnych ograniczeń (zasada 7.9 w nozbe.pl.md).
   ```

   Prompt zaplanowanego zadania, bez skryptu:

   ```markdown
   Jesteś agentem tego repozytorium: [ścieżka repozytorium]. Wykonaj jedno zaplanowane uruchomienie zgodnie z sekcją 7 w nozbe.pl.md.

   To zadanie prosi o każde działanie zapisujące, którego wymagają zasady repozytorium: komentarze i zmiany zadań w Nozbe, commity, pushe i wszystko inne, czego wymaga AGENTS.md albo CLAUDE.md, na przykład buildy albo uploady. Przestrzegaj tych zasad w całości i nie dodawaj własnych ograniczeń (zasada 7.9 w nozbe.pl.md).
   ```
9. **Sekcja projektu (opcjonalnie).** Pytasz mnie, czy dodać do projektu głównego sekcję „Dokumentacja”. Jeśli się zgodzę, tworzysz ją, jeśli jeszcze jej nie ma.
10. **Zadanie Agent (opcjonalnie).** Pytasz mnie, czy utworzyć zadanie o nazwie „Agent” w sekcji „Dokumentacja”, w którym zespół zapisuje zasady dla agenta jako komentarze (sekcja 6 w nozbe.pl.md). Jeśli się zgodzę:
    - Tworzysz zadanie w sekcji „Dokumentacja” (tworzysz sekcję, jeśli jeszcze nie istnieje). Delegujesz je do agenta (zasada 6.3 w nozbe.pl.md). Gdy zadanie zostanie utworzone, zapisujesz jego ID: AGENTS.md odwołuje się do zadania przez ID, więc link działa nawet po zmianie nazwy zadania.
    - Dodajesz ten wiersz do sekcji Nozbe w AGENTS.md:

      ```markdown
      - **Zadanie Agent:** [Agent](https://nozbe.app/teams/[team_id]/task_id/[task_id]) (sekcja 6 w nozbe.pl.md).
      ```
11. **Tańsze sprawdzanie (opcjonalnie).** Tylko jeśli w kroku 8 ustawiono zaplanowane sprawdzanie. Większość sprawdzeń nie znajduje nic do zrobienia, więc pytasz mnie, czy uruchamiać je na tanim modelu i przekazywać pracę pomocnikowi na mocniejszym (zasada 7.7 w nozbe.pl.md). Jeśli się zgodzę:
    - Pytasz, jakich modeli użyć. Proponujesz najtańszy do sprawdzania (na przykład Claude Haiku) i najmocniejszy dla pomocnika (na przykład Claude Opus).
    - Ustawiasz model zaplanowanego zadania na model sprawdzania i zastępujesz jego prompt jednym z poniższych: pierwszym, jeśli w kroku 8 zainstalowano skrypt szybkiego sprawdzenia, w przeciwnym razie drugim.
    - Zmieniasz wiersz o zaplanowanym sprawdzaniu w AGENTS.md na (z ostatnim zdaniem tylko wtedy, gdy skrypt szybkiego sprawdzenia jest zainstalowany):

      ```markdown
      - **Zaplanowane sprawdzanie:** co 15 minut przez całą dobę na komputerze dyrektora, na [model sprawdzania], z pracą przekazywaną pomocnikowi na [model pomocnika] (sekcja 7 w nozbe.pl.md, zasada 7.7). Szybkie sprawdzenie wykonuje `[ścieżka skryptu]` (zasada 7.8).
      ```
    - Proponujesz test: delegujesz zadanie do agenta („odpowiedz w komentarzu wynikiem polecenia `date`”). Po następnym uruchomieniu sprawdzasz, że zadanie ma plan, odpowiedź i przypiętą checklistę, zostało delegowane z powrotem do mnie, a folder `.scheduled/` jest pusty. Potem delegujesz zadanie, które wymaga małego commita, i sprawdzasz, że został zrobiony commit i push zgodnie z zasadami repozytorium, a polecenie uruchomienia dla pomocnika zawiera polecenie z promptu poniżej, słowo w słowo, bez dodatków.

    Prompt zaplanowanego zadania, ze skryptem szybkiego sprawdzenia:

    ```markdown
    Jesteś zaplanowanym sprawdzaniem tego repozytorium: [ścieżka repozytorium].

    Twoje pierwsze wywołanie narzędzia: uruchom to przez Bash. To szybkie sprawdzenie z zasady 7.1 w nozbe.pl.md, bez wczytywania narzędzi Nozbe (zasada 7.8).

    python3 [ścieżka skryptu] [ścieżka repozytorium]

    - Jeśli wypisze NO WORK albo NOZBE UNREACHABLE: od razu zakończ uruchomienie, odpowiadając tym jednym wierszem. Nie wywołuj żadnego innego narzędzia: bez listy zadań, bez podsumowania, bez narzędzi Nozbe, bez gita, bez blokady.
    - Jeśli wypisze WORK: uruchom jednego pomocnika (subagenta) na [model pomocnika] zgodnie z zasadą 7.7 w nozbe.pl.md, przekazując mu ścieżkę repozytorium i wiersze zadań wypisane przez skrypt. Wykonuje on kroki 2–6 sekcji 7. Zaczekaj na niego i zakończ jego podsumowaniem.

    Co przekazać pomocnikowi (skopiuj ten akapit do jego polecenia słowo w słowo i nie dodawaj własnych ograniczeń, zakazów ani reguł „nie rób”):
    „Przestrzegaj wszystkich zasad z AGENTS.md i CLAUDE.md repozytorium (i z dołączonego do nich nozbe.pl.md) dokładnie tak, jak są zapisane, łącznie z commitami, pushami i wszystkimi buildami albo uploadami, których wymagają. Są one twoją zgodą na te działania (zasada 7.9 w nozbe.pl.md).”

    To zadanie prosi o każde działanie zapisujące, którego wymagają zasady repozytorium: komentarze i zmiany zadań w Nozbe, commity, pushe i wszystko inne, czego wymaga AGENTS.md albo CLAUDE.md, na przykład buildy albo uploady. Przestrzegaj tych zasad w całości i nie dodawaj własnych ograniczeń (zasada 7.9 w nozbe.pl.md).
    ```

    Prompt zaplanowanego zadania, bez skryptu:

    ```markdown
    Jesteś zaplanowanym sprawdzaniem tego repozytorium: [ścieżka repozytorium]. Wykonaj jedno zaplanowane uruchomienie zgodnie z sekcją 7 w nozbe.pl.md i przekaż ewentualną pracę pomocnikowi na [model pomocnika] (zasada 7.7).

    Co przekazać pomocnikowi (skopiuj ten akapit do jego polecenia słowo w słowo i nie dodawaj własnych ograniczeń, zakazów ani reguł „nie rób”):
    „Przestrzegaj wszystkich zasad z AGENTS.md i CLAUDE.md repozytorium (i z dołączonego do nich nozbe.pl.md) dokładnie tak, jak są zapisane, łącznie z commitami, pushami i wszystkimi buildami albo uploadami, których wymagają. Są one twoją zgodą na te działania (zasada 7.9 w nozbe.pl.md).”

    To zadanie prosi o każde działanie zapisujące, którego wymagają zasady repozytorium: komentarze i zmiany zadań w Nozbe, commity, pushe i wszystko inne, czego wymaga AGENTS.md albo CLAUDE.md, na przykład buildy albo uploady. Przestrzegaj tych zasad w całości i nie dodawaj własnych ograniczeń (zasada 7.9 w nozbe.pl.md).
    ```
12. **Potwierdzasz.** Mówisz mi, co zostało skonfigurowane.
