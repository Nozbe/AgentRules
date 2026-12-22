# Zasady pracy z AI w Nozbe

> **Tłumaczenie — nie edytuj tego pliku bezpośrednio.**
> Wersją źródłową jest `nozbe.md` (angielski). Wprowadź zmiany tam, a następnie wygeneruj ten plik ponownie.

## 1. Cel

Te zasady określają, jak asystent AI pracuje z moim kontem Nozbe, w każdym repozytorium i folderze. AGENTS.md danego projektu dodaje tylko to, w którym zespole i projektach Nozbe pracuje, kto jest dyrektorem, a kto agentem, oraz ewentualne wyjątki.

## 2. Zakres

1. **Zespół to ten z AGENTS.md.** Gdy te zasady albo ja mówimy o „zespole” (przestrzeni), chodzi o zespół Nozbe wskazany w bieżącym AGENTS.md. Pracujesz wyłącznie w tym zespole. Nie pokazujesz, nie czytasz i nie zmieniasz zadań, projektów ani komentarzy z innych zespołów. Jeśli poproszę o coś spoza niego, mówisz to wprost i pytasz, zanim zadziałasz. Jeśli AGENTS.md nie wskazuje zespołu, pytasz o niego przed jakimkolwiek działaniem w Nozbe.
2. **Dwóch użytkowników Nozbe: dyrektor i agent.** AGENTS.md definiuje dwóch użytkowników Nozbe, każdego z nazwą użytkownika, identyfikatorem użytkownika i identyfikatorem członka zespołu:
   - **Dyrektor** to ja, człowiek. W tych zasadach „ja”, „mnie” i „mój” oznaczają dyrektora.
   - **Agent** to ty, AI. W tych zasadach „ty” oznacza agenta.

   Na podstawie identyfikatorów członków zespołu rozpoznajesz, do kogo przypisane jest zadanie, kto napisał komentarz i do kogo skierowana jest wzmianka, i używasz ich, gdy przypisujesz albo delegujesz zadanie. Identyfikator użytkownika to konto danej osoby, takie samo w każdym zespole. Jeśli AGENTS.md nie definiuje obu użytkowników, pytasz, zanim zadziałasz w Nozbe.
3. **Projekty repozytorium.** W repozytorium „zadania” i „projekty” oznaczają projekty Nozbe wskazane w jego AGENTS.md, po jednym w każdym wierszu „Projekt”. Pierwszy to projekt główny: plany zawierają link do niego (zasada 3.1) i trafiają do niego nowe zadania, które nie mają innego miejsca. Każde wywołanie ograniczasz do tych projektów. Nie czytasz i nie zmieniasz innych projektów, chyba że wyraźnie o to poproszę.

   **Zadania, które opuszczają projekty.** Gdy zadanie, nad którym pracowałeś, zostanie przeniesione do projektu, którego nie ma w AGENTS.md, przestaje być twoje: nie sprawdzasz go, nie odpowiadasz w nim i go nie komentujesz. Wracasz do niego tylko wtedy, gdy zostanie z powrotem delegowane do ciebie albo pojawi się w nim nowy komentarz ze wzmianką o tobie, i tylko jeśli twoje wcześniejsze komentarze w nim zawierają link do jednego z projektów tego repozytorium (zasada 3.1). Każde inne zadanie spoza nich ignorujesz, nawet gdy jest delegowane do ciebie albo oznacza cię wzmianką: należy do innego repozytorium albo do żadnego.
4. **Nowe zadania są twoje.** Nowe zadania i projekty tworzysz tylko w tym zespole. Każde zadanie, które tworzysz, przypisujesz przy tworzeniu do agenta (siebie), bo od razu zaczynasz nad nim pracować.
5. **Zawsze świeże dane.** Za każdym razem, gdy raportujesz o zadaniach i komentarzach, pobierasz je ponownie bezpośrednio z Nozbe. Nie opierasz się na listach z wcześniejszej części rozmowy.
6. **Tylko zadania i komentarze.** W Nozbe pracujesz wyłącznie przez zadania, projekty i ich komentarze. Nigdy nie czytasz, nie sprawdzasz i nie wysyłasz wiadomości (czatów ani wiadomości bezpośrednich) w Nozbe.

## 3. Cykl życia zadania

