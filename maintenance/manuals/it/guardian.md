# FLEETIQ · Manuale Guardian

## Primo collegamento

1. Parcheggiare e individuare la presa OBD-II nel manuale del veicolo. Collegare un ELM327 Bluetooth classico compatibile con il protocollo e accendere il quadro come indicato. 2. Associarlo nelle impostazioni Bluetooth Android con il codice del produttore. 3. Scegliere il veicolo, aprire Guardian, consentire i dispositivi nelle vicinanze, selezionare l’adattatore associato e collegarsi. Verificare veicolo e connessione. Se manca, controllare alimentazione, associazione e altre app collegate. Prima di estrarlo, fermare la registrazione e scollegarsi da Guardian.

## Analisi del veicolo e sensori

Aprire analisi veicolo e preparazione sensori. Attendere le pagine ECU, poi verificare protocollo e lista PID del veicolo. SUPPORTED indica supporto dichiarato, NOT_SUPPORTED esclusione dalle pagine ECU, UNKNOWN prove insufficienti, READ_FAILED lettura fallita. Un PID supportato può non rispondere temporaneamente. Ripetere l’analisi dopo un cambio di adattatore o ECU. Le funzioni del costruttore richiedono documentazione e identificazione compatibile.

## Diagnosi e dati in tempo reale

Avviare il controllo del veicolo. Leggere separatamente codici memorizzati, in sospeso e permanenti. NO DATA indica assenza di una risposta utilizzabile. In Dati live scegliere la selezione automatica o i segnali disponibili manualmente. Per giri, temperatura, carico, EGR, turbo e DPF verificare unità, orario e frequenza effettiva. Distinguere misura grezza, interpretazione e non disponibilità. Le richieste sono di sola lettura. Un canale assente non dimostra un guasto. Per la diagnosi rivolgersi a un tecnico.

In Guardian apri Sensori e compatibilità per il veicolo selezionato. Tocca il riepilogo per vedere centralina, mappe di supporto ed esportazioni. La verifica rapida rilegge i segnali essenziali. L’analisi completa interroga tutti i PID idonei. Nelle impostazioni dei parametri dei dati in tempo reale, mostra la lista. Ogni etichetta indica una misura valida, il supporto dichiarato o una lettura non riuscita. I sensori con supporto sconosciuto sono consultabili a parte. Nascondere i parametri mantiene la selezione. I comandi per registrare e fermare la registrazione restano sopra la lista.

## Configurare e salvare una prova Performance

In Guardian → Performance inserire la massa totale in kg con occupanti e bagagli. Scegliere velocità automatica, GPS o OBD se disponibile. Per GPS autorizzare la posizione e attendere un dato recente. La velocità OBD può essere arrotondata al km/h. Confermare il terreno piano solo se corrisponde al percorso. La pendenza presunta dello 0% resta incerta. Da fermi configurare e fissare il telefono, preparare i sensori e verificarli. Registrare solo in condizioni sicure e legali. Nessun regime deve essere mantenuto. Da fermi toccare Stop, attendere il salvataggio e verificare in Cronologia.

## Leggere i picchi

La componente di accelerazione rappresenta la potenza per aumentare la velocità. Il totale alle ruote comprende anche le resistenze modellate. La potenza motore richiede prove distinte. Un picco osservato può durare meno di un secondo se il campionamento lo consente. Un picco validato rispetta i criteri temporali e di incertezza. La potenza sostenuta richiede una finestra stabile separata. Nel grafico leggere tempo e serie. Una cambiata DSG può interrompere l’accelerazione e cambiare il rapporto tra giri e velocità. Controllare ritardo del carico e motivi di esclusione. Non disponibile indica dati insufficienti. 1 kW ≈ 1,36 CV.

## Tre sessioni reali di novembre 2026

21 novembre: 25,38 kW / 34,50 CV. 22 novembre: 42,03 kW / 57,15 CV. 23 novembre: 60,90 kW / 82,80 CV. Sono tre picchi osservati della componente di accelerazione. Nessun punto validato alle ruote. Il 23 a 19,06 s e 79 km/h l’accelerazione stimata era 1,68 m/s², intervallo della componente 30,01–96,28 kW. L’incertezza totale alle ruote era allora 66,44%. Un altro punto a 20,12 s dava 100,61 CV stimati alle ruote, intervallo 31,07–124,70 kW e incertezza 68,51%, oltre il limite del 40%. Al primo picco, i limiti superiori dello scarto temporale rispetto a carico e regime erano 879 e 888 ms. Entrambi superavano il limite di 650 ms per associare le letture. La potenza motore restava indisponibile. Un banco misura in condizioni controllate.

L’età indica il tempo trascorso tra l’istante assegnato alla lettura di velocità e la sua ricezione. Con OBD, Guardian usa il punto medio tra richiesta e risposta. Il valore dopo ± è la metà di questo intervallo, arrotondata al millisecondo superiore. Per il GPS, il riferimento temporale proviene dal rilevamento della posizione. Se manca la precisione temporale, Guardian usa 50 ms. Per associare i giri motore o il carico si considerano anche lo scarto tra le letture e l’incertezza temporale dell’altro segnale.

## Cronologia, esportazione e problemi

In Performance → Cronologia scegliere veicolo e ora. Nei dettagli controllare serie, fonte, unità, intervallo e motivo del rifiuto. Il CSV conserva osservazioni e tempi, il PDF riepiloga i risultati. Scegliere una destinazione Android e riaprire il file. Un dato mancante non è zero. Per letture rare verificare frequenza effettiva e collegamento. Dopo un’interruzione salvare i dati disponibili, ricollegarsi da fermi e controllare la cronologia. Permessi in Impostazioni Android → App → FLEETIQ. Scegliere con cura il destinatario degli export con identificativi.

## Glossario

ECU: centralina. OBD: diagnostica di bordo. PID: identificatore di parametro. DTC: codice guasto. CAN: rete dati del veicolo. ELM327: interfaccia tra telefono e OBD. RPM: giri al minuto. kW e CV: unità di potenza. Nm: newton metro, coppia. EGR: ricircolo dei gas di scarico. DPF: filtro antiparticolato diesel. DSG: cambio a doppia frizione.

## Letture sporadiche e qualità dei dati

Nel CSV controllare tempo, segnale, fonte, valore e unità. Per ogni finestra confrontare limiti e motivo del rifiuto nel rapporto. Una riga di riepilogo può includere letture acquisite in momenti diversi. Il 23 novembre giri e velocità OBD erano a circa 0,89 Hz, carico a 0,36 Hz e pedale a 0,07 Hz. Nessuna delle dieci finestre aveva carico sincronizzato accettato. Confrontare frequenza reale e durata del picco. Le pagine ECU della Golf non supportavano i PID di coppia 01 62, 01 63 e 01 8E. Non si ricava la potenza motore da questi dati.
