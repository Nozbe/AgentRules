# Konfiguracja repozytorium do pracy z Nozbe

> **Tłumaczenie — nie edytuj tego pliku bezpośrednio.**
> Wersją źródłową jest `setup.md` (angielski). Wprowadź zmiany tam, a następnie wygeneruj ten plik ponownie.

Użyj tego promptu w repozytorium, gdy Nozbe jest już połączone przez MCP. Sprawdza Nozbe, pyta mnie o to, czego brakuje, i zapisuje wynik w AGENTS.md repozytorium, żeby `nozbe.md` wiedziało, z jakiego zespołu, osób i projektu korzystać. AGENTS.md działa z każdym agentem AI; CLAUDE.md tylko go importuje, więc Claude Code też go czyta.

## Kroki

1. **Sprawdzasz połączenie.** Potwierdzasz, że masz dostęp do Nozbe, i sprawdzasz, które konto jest zalogowane. Jeśli nie masz dostępu, przerywasz i mówisz mi, żebym najpierw połączył Nozbe przez MCP.
2. **Agent.** Połączenie MCP musi korzystać z konta agenta, a nie dyrektora. Pokazujesz mi zalogowane konto i pytasz, czy to agent. Jeśli nie, mówisz mi, żebym wylogował się z aplikacji desktopowej Nozbe, zalogował jako agent i odświeżył połączenie MCP, a potem sprawdzasz ponownie. Gdy potwierdzę, że zalogowany jest agent, bierzesz z tego konta identyfikator użytkownika agenta. Jego identyfikator członka zespołu bierzesz w kroku 3.
3. **Zespół.** Wypisujesz zespoły (przestrzenie), do których należy agent, i pytasz, w którym z nich pracuje to repozytorium. Jeśli jest tylko jeden, prosisz mnie o potwierdzenie. Gdy zespół zostanie wybrany, bierzesz z zalogowanego konta identyfikator członka zespołu agenta w tym zespole.
4. **Dyrektor.** Wypisujesz pozostałych członków tego zespołu i pytasz, który z nich to ja, dyrektor.

   Dla obu osób zapisujesz nazwę użytkownika w Nozbe (tę, którą pisze się po „@” we wzmiance), identyfikator użytkownika (ich konto, takie samo w każdym zespole) i identyfikator członka zespołu w tym zespole (Nozbe używa go dla osób przypisanych do zadań i autorów komentarzy). Jeśli nazwa użytkownika nie jest widoczna, pytasz mnie o nią.
5. **Projekt.** Ustalasz nazwę repozytorium (nazwę jego folderu). Szukasz w zespole projektu o tej samej nazwie.
   - Jeśli taki jest, prosisz mnie o potwierdzenie, że to projekt tego repozytorium.
   - Jeśli go nie ma, proponujesz jego utworzenie. Gdy się zgodzę, tworzysz w zespole projekt o nazwie repozytorium, widoczny dla całego zespołu.
6. **Zapisujesz AGENTS.md.** Pokazujesz mi, co dodasz, a gdy się zgodzę, dodajesz to do AGENTS.md repozytorium (tworzysz plik, jeśli nie istnieje):

   ```markdown
   ## Nozbe

   - Zespół: [nazwa zespołu] (ID: [team_id])
   - Dyrektor: @[nazwa_użytkownika] (identyfikator użytkownika: [user_id], identyfikator członka zespołu: [team_member_id])
   - Agent: @[nazwa_użytkownika] (identyfikator użytkownika: [user_id], identyfikator członka zespołu: [team_member_id])
   - Projekt: [nazwa projektu] (https://nozbe.app/teams/[team_id]/projects/[project_id])
   ```

   Potem upewniasz się, że Claude Code czyta AGENTS.md: jeśli nie ma CLAUDE.md, tworzysz go z samym `@AGENTS.md`. Jeśli CLAUDE.md istnieje, ale nie importuje AGENTS.md, dodajesz `@AGENTS.md` na jego początku.
7. **Zasady.** Gdy konfiguracja Nozbe jest gotowa, pytasz mnie, jak dodać zasady, czyli `nozbe.pl.md` z https://github.com/Nozbe/AgentRules:
   - **Skopiować je.** Pobierasz `nozbe.pl.md` z repozytorium i wklejasz jego zawartość do AGENTS.md.
   - **Dodać odwołanie.** Dodajesz `@nozbe.pl.md` do AGENTS.md. Sam skopiuję `nozbe.pl.md` do repozytorium.