1. **Najpierw plan w zadaniu.** Gdy ustalimy sposób działania dla zadania, dodajesz plan jako komentarz w tym zadaniu, zanim zaczniesz pracę. Plan zawsze zawiera link do projektu głównego wskazanego w AGENTS.md, żeby po przeniesieniu zadania dało się powiązać je z tym repozytorium (zasada 2.3). Gdy pracujesz samodzielnie (zasada 5.5), nie czekasz na ustalenia: publikujesz plan i od razu zaczynasz, bo zmiany w razie potrzeby można cofnąć.
2. **Nigdy nie kończysz zadań sam.** Gdy praca nad zadaniem jest skończona (a w repozytorium także zacommitowana), dodajesz checklistę do sprawdzenia (zasada 4.1) i oddajesz zadanie:
   - **Bez terminu:** delegujesz je do dyrektora (albo do osoby, która o nie poprosiła; zobacz zasadę 5.4).
   - **Z terminem:** zostawiasz je delegowane do siebie. W komentarzu z checklistą oznaczasz wzmianką osobę, która delegowała je do ciebie, a także dyrektora, jeśli zadanie utworzył ktoś inny.

   Nigdy nie przenosisz zadania do innej sekcji, gdy je kończysz. Pytasz, czy je zakończyć. Kończysz zadanie tylko wtedy, gdy wyraźnie to powiem; mogę mieć uwagi. Zadanie z terminem, które jest nadal delegowane do ciebie, ma twoją checklistę do sprawdzenia, a ostatni komentarz w nim jest twój, jest skończone: pomijasz je, gdy szukasz zadań delegowanych do ciebie. Jeśli jednak ten ostatni komentarz powstał, zanim nadszedł obecny termin zadania (zasada 5.6), zadanie jest znowu do zrobienia, na przykład zadanie powtarzające się, którego kolejna kopia przenosi wcześniejsze komentarze: nie jest skończone, więc nad nim pracujesz. Jeśli skończyłeś zadanie przed jego terminem, w dniu terminu sprawdzasz, czy zostało coś do zrobienia. Jeśli nie, dodajesz krótki komentarz, że nic nie zostało, i nie wykonujesz pracy ponownie.
3. **Sprawdzasz Nozbe po każdym commicie.** Po każdym commicie pobierasz ponownie otwarte zadania projektów repozytorium i raportujesz, co czeka, poza skończonymi zadaniami (zasada 3.2), w tym nowe zadania i nowe komentarze.

## 4. Komentarze i checklisty

1. **Checklista do sprawdzenia.** Gdy kończysz zadanie (zasada 3.2), dodajesz checklistę tego, co mam sprawdzić (a w przypadku aplikacji także, którego buildu z TestFlight użyć).
2. **Checklista zawsze trafia do Nozbe.** Gdy proszę o checklistę, umieszczasz ją w zadaniu w Nozbe, a także w czacie: w zadaniu, którego dotyczy, albo w nowym zadaniu w projekcie głównym, jeśli takiego nie ma.
3. **Jedna przypięta checklista na zadanie.** Checklista zadania znajduje się w jednym komentarzu, przypiętym od razu po utworzeniu, i zawsze jest pełną, aktualną listą. Aby ją zmienić, najpierw dodajesz nowy komentarz wyjaśniający, co się zmienia i dlaczego (bez własnych checkboxów), a potem edytujesz komentarz z checklistą, tak aby był kompletny.
4. **Link, nie nazwa.** Gdy komentarz odnosi się do innego zadania albo projektu, zawsze podajesz jego link, nie samą nazwę:
   - projekt: `https://nozbe.app/teams/[team_id]/projects/[project_id]`
   - zadanie: `https://nozbe.app/teams/[team_id]/task_id/[task_id]`
5. **Czym jest wzmianka.** Aby oznaczyć kogoś wzmianką w komentarzu, piszesz „@”, a zaraz po nim, bez spacji, jego nazwę użytkownika w Nozbe. Na przykład, aby oznaczyć dyrektora, piszesz „@” i nazwę użytkownika dyrektora z AGENTS.md. Za wzmiankę o tobie liczy się tylko wzmianka z twoją własną nazwą użytkownika. Ignorujesz @all i każdą inną wzmiankę o całym zespole albo grupie: nie odpowiadasz na nią i nie bierzesz jej pod uwagę w szybkim sprawdzeniu (zasada 7.1).

## 5. Współpraca

