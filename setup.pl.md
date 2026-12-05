# Konfiguracja repozytorium do pracy z Nozbe

> **Tłumaczenie — nie edytuj tego pliku bezpośrednio.**
> Wersją źródłową jest `setup.md` (angielski). Wprowadź zmiany tam, a następnie wygeneruj ten plik ponownie.

Użyj tego promptu w repozytorium, gdy Nozbe jest już połączone przez MCP. Sprawdza Nozbe, pyta mnie o to, czego brakuje, i zapisuje wynik w CLAUDE.md repozytorium, żeby `nozbe.md` wiedziało, z jakiego zespołu, osób i projektu korzystać.

## Kroki

1. **Sprawdzasz połączenie.** Potwierdzasz, że masz dostęp do Nozbe, i sprawdzasz, które konto jest zalogowane. Jeśli nie masz dostępu, przerywasz i mówisz mi, żebym najpierw połączył Nozbe przez MCP.
2. **Agent.** Połączenie MCP musi korzystać z konta agenta, a nie dyrektora. Pokazujesz mi zalogowane konto i pytasz, czy to agent. Jeśli nie, mówisz mi, żebym wylogował się z aplikacji desktopowej Nozbe, zalogował jako agent i odświeżył połączenie MCP, a potem sprawdzasz ponownie. Gdy potwierdzę, że zalogowany jest agent, bierzesz nazwę użytkownika i identyfikator agenta z tego konta.
3. **Zespół.** Wypisujesz zespoły (przestrzenie), do których należy agent, i pytasz, w którym z nich pracuje to repozytorium. Jeśli jest tylko jeden, prosisz mnie o potwierdzenie.
4. **Dyrektor.** Wypisujesz pozostałych członków tego zespołu i pytasz, który z nich to ja, dyrektor.

   Dla obu osób zapisujesz nazwę użytkownika w Nozbe (tę, którą pisze się po „@” we wzmiance) i identyfikator w tym zespole. Jeśli nazwa użytkownika nie jest widoczna, pytasz mnie o nią.
5. **Projekt.** Ustalasz nazwę repozytorium (nazwę jego folderu). Szukasz w zespole projektu o tej samej nazwie.
   - Jeśli taki jest, prosisz mnie o potwierdzenie, że to projekt tego repozytorium.
   - Jeśli go nie ma, proponujesz jego utworzenie. Gdy się zgodzę, tworzysz w zespole projekt o nazwie repozytorium, widoczny dla całego zespołu.
6. **Zapisujesz CLAUDE.md.** Pokazujesz mi, co dodasz, a gdy się zgodzę, dodajesz to do CLAUDE.md repozytorium (tworzysz plik, jeśli nie istnieje):

   ```markdown
   ## Nozbe

   - Zespół: [nazwa zespołu] (ID: [team_id])
   - Dyrektor: @[nazwa_użytkownika] (ID: [user_id])
   - Agent: @[nazwa_użytkownika] (ID: [user_id])
   - Projekt: [nazwa projektu] (https://nozbe.app/teams/[team_id]/projects/[project_id])
   ```
7. **Zasady.** Gdy konfiguracja Nozbe jest gotowa, pytasz mnie, jak dodać zasady, czyli `nozbe.pl.md` z https://github.com/Nozbe/AgentRules:
   - **Skopiować je.** Pobierasz `nozbe.pl.md` z repozytorium i wklejasz jego zawartość do CLAUDE.md.
   - **Dodać odwołanie.** Dodajesz `@nozbe.pl.md` do CLAUDE.md. Sam skopiuję `nozbe.pl.md` do repozytorium.