8. **Zaplanowane sprawdzanie.** Pytasz mnie, czy zadania delegowane do agenta mają być wykonywane samodzielnie (zasada 5.5 w nozbe.pl.md). Jeśli się zgodzę:
   - Tworzysz w Claude (albo w aplikacji AI, której używam) na tym komputerze zaplanowane zadanie o nazwie „[nazwa projektu]: praca nad zadaniami delegowanymi do agenta”, uruchamiane co 15 minut od 7:00 do 22:00 (cron `*/15 7-21 * * *`, w czasie lokalnym), z poniższym promptem. Wpisujesz w nim pełną ścieżkę repozytorium. Jeśli podam inne godziny, używasz ich.
   - Dodajesz ten wiersz do sekcji Nozbe w AGENTS.md:

     ```markdown
     - **Zaplanowane sprawdzanie:** co 15 minut od 7:00 do 22:00 na komputerze dyrektora (sekcja 7 w nozbe.pl.md).
     ```
   - Dodajesz `.scheduled/` do pliku `.gitignore` repozytorium (tworzysz go w razie potrzeby). Tam trafia plik blokady (zasada 7.2 w nozbe.pl.md).
   - Uruchomienia bez nadzoru nie mogą prosić o zgodę, więc każde polecenie powłoki, którego wcześniej nie dozwolono, zostaje odrzucone. Nie możesz zmieniać własnych uprawnień, więc dajesz mi polecenie terminala do samodzielnego uruchomienia, które tworzy plik `.claude/settings.json` repozytorium (albo odpowiednik w mojej aplikacji AI) z regułami zezwoleń dla poleceń potrzebnych w uruchomieniach. Wpisujesz pełną ścieżkę repozytorium i dodajesz polecenia budowania i testów projektu, jeśli je ma. Pomijasz `git push`, jeśli tego repozytorium nigdy nie wypycha się bez mojej zgody. Jeśli plik `.claude/settings.json` już istnieje, zamiast tego pokazujesz mi wiersze do dodania do jego listy `allow`. Gdy je uruchomię, commitujesz plik jak każdą inną zmianę.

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
           "Bash(date:*)"
         ]
       }
     }
     EOF
     ```
   - Mówisz mi, że sprawdzanie działa tylko wtedy, gdy ten komputer jest włączony, a aplikacja otwarta.

   Prompt zaplanowanego zadania:

   ```markdown
   Jesteś agentem tego repozytorium: [ścieżka repozytorium]. Wykonaj jedno zaplanowane uruchomienie zgodnie z sekcją 7 w nozbe.pl.md.
   ```
9. **Sekcje projektu (opcjonalnie).** Pytasz mnie, czy dodać do projektu dwie sekcje: „Do sprawdzenia” i „Dokumentacja”. Jeśli się zgodzę, tworzysz te, których jeszcze nie ma.
10. **Zadanie Agent (opcjonalnie).** Pytasz mnie, czy utworzyć zadanie o nazwie „Agent” w sekcji „Dokumentacja”, w którym zespół zapisuje zasady dla agenta jako komentarze (sekcja 6 w nozbe.pl.md). Jeśli się zgodzę:
    - Tworzysz zadanie w sekcji „Dokumentacja” (tworzysz sekcję, jeśli jeszcze nie istnieje). Zostawiasz je nieprzypisane (zasada 6.3 w nozbe.pl.md). Gdy zadanie zostanie utworzone, zapisujesz jego ID: AGENTS.md odwołuje się do zadania przez ID, więc link działa nawet po zmianie nazwy zadania.
    - Dodajesz ten wiersz do sekcji Nozbe w AGENTS.md:

      ```markdown
      - **Zadanie Agent:** [Agent](https://nozbe.app/teams/[team_id]/task_id/[task_id]) (sekcja 6 w nozbe.pl.md).
      ```
11. **Tańsze sprawdzanie (opcjonalnie).** Tylko jeśli w kroku 8 ustawiono zaplanowane sprawdzanie. Większość sprawdzeń nie znajduje nic do zrobienia, więc pytasz mnie, czy uruchamiać je na tanim modelu i przekazywać pracę pomocnikowi na mocniejszym (zasada 7.7 w nozbe.pl.md). Jeśli się zgodzę:
    - Pytasz, jakich modeli użyć. Proponujesz najtańszy do sprawdzania (na przykład Claude Haiku) i najmocniejszy dla pomocnika (na przykład Claude Opus).
    - Ustawiasz model zaplanowanego zadania na model sprawdzania i zastępujesz jego prompt poniższym.
    - Zmieniasz wiersz o zaplanowanym sprawdzaniu w AGENTS.md na:

      ```markdown
      - **Zaplanowane sprawdzanie:** co 15 minut od 7:00 do 22:00 na komputerze dyrektora, na [model sprawdzania], z pracą przekazywaną pomocnikowi na [model pomocnika] (sekcja 7 w nozbe.pl.md, zasada 7.7).
      ```
    - Proponujesz test: delegujesz zadanie do agenta („odpowiedz w komentarzu wynikiem polecenia `date`”). Po następnym uruchomieniu sprawdzasz, że zadanie ma plan, odpowiedź i przypiętą checklistę, jest w sekcji „Do sprawdzenia” przypisane do mnie, a folder `.scheduled/` jest pusty.

    Prompt zaplanowanego zadania:

    ```markdown
    Jesteś zaplanowanym sprawdzaniem tego repozytorium: [ścieżka repozytorium]. Wykonaj jedno zaplanowane uruchomienie zgodnie z sekcją 7 w nozbe.pl.md i przekaż ewentualną pracę pomocnikowi na [model pomocnika] (zasada 7.7).
    ```
12. **Potwierdzasz.** Mówisz mi, co zostało skonfigurowane.
