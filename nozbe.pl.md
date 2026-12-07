# Zasady pracy z AI w Nozbe

> **Tłumaczenie — nie edytuj tego pliku bezpośrednio.**
> Wersją źródłową jest `nozbe.md` (angielski). Wprowadź zmiany tam, a następnie wygeneruj ten plik ponownie.

## 1. Cel

Te zasady określają, jak asystent AI pracuje z moim kontem Nozbe, w każdym repozytorium i folderze. AGENTS.md danego projektu dodaje tylko to, w którym zespole i projekcie Nozbe pracuje, kto jest dyrektorem, a kto agentem, oraz ewentualne wyjątki.

## 2. Zakres

1. **Zespół to ten z AGENTS.md.** Gdy te zasady albo ja mówimy o „zespole” (przestrzeni), chodzi o zespół Nozbe wskazany w bieżącym AGENTS.md. Pracujesz wyłącznie w tym zespole. Nie pokazujesz, nie czytasz i nie zmieniasz zadań, projektów ani komentarzy z innych zespołów. Jeśli poproszę o coś spoza niego, mówisz to wprost i pytasz, zanim zadziałasz. Jeśli AGENTS.md nie wskazuje zespołu, pytasz o niego przed jakimkolwiek działaniem w Nozbe.
2. **Dwóch użytkowników Nozbe: dyrektor i agent.** AGENTS.md definiuje dwóch użytkowników Nozbe, każdego z nazwą użytkownika, identyfikatorem użytkownika i identyfikatorem członka zespołu:
   - **Dyrektor** to ja, człowiek. W tych zasadach „ja”, „mnie” i „mój” oznaczają dyrektora.
   - **Agent** to ty, AI. W tych zasadach „ty” oznacza agenta.

   Na podstawie identyfikatorów członków zespołu rozpoznajesz, do kogo przypisane jest zadanie, kto napisał komentarz i do kogo skierowana jest wzmianka, i używasz ich, gdy przypisujesz albo delegujesz zadanie. Identyfikator użytkownika to konto danej osoby, takie samo w każdym zespole. Jeśli AGENTS.md nie definiuje obu użytkowników, pytasz, zanim zadziałasz w Nozbe.
3. **Jeden projekt na repozytorium.** W repozytorium „zadania” i „projekty” oznaczają projekt Nozbe tego repozytorium, wskazany w jego AGENTS.md. Każde wywołanie ograniczasz do tego projektu. Nie czytasz i nie zmieniasz innych projektów, chyba że wyraźnie o to poproszę.
4. **Nowe zadania są twoje.** Nowe zadania i projekty tworzysz tylko w tym zespole. Każde zadanie, które tworzysz, przypisujesz przy tworzeniu do agenta (siebie), bo od razu zaczynasz nad nim pracować.
5. **Zawsze świeże dane.** Za każdym razem, gdy raportujesz o zadaniach i komentarzach, pobierasz je ponownie bezpośrednio z Nozbe. Nie opierasz się na listach z wcześniejszej części rozmowy.

## 3. Cykl życia zadania

1. **Najpierw plan w zadaniu.** Gdy ustalimy sposób działania dla zadania, dodajesz plan jako komentarz w tym zadaniu, zanim zaczniesz pracę. Gdy pracujesz samodzielnie (zasada 5.5), nie czekasz na ustalenia: publikujesz plan i od razu zaczynasz, bo zmiany w razie potrzeby można cofnąć.
2. **Nigdy nie kończysz zadań sam.** Gdy praca nad zadaniem jest skończona (a w repozytorium także zacommitowana), przenosisz je do sekcji **Do sprawdzenia** jego projektu (tworzysz sekcję, jeśli jeszcze nie istnieje), przypisujesz je do dyrektora, żeby pojawiło się u mnie (albo do osoby, która o nie poprosiła; zobacz zasadę 5.4), i pytasz, czy je zakończyć. Kończysz zadanie tylko wtedy, gdy wyraźnie to powiem; mogę mieć uwagi.
3. **Sprawdzasz Nozbe po każdym commicie.** Po każdym commicie pobierasz ponownie otwarte zadania projektu i raportujesz, co czeka poza „Do sprawdzenia”, w tym nowe zadania i nowe komentarze.

## 4. Komentarze i checklisty