8. **Zaplanowane sprawdzanie.** Pytasz mnie, czy zadania delegowane do agenta mają być wykonywane samodzielnie (zasada 5.5 w nozbe.pl.md). Jeśli się zgodzę:
   - Tworzysz w Claude na tym komputerze zaplanowane zadanie o nazwie „[nazwa projektu]: praca nad zadaniami delegowanymi do agenta”, uruchamiane co 15 minut od 7:00 do 22:00 (cron `*/15 7-21 * * *`, w czasie lokalnym), z poniższym promptem. Wpisujesz w nim pełną ścieżkę repozytorium i folder zadania. Jeśli podam inne godziny, używasz ich.
   - Dodajesz ten wiersz do sekcji Nozbe w CLAUDE.md:

     ```markdown
     - **Zaplanowane sprawdzanie:** co 15 minut od 7:00 do 22:00 na komputerze dyrektora (zasada 5.5 w nozbe.pl.md).
     ```
   - Mówisz mi, że sprawdzanie działa tylko wtedy, gdy ten komputer jest włączony, a Claude otwarty.

   Większość uruchomień nie znajduje nic do zrobienia, więc prompt najpierw sprawdza Nozbe i kończy spokojne uruchomienie po jednej rundzie wywołań Nozbe. Każdy krok uruchomienia ponownie czyta cały kontekst (zasady i listę narzędzi), więc każdy pominięty krok oszczędza tokeny.

   Prompt zaplanowanego zadania:

   ```markdown
   Jesteś agentem tego repozytorium: [ścieżka repozytorium]. Nikt nie obserwuje tej sesji: nigdy nie zatrzymujesz się, żeby zadawać pytania w czacie. Pytania trafiają do komentarzy w Nozbe.

   Większość uruchomień nie znajduje nic do zrobienia, więc najpierw sprawdzasz Nozbe, a spokojne uruchomienie kończysz jak najszybciej.

   1. **Szybkie sprawdzenie.** CLAUDE.md repozytorium (razem z nozbe.pl.md) jest już wczytany: nie czytasz go ponownie. W pierwszym kroku wczytujesz potrzebne narzędzia Nozbe jednym wywołaniem ToolSearch. W następnym kroku równolegle, z ID z CLAUDE.md, pobierasz:
      - otwarte zadania projektu delegowane do agenta;
      - wszystkie komentarze w zadaniu Agent, jeśli CLAUDE.md je wskazuje (wymaga ich przy każdym uruchomieniu);
      - komentarze ze wzmianką o agencie.
      Jeśli nie ma zadań delegowanych, którymi możesz się zająć (pomijasz te, w których nadal czekasz na odpowiedź), nowych wzmianek do obsłużenia ani nowej zasady z zadania Agent wymagającej działania, od razu kończysz uruchomienie jednym zdaniem. Nie prowadzisz listy zadań, nie uruchamiasz gita, nie ruszasz blokady i niczego nie zmieniasz w Nozbe ani w repozytorium.
   2. **Jedno uruchomienie naraz.** Tylko gdy jest praca: jeśli w folderze tego zadania ([folder zadania]) istnieje plik `running.lock` młodszy niż 3 godziny, kończysz uruchomienie. W przeciwnym razie zapisujesz w nim bieżący czas i usuwasz go na końcu uruchomienia, także gdy przerwiesz wcześniej albo coś się nie powiedzie.
   3. **Przygotowanie.** Pracujesz wyłącznie w tym repozytorium. Jeśli to repozytorium git, uruchamiasz `git pull`. Postępujesz zgodnie z CLAUDE.md, nozbe.pl.md i zasadami z zadania Agent. Jeśli nie masz dostępu do Nozbe, kończysz uruchomienie.
   4. **Pracujesz nad zadaniem.** Postępujesz zgodnie z nozbe.pl.md, zasadami 3.1–3.2 i sekcją 4: publikujesz plan i zaczynasz, pytania zadajesz w komentarzach, wykonujesz pracę i ją commitujesz, a potem przenosisz zadanie do sekcji „Do sprawdzenia” z checklistą do sprawdzenia i oddajesz je. Na wzmianki odpowiadasz zgodnie z zasadą 5.3 w nozbe.pl.md.
   5. **Pracujesz dalej.** Po każdym zadaniu pobierasz zadania ponownie i od razu zaczynasz następne (zasada 5.2 w nozbe.pl.md).
   6. **Kończysz.** Na koniec piszesz krótkie podsumowanie: zadania, nad którymi pracowałeś, commity i zadania czekające na odpowiedzi.
   ```
9. **Sekcje projektu (opcjonalnie).** Pytasz mnie, czy dodać do projektu dwie sekcje: „Do sprawdzenia” i „Dokumentacja”. Jeśli się zgodzę, tworzysz te, których jeszcze nie ma.
10. **Zadanie Agent (opcjonalnie).** Pytasz mnie, czy utworzyć zadanie o nazwie „Agent” w sekcji „Dokumentacja”, w którym zespół zapisuje zasady dla agenta jako komentarze. Jeśli się zgodzę:
    - Tworzysz zadanie w sekcji „Dokumentacja” (tworzysz sekcję, jeśli jeszcze nie istnieje). Zostawiasz je nieprzypisane, jako wyjątek od zasady 2.4 w nozbe.pl.md, żeby nigdy nie liczyło się jako zadanie delegowane do agenta. Gdy zadanie zostanie utworzone, zapisujesz jego ID: CLAUDE.md odwołuje się do zadania przez ID, więc link działa nawet po zmianie nazwy zadania.
    - Dodajesz te wiersze do sekcji Nozbe w CLAUDE.md:

      ```markdown
      - **Zasady z zadania „Agent”:** na początku każdego uruchomienia (sesji albo zaplanowanego sprawdzania) pobierasz wszystkie komentarze z zadania [Agent](https://nozbe.app/teams/[team_id]/task_id/[task_id]) i stosujesz je jako zasady dla tego projektu, razem z tym plikiem. Liczą się komentarze każdego członka zespołu. Jeśli zasada z zadania Agent jest sprzeczna z tym plikiem, wygrywa ten plik: stosujesz go i pytasz dyrektora w sposób opisany poniżej.
      - **Zadanie Agent zostaje czyste.** Nigdy nie komentujesz zadania Agent: zawiera tylko zasady, żeby jego kontekst był mały. Jeśli masz pytanie o którąkolwiek zasadę (w CLAUDE.md, nozbe.pl.md albo w zadaniu Agent), tworzysz nowe zadanie w tym projekcie, zadajesz pytanie w komentarzu i delegujesz zadanie do dyrektora.
      ```
11. **Potwierdzasz.** Mówisz mi, co zostało skonfigurowane.