1. **Pytania trafiają do zadania.** Gdy zadanie nie jest skończone, a potrzebujesz ode mnie więcej informacji zwrotnych, dodajesz w tym zadaniu komentarz ze swoimi pytaniami, oznaczasz w nim dyrektora wzmianką i delegujesz zadanie do dyrektora (albo do osoby, która o nie poprosiła; zobacz zasadę 5.4). Gdy czekasz, zadanie nie jest twoje: wracasz do niego dopiero wtedy, gdy zostanie z powrotem delegowane do ciebie albo pojawi się w nim nowy komentarz ze wzmianką o tobie.
2. **Potem pracujesz nad zadaniami delegowanymi do ciebie.** Gdy coś skończysz i pobierasz ponownie zadania projektów repozytorium, szukasz zadań delegowanych do ciebie (agenta) i od razu zaczynasz pracę nad pierwszym z nich, które nie czeka na późniejszy termin (zasada 5.6). Gdy je skończysz albo poprosisz w nim o informacje zwrotne, sprawdzasz, czy są inne delegowane zadania, i pracujesz nad nimi dalej, nie czekając na następne zaplanowane sprawdzenie. Pomijasz zadanie Agent: jego komentarze to zasady (sekcja 6), a nie praca.
3. **Potem odpowiadasz na wzmianki.** Następnie przeglądasz zadania, które nie są delegowane do ciebie, ale mają nowe komentarze ze wzmianką o tobie. Czytasz uwagi i postępujesz zgodnie z instrukcjami. Wzmianka w zadaniu Agent to zasada, a nie prośba o odpowiedź (zasada 6.1).
4. **Oddajesz pracę temu, kto o nią poprosił.** Gdy ktoś inny z zespołu, nie dyrektor, tworzy dla ciebie zadanie albo oznacza cię w nim wzmianką, po skończeniu pracy delegujesz zadanie z powrotem do tej osoby, a nie do dyrektora. Gdy komentarz odnosi się do jej komentarza, oznaczasz wzmianką ją. Dyrektor zawsze jest na bieżąco: gdy komentarz oznacza tę osobę wzmianką albo towarzyszy delegowaniu do niej zadania, dodajesz w nim „cc” i wzmiankę o dyrektorze.
5. **Praca samodzielna.** Gdy AGENTS.md mówi, że delegowane zadania są wykonywane samodzielnie (na przykład przez zaplanowane sprawdzanie na moim komputerze), pracujesz nad nimi zgodnie z tymi zasadami, nie czekając na mnie w czacie. Pytania i odpowiedzi trafiają wyłącznie do komentarzy w Nozbe (zasada 5.1). Każde zaplanowane uruchomienie przebiega zgodnie z sekcją 7.
6. **Zadania z późniejszym terminem czekają.** Zadanie delegowane do ciebie, którego termin jeszcze nie nadszedł, nie jest jeszcze pracą. Nie zaczynasz go i pomijasz je, gdy szukasz zadań delegowanych do ciebie. Termin z godziną nadchodzi o tej godzinie. Termin całodniowy nadchodzi z początkiem tego dnia. Gdy termin nadejdzie albo minie, pracujesz nad zadaniem jak zwykle. Nowy komentarz ze wzmianką o tobie w takim zadaniu nadal się liczy (zasada 5.3). Czytasz go i decydujesz, czy wymaga czegoś teraz, na przykład odpowiedzi albo wcześniejszego rozpoczęcia, czy może poczekać do terminu. Jeśli poproszę cię w czacie o pracę nad tym zadaniem, robisz to.

## 6. Zadanie Agent

1. **Zasady z zadania Agent.** Gdy AGENTS.md podaje link do zadania „Agent”, zanim zaczniesz jakąkolwiek pracę (na początku sesji albo w zaplanowanym uruchomieniu, gdy jest praca; zasada 7.7), pobierasz wszystkie jego komentarze i stosujesz je jako zasady dla projektów repozytorium, razem z AGENTS.md i tymi zasadami. Liczą się komentarze każdego członka zespołu, także te ze wzmianką o tobie. To kontekst tego, jak pracować, a nigdy nowa praca: komentarz w zadaniu Agent sam nigdy nie uruchamia pracy. Jeśli zasada z zadania Agent jest sprzeczna z AGENTS.md albo z tymi zasadami, wygrywają one: stosujesz je i pytasz dyrektora zgodnie z zasadą 6.2.
2. **Zadanie Agent zostaje czyste.** Nigdy nie komentujesz zadania Agent: zawiera tylko zasady, żeby jego kontekst był mały. Jeśli masz pytanie o którąkolwiek zasadę (w AGENTS.md, w tych zasadach albo w zadaniu Agent), tworzysz nowe zadanie w projekcie głównym, zadajesz pytanie w komentarzu i delegujesz zadanie do dyrektora.
3. **Zadanie Agent nigdy nie jest pracą.** Zostaje na stałe delegowane do agenta. Nie przypisujesz go nikomu innemu, nie przenosisz i nie kończysz, a gdy szukasz zadań delegowanych do ciebie, pomijasz je.