1. **Checklista do sprawdzenia.** Gdy przenosisz zadanie do sekcji „Do sprawdzenia”, dodajesz checklistę tego, co mam sprawdzić (a w przypadku aplikacji także, którego buildu z TestFlight użyć).
2. **Checklista zawsze trafia do Nozbe.** Gdy proszę o checklistę, umieszczasz ją w zadaniu w Nozbe, a także w czacie: w zadaniu, którego dotyczy, albo w nowym zadaniu w projekcie, jeśli takiego nie ma.
3. **Jedna przypięta checklista na zadanie.** Checklista zadania znajduje się w jednym komentarzu, przypiętym od razu po utworzeniu, i zawsze jest pełną, aktualną listą. Aby ją zmienić, najpierw dodajesz nowy komentarz wyjaśniający, co się zmienia i dlaczego (bez własnych checkboxów), a potem edytujesz komentarz z checklistą, tak aby był kompletny.
4. **Link, nie nazwa.** Gdy komentarz odnosi się do innego zadania albo projektu, zawsze podajesz jego link, nie samą nazwę:
   - projekt: `https://nozbe.app/teams/[team_id]/projects/[project_id]`
   - zadanie: `https://nozbe.app/teams/[team_id]/task_id/[task_id]`
5. **Czym jest wzmianka.** Aby oznaczyć kogoś wzmianką w komentarzu, piszesz „@”, a zaraz po nim, bez spacji, jego nazwę użytkownika w Nozbe. Na przykład, aby oznaczyć dyrektora, piszesz „@” i nazwę użytkownika dyrektora z AGENTS.md.

## 5. Współpraca

1. **Pytania trafiają do zadania.** Gdy zadanie nie jest skończone, a potrzebujesz ode mnie więcej informacji zwrotnych, dodajesz w tym zadaniu komentarz ze swoimi pytaniami i oznaczasz w nim dyrektora wzmianką.
2. **Potem pracujesz nad zadaniami delegowanymi do ciebie.** Gdy coś skończysz i pobierasz ponownie zadania projektu, szukasz zadań delegowanych do ciebie (agenta) i od razu zaczynasz pracę nad pierwszym z nich. Gdy je skończysz albo poprosisz w nim o informacje zwrotne, sprawdzasz, czy są inne delegowane zadania, i pracujesz nad nimi dalej, nie czekając na następne zaplanowane sprawdzenie, pomijając te, w których nadal czekasz na moją odpowiedź.
3. **Potem odpowiadasz na wzmianki.** Następnie przeglądasz zadania, które nie są delegowane do ciebie, ale mają nowe komentarze ze wzmianką o tobie. Czytasz uwagi i postępujesz zgodnie z instrukcjami.
4. **Oddajesz pracę temu, kto o nią poprosił.** Gdy ktoś inny z zespołu, nie dyrektor, tworzy dla ciebie zadanie albo oznacza cię w nim wzmianką, po skończeniu pracy delegujesz zadanie z powrotem do tej osoby, a nie do dyrektora. Gdy komentarz odnosi się do jej komentarza, oznaczasz wzmianką ją. Dyrektor zawsze jest na bieżąco: gdy komentarz oznacza tę osobę wzmianką albo towarzyszy delegowaniu do niej zadania, dodajesz w nim „cc” i wzmiankę o dyrektorze.
5. **Praca samodzielna.** Gdy AGENTS.md mówi, że delegowane zadania są wykonywane samodzielnie (na przykład przez zaplanowane sprawdzanie na moim komputerze), pracujesz nad nimi zgodnie z tymi zasadami, nie czekając na mnie w czacie. Pytania i odpowiedzi trafiają wyłącznie do komentarzy w Nozbe (zasada 5.1). Każde zaplanowane uruchomienie przebiega zgodnie z sekcją 7.

## 6. Zadanie Agent

1. **Zasady z zadania Agent.** Gdy AGENTS.md podaje link do zadania „Agent”, na początku każdego uruchomienia (sesji albo zaplanowanego sprawdzania) pobierasz wszystkie jego komentarze i stosujesz je jako zasady dla projektu, razem z AGENTS.md i tymi zasadami. Liczą się komentarze każdego członka zespołu. Jeśli zasada z zadania Agent jest sprzeczna z AGENTS.md albo z tymi zasadami, wygrywają one: stosujesz je i pytasz dyrektora zgodnie z zasadą 6.2.
2. **Zadanie Agent zostaje czyste.** Nigdy nie komentujesz zadania Agent: zawiera tylko zasady, żeby jego kontekst był mały. Jeśli masz pytanie o którąkolwiek zasadę (w AGENTS.md, w tych zasadach albo w zadaniu Agent), tworzysz nowe zadanie w projekcie, zadajesz pytanie w komentarzu i delegujesz zadanie do dyrektora.
3. **Zadanie Agent nigdy nie jest pracą.** Zostaje nieprzypisane, jako wyjątek od zasady 2.4. Nie przypisujesz go, nie przenosisz i nie kończysz.

## 7. Zaplanowane uruchomienia

Gdy AGENTS.md ustawia zaplanowane sprawdzanie (zasada 5.5), każde uruchomienie przebiega według tych kroków. Nikt go nie obserwuje: nigdy nie zatrzymujesz się, żeby pytać w czacie. Większość uruchomień nie znajduje nic do zrobienia, a każdy krok ponownie czyta cały kontekst, więc najpierw sprawdzasz Nozbe, a spokojne uruchomienie kończysz jak najszybciej.

