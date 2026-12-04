# FLEETIQ · Manual Guardian

## Conectarea pentru prima dată

1. Parchează și identifică portul OBD-II din manualul vehiculului. Alege un adaptor ELM327 Bluetooth clasic compatibil cu protocolul vehiculului. Introdu adaptorul și pune contactul conform manualului. 2. În setările Bluetooth Android asociază adaptorul cu codul indicat de producător. 3. În FLEETIQ alege vehiculul, deschide Guardian și permite accesul la dispozitivele din apropiere. Selectează adaptorul asociat și conectează-te. Verifică vehiculul și starea conexiunii. Dacă nu apare, verifică alimentarea, asocierea și dacă altă aplicație folosește adaptorul. Oprește înregistrarea și deconectează din Guardian înainte să scoți adaptorul.

## Analiza vehiculului și senzorii

Deschide analiza vehiculului și pregătirea senzorilor. Așteaptă terminarea citirii paginilor ECU. Verifică protocolul detectat și lista PID pentru acest vehicul. SUPPORTED înseamnă suport declarat, NOT_SUPPORTED înseamnă exclus de pagina ECU, UNKNOWN înseamnă dovezi insuficiente, READ_FAILED indică o citire eșuată. Un PID declarat poate să nu răspundă momentan. Refă analiza după schimbarea adaptorului sau ECU. Datele standard provin din OBD, iar funcțiile OEM cer documentație și identificare compatibilă.

## Diagnoză și date live

Pornește verificarea vehiculului din Guardian. Citește separat codurile memorate, în așteptare și permanente. NO DATA arată că nu s-a primit un răspuns utilizabil. În Date live alege selecția automată sau parametrii disponibili manual. Pentru RPM, temperatură, sarcină, EGR, turbo sau DPF verifică unitatea, ora și frecvența obținută. Valoarea brută, interpretarea și starea Indisponibil au sensuri distincte. Cererile sunt numai de citire. Un canal absent sau o lipsă de răspuns nu dovedește o defecțiune. Consultă un tehnician pentru diagnostic.

În Guardian, deschide Senzori și compatibilitate pentru vehiculul selectat. Atinge rezumatul pentru detalii ECU, bitmapuri și export. Verificarea rapidă recitește semnalele esențiale. Analiza completă interoghează fiecare PID eligibil. În Date Live → Configurare parametri, apasă Arată parametrii. Eticheta fiecărui senzor indică o citire validă, o declarație de suport sau o încercare eșuată. Poți consulta separat senzorii cu suport necunoscut. Ascunde parametrii păstrează selecția. Comenzile de înregistrare și oprire se află deasupra listei.

## Configurarea și salvarea testului Performance

În Guardian → Performance configurează masa totală în kg, inclusiv ocupanți și bagaje. Selectează sursa automată, GPS sau OBD dacă este disponibilă. Pentru GPS acordă locația și așteaptă o poziție recentă. Viteza OBD poate fi cuantificată în km/h întregi. Confirmă terenul aproximativ drept numai când corespunde traseului. O pantă presupusă de 0% păstrează incertitudine. Cu telefonul configurat și fixat, pregătește senzorii, verifică disponibilitatea și pornește înregistrarea numai în condiții legale și sigure. Nu trebuie să menții o turație anume. După oprire apasă Stop, așteaptă salvarea și deschide Istoric pentru verificare.

## Cum se citesc maximele

Componenta de accelerație descrie energia necesară pentru creșterea vitezei. Totalul la roți include și rezistențele modelate. Puterea la motor necesită dovezi suplimentare. Un vârf observat poate proveni din mai puțin de o secundă dacă eșantionarea permite. Maximul validat trece criteriile de sincronizare și incertitudine. Puterea susținută cere o fereastră stabilă separată. Citește pe grafic timpul și tipul seriei. O schimbare DSG poate întrerupe accelerația și modifica raportul RPM–viteză. Verifică decalajul sarcinii și motivele respingerii. Indisponibil înseamnă lipsă de dovezi. 1 kW ≈ 1,36 CP.

## Trei sesiuni reale din noiembrie 2026

21 noiembrie: 25,38 kW / 34,50 CP. 22 noiembrie: 42,03 kW / 57,15 CP. 23 noiembrie: 60,90 kW / 82,80 CP. Toate trei sunt maxime observate ale componentei de accelerație. Niciun punct validat la roți. Pe 23, la 19,06 s și 79 km/h, accelerația estimată a fost 1,68 m/s². Intervalul componentei a fost 30,01–96,28 kW. Incertitudinea totalului la roți în acel moment a fost 66,44%. La 20,12 s, un ALT punct a dat 100,61 CP estimați la roți, cu interval 31,07–124,70 kW și incertitudine 68,51%, peste limita de 40%. La primul vârf, limitele decalajului față de sarcină și RPM au fost 879 și 888 ms. Ambele au depășit pragul de asociere de 650 ms. Puterea motorului a rămas indisponibilă. Un dinamometru măsoară în condiții controlate.

Vechimea arată cât timp a trecut de la momentul atribuit vitezei până la recepția citirii. Pentru OBD, Guardian folosește mijlocul intervalului cerere–răspuns și afișează jumătatea duratei, rotunjită în sus la milisecundă, după semnul ±. Pentru GPS, momentul și incertitudinea provin din localizare, cu o valoare implicită de 50 ms când precizia temporală lipsește. Corelarea cu RPM sau sarcina include și decalajul dintre citiri și incertitudinea celuilalt semnal.

## Istoric, export și depanare

În Performance → Istoric alege sesiunea după vehicul și oră. În detalii verifică seria, sursa, unitatea, intervalul și motivul respingerii. CSV păstrează observațiile și timpii, PDF rezumă rezultatele. Alege destinația în selectorul Android și redeschide fișierul. Lipsa datelor nu este o valoare zero. La citiri rare verifică frecvența efectivă și contactul adaptorului. După pierderea conexiunii salvează ce există, reconectează în staționare și verifică istoricul. Permisiunile se pot acorda în Setări Android → Aplicații → FLEETIQ. Exporturile pot conține date de identificare. Alege destinatarul cu atenție.

## Glosar

ECU: calculatorul vehiculului. OBD: diagnoză la bord. PID: identificator de parametru. DTC: cod de defect. CAN: rețea de comunicație între calculatoare. ELM327: interfața dintre telefon și OBD. RPM: rotații pe minut. kW și CP: unități de putere. Nm: newton-metru, unitate de cuplu. EGR: recircularea gazelor de evacuare. DPF: filtru de particule diesel. DSG: transmisie cu dublu ambreiaj.

## Citiri rare și calitatea datelor

Verifică timpul relativ al observației, semnalul, sursa, valoarea și unitatea în CSV. Pentru o fereastră de mișcare compară limitele minimă și maximă și motivul respingerii din raport. Două citiri din același rând de sumar pot avea timpi de achiziție diferiți. În exemplul din 23 noiembrie, RPM și viteza OBD erau citite la aproximativ 0,89 Hz, sarcina la 0,36 Hz și pedala la 0,07 Hz. Niciuna dintre cele 10 ferestre nu avea sarcină sincronizată acceptată. Compară performanța reală a adaptorului cu durata vârfului. Pentru Golf-ul din exemplu, paginile ECU nu confirmau PID-urile de cuplu 01 62, 01 63 și 01 8E. Din aceste date nu se poate deduce puterea la motor.