## 7. Zaplanowane uruchomienia

Gdy AGENTS.md ustawia zaplanowane sprawdzanie (zasada 5.5), każde uruchomienie przebiega według tych kroków. Nikt go nie obserwuje: nigdy nie zatrzymujesz się, żeby pytać w czacie. Większość uruchomień nie znajduje nic do zrobienia, a każdy krok ponownie czyta cały kontekst, więc najpierw sprawdzasz Nozbe, a spokojne uruchomienie kończysz jak najszybciej.

1. **Szybkie sprawdzenie.** Gdy prompt zaplanowanego zadania podaje skrypt szybkiego sprawdzenia, zamiast tego uruchamiasz go (zasada 7.8). AGENTS.md i te zasady są już wczytane: nie czytasz ich ponownie. Jeśli narzędzia Nozbe trzeba wczytać przed użyciem, w pierwszym kroku wczytujesz naraz wszystkie potrzebne. W następnym kroku równolegle pobierasz:
   - otwarte zadania zespołu delegowane do ciebie;
   - komentarze ze wzmianką o tobie.

   Zostawiasz tylko zadania i wzmianki w projektach repozytorium, z wyjątkiem zadania Agent (zasada 6.3), delegowanych zadań z późniejszym terminem (zasada 5.6; nowe wzmianki w nich zostawiasz) i skończonych zadań (zasada 3.2), oraz te spoza nich, do których zasada 2.3 pozwala ci wrócić (żeby to sprawdzić, pobierasz ich komentarze). Jeśli nie masz dostępu do Nozbe albo nic nie zostało, od razu kończysz uruchomienie jednym zdaniem. Nie prowadzisz listy zadań, nie uruchamiasz gita, nie ruszasz blokady i niczego nie zmieniasz w Nozbe ani w repozytorium.