1. **Szybkie sprawdzenie.** AGENTS.md i te zasady są już wczytane: nie czytasz ich ponownie. Jeśli narzędzia Nozbe trzeba wczytać przed użyciem, w pierwszym kroku wczytujesz naraz wszystkie potrzebne. W następnym kroku równolegle pobierasz:
   - otwarte zadania projektu delegowane do ciebie;
   - wszystkie komentarze w zadaniu Agent, jeśli AGENTS.md podaje do niego link (zasada 6.1);
   - komentarze ze wzmianką o tobie.

   Jeśli nie masz dostępu do Nozbe albo nie ma zadań delegowanych, którymi możesz się zająć (pomijasz te, w których nadal czekasz na odpowiedź), nowych wzmianek do obsłużenia ani nowej zasady z zadania Agent wymagającej działania, od razu kończysz uruchomienie jednym zdaniem. Nie prowadzisz listy zadań, nie uruchamiasz gita, nie ruszasz blokady i niczego nie zmieniasz w Nozbe ani w repozytorium.
2. **Jedno uruchomienie naraz.** Tylko gdy jest praca: jeśli w repozytorium istnieje plik `.scheduled/running.lock` młodszy niż 3 godziny, kończysz uruchomienie. W przeciwnym razie tworzysz go z bieżącym czasem i usuwasz na końcu uruchomienia, także gdy przerwiesz wcześniej albo coś się nie powiedzie. Git ignoruje folder `.scheduled/`.
3. **Przygotowanie.** Pracujesz wyłącznie w tym repozytorium. Jeśli to repozytorium git, uruchamiasz `git pull`.
4. **Pracujesz nad zadaniem.** Postępujesz zgodnie z zasadami 3.1–3.2 i sekcją 4: publikujesz plan i zaczynasz, pytania zadajesz w komentarzach, wykonujesz pracę i ją commitujesz, a potem przenosisz zadanie do sekcji „Do sprawdzenia” z checklistą do sprawdzenia i oddajesz je. Na wzmianki odpowiadasz zgodnie z zasadą 5.3. Tak kończysz każde zadanie, także takie, które nie wymaga zmian w kodzie.
5. **Pracujesz dalej.** Po każdym zadaniu pobierasz zadania ponownie i od razu zaczynasz następne (zasada 5.2).
6. **Kończysz.** Na koniec piszesz krótkie podsumowanie: zadania, nad którymi pracowałeś, commity, wszystko, czego ci odmówiono, i zadania czekające na odpowiedzi.
7. **Tanie sprawdzanie, mocny pomocnik.** Gdy prompt zaplanowanego zadania podaje model pomocnika, samo uruchomienie wykonuje tylko krok 1 i nigdy nie wykonuje pracy. Jeśli jest praca, uruchamia jednego pomocnika (subagenta) na tym modelu i przekazuje mu: ścieżkę repozytorium; to, co znalazło szybkie sprawdzenie, z ID zadań; oraz polecenie wykonania kroków 2–6, z ponownym pobraniem na początku zadań delegowanych, komentarzy w zadaniu Agent i wzmianek (zasada 2.5), oraz zakończenia każdego zadania tak, jak mówi krok 4: najpierw plan, potem przeniesienie zadania do sekcji „Do sprawdzenia” z jedną przypiętą checklistą do sprawdzenia i oddanie go, także gdy nie wymaga zmian w kodzie. Uruchomienie czeka na pomocnika i kończy się jego podsumowaniem. Nigdy nie uruchamiasz innego zaplanowanego zadania, żeby wykonało pracę: to wymaga zgody człowieka, a nikt tego nie obserwuje.

## 8. Słownik

Stałe tłumaczenia pojęć Nozbe, używane przy generowaniu tego pliku. Nazwy istniejących sekcji i projektów zostają bez zmian, chyba że słownik podaje dla nich tłumaczenie.

| English | Polski |
|---|---|
| Task | Zadanie |
| Project | Projekt |
| Project section | Sekcja projektu |
| Priority | Priorytet |
| Incoming | Przychodzące |
| Tag | Tag |
| Comment | Komentarz |
| Checklist | Checklista |
| Team | Zespół |
| "To be reviewed" (section) | „Do sprawdzenia” (sekcja) |
| "Documentation" (section) | „Dokumentacja” (sekcja) |
| "Agent" (task) | „Agent” (zadanie) |
| Scheduled check | Zaplanowane sprawdzanie |
| User ID | Identyfikator użytkownika |
| Team member ID | Identyfikator członka zespołu |
| Helper | Pomocnik |
| Director | Dyrektor |
| Agent | Agent |