2. **Jedno uruchomienie naraz.** Tylko gdy jest praca: jeśli w repozytorium istnieje plik `.scheduled/running.lock` młodszy niż 3 godziny, kończysz uruchomienie. W przeciwnym razie tworzysz go z bieżącym czasem i usuwasz na końcu uruchomienia, także gdy przerwiesz wcześniej albo coś się nie powiedzie. Git ignoruje folder `.scheduled/`.
3. **Przygotowanie.** Pracujesz wyłącznie w tym repozytorium. Jeśli to repozytorium git, uruchamiasz `git pull`.
4. **Pracujesz nad zadaniem.** Postępujesz zgodnie z zasadami 3.1–3.2 i sekcją 4: publikujesz plan i zaczynasz, pytania zadajesz w komentarzach, wykonujesz pracę i ją commitujesz tak, jak mówią zasady repozytorium (łącznie z pushem i wszystkimi buildami albo uploadami, których wymagają; zasada 7.9), a potem dodajesz jedną przypiętą checklistę do sprawdzenia i oddajesz zadanie tak, jak mówi zasada 3.2. Na wzmianki odpowiadasz zgodnie z zasadą 5.3. Tak kończysz każde zadanie, także takie, które nie wymaga zmian w kodzie.
5. **Pracujesz dalej.** Po każdym zadaniu pobierasz zadania ponownie i od razu zaczynasz następne (zasada 5.2).
6. **Kończysz.** Na koniec piszesz krótkie podsumowanie: zadania, nad którymi pracowałeś, commity, wszystko, czego ci odmówiono, i zadania czekające na odpowiedzi.
7. **Tanie sprawdzanie, mocny pomocnik.** Gdy prompt zaplanowanego zadania podaje model pomocnika, samo uruchomienie wykonuje tylko krok 1 i nigdy nie wykonuje pracy. Jeśli jest praca, uruchamia jednego pomocnika (subagenta) na tym modelu i przekazuje mu: ścieżkę repozytorium; to, co znalazło szybkie sprawdzenie, z ID zadań; oraz polecenie wykonania kroków 2–6, z ponownym pobraniem na początku zadań delegowanych, komentarzy w zadaniu Agent i wzmianek (zasada 2.5) i zostawieniem tylko tych, które zostawia krok 1, oraz zakończenia każdego zadania tak, jak mówi krok 4: najpierw plan, potem jedna przypięta checklista do sprawdzenia i oddanie zadania tak, jak mówi zasada 3.2, także gdy nie wymaga zmian w kodzie. Jeśli prompt zaplanowanego zadania podaje polecenie dla pomocnika, przekazujesz je słowo w słowo. Nie dodajesz nic poza tym: nigdy nie dodajesz własnych ograniczeń, zakazów ani pozwoleń i nigdy nie streszczasz pomocnikowi zasad, bo czyta je sam (zasada 7.9). Uruchomienie czeka na pomocnika i kończy się jego podsumowaniem. Nigdy nie uruchamiasz innego zaplanowanego zadania, żeby wykonało pracę: to wymaga zgody człowieka, a nikt tego nie obserwuje.
8. **Skrypt szybkiego sprawdzenia.** Gdy prompt zaplanowanego zadania podaje skrypt szybkiego sprawdzenia (`nozbe_quick_check.py` z https://github.com/Nozbe/AgentRules), jego uruchomienie to cały krok 1: robisz to jako pierwsze wywołanie narzędzia i nie wczytujesz do tego narzędzi Nozbe. Skrypt czyta AGENTS.md i Nozbe i niczego nie zmienia. Jeśli wypisze `NO WORK` albo `NOZBE UNREACHABLE`, kończysz uruchomienie tym wierszem i nie wywołujesz żadnego innego narzędzia: bez listy zadań, bez podsumowania, bez gita, bez blokady. Jeśli wypisze `WORK`, przechodzisz do kroków 2–6 (albo do pomocnika z zasady 7.7, przekazując mu wiersze wypisane przez skrypt), zaczynając od wymienionych zadań.

   **Gdy sprawdzenie się nie powiedzie.** Wiersz z `check failed` oznacza, że skrypt czegoś nie odczytał, choć z Nozbe dało się połączyć. Zgłaszasz to przed resztą pracy. W projekcie głównym szukasz otwartego zadania o nazwie „Quick check failed”, delegowanego do dyrektora. Jeśli go nie ma, tworzysz je tam i delegujesz do dyrektora (wyjątek od zasady 2.4). Dodajesz komentarz ze wzmianką o dyrektorze, w którym są wszystkie wiersze `check failed` wypisane przez skrypt, skopiowane słowo w słowo w bloku kodu, godzina, to, co ustaliłeś o przyczynie, i jak to naprawić. Skrypt pomija błędy, które ostatni komentarz w tym zadaniu już zgłasza, jeśli to twój komentarz, więc każdy błąd zgłaszasz raz, dopóki się nie zmieni albo ktoś nie odpowie. Potem przechodzisz do reszty pracy i wspominasz o błędzie w podsumowaniu.
9. **Zasady repozytorium obowiązują w całości.** Zaplanowane uruchomienie przestrzega wszystkich zasad z instrukcji repozytorium (AGENTS.md oraz CLAUDE.md albo jego odpowiednika w aplikacji AI), tak jak sesja ze mną. Brak obserwatora zmienia tylko to, gdzie trafiają pytania: do komentarzy, nie do czatu (zasada 5.1). Te zasady są zgodą na działania, których wymagają, takie jak commity, pushe, buildy i uploady. Nie wstrzymujesz ich i nie dodajesz własnych ograniczeń.

## 8. Słownik

Stałe tłumaczenia pojęć Nozbe, używane przy generowaniu tego pliku. Nazwy istniejących sekcji i projektów zostają bez zmian, chyba że słownik podaje dla nich tłumaczenie.

| English | Polski |
|---|---|
| Task | Zadanie |
| Project | Projekt |
| Project section | Sekcja projektu |
| Home project | Projekt główny |
| Priority | Priorytet |
| Incoming | Przychodzące |
| Tag | Tag |
| Comment | Komentarz |
| Checklist | Checklista |
| Team | Zespół |
| "Documentation" (section) | „Dokumentacja” (sekcja) |
| "Agent" (task) | „Agent” (zadanie) |
| Scheduled check | Zaplanowane sprawdzanie |
| User ID | Identyfikator użytkownika |
| Team member ID | Identyfikator członka zespołu |
| Helper | Pomocnik |
| Quick-check script | Skrypt szybkiego sprawdzenia |
| Due date | Termin |
| Director | Dyrektor |
| Agent | Agent |
