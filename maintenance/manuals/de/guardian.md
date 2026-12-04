# FLEETIQ · Guardian-Handbuch

## Erste Verbindung

1. Parken und die OBD-II-Buchse im Fahrzeughandbuch suchen. Einen zum Fahrzeugprotokoll passenden ELM327-Adapter mit klassischem Bluetooth anschließen und die Zündung nach Anleitung einschalten. 2. In den Android-Bluetooth-Einstellungen mit dem Herstellercode koppeln. 3. Fahrzeug wählen, Guardian öffnen, Geräte in der Nähe zulassen, gekoppelten Adapter wählen und verbinden. Fahrzeug und Verbindungsstatus prüfen. Fehlt der Adapter, Stromversorgung, Kopplung und andere verbundene Apps prüfen. Vor dem Abziehen Aufzeichnung beenden und in Guardian trennen.

## Fahrzeuganalyse und Sensoren

Fahrzeuganalyse und Sensorvorbereitung öffnen. ECU-Seiten abwarten, dann erkanntes Protokoll und PID-Liste des Fahrzeugs prüfen. SUPPORTED bedeutet gemeldete Unterstützung, NOT_SUPPORTED laut ECU-Seite ausgeschlossen, UNKNOWN unzureichende Nachweise, READ_FAILED Lesefehler. Ein unterstützter PID kann zeitweise schweigen. Nach Adapter- oder ECU-Wechsel erneut analysieren. Standarddaten stammen aus OBD. Herstellerspezifische Funktionen brauchen passende Identifikation und Dokumentation.

## Diagnose und Live-Daten

Fahrzeugprüfung in Guardian starten. Gespeicherte, anstehende und permanente Fehler getrennt lesen. NO DATA bedeutet keine verwertbare Antwort. Unter Live-Daten automatisch oder verfügbare Signale manuell wählen. Bei Drehzahl, Temperatur, Last, AGR, Turbo und DPF Einheit, Zeitpunkt und tatsächliche Frequenz prüfen. Rohwert, Interpretation und Nicht verfügbar unterscheiden. Zugriff erfolgt lesend. Ein fehlender Kanal allein belegt keinen Defekt. Bei Bedarf Werkstattdiagnose einholen.

Öffne in Guardian Sensoren und Kompatibilität für das gewählte Fahrzeug. Tippe auf die Übersicht, um Steuergerät, Bitmaps und Export aufzurufen. Die Schnellprüfung liest die wichtigsten Signale erneut. Die vollständige Analyse fragt alle geeigneten PIDs ab. Öffne in den Live-Daten die Parametereinstellungen und blende die Parameter ein. Jede Beschriftung kennzeichnet einen gültigen Messwert, gemeldete Unterstützung oder eine fehlgeschlagene Abfrage. Sensoren mit unbekannter Unterstützung lassen sich separat einsehen. Beim Ausblenden bleibt die Auswahl erhalten. Aufnahme und Stopp stehen oberhalb der Liste.

## Performance-Fahrt einrichten und speichern

Unter Guardian → Performance Gesamtmasse mit Insassen und Gepäck in kg eingeben. Automatisch, GPS oder verfügbare OBD-Geschwindigkeit wählen. Für GPS Standort erlauben und aktuellen Fix abwarten. OBD kann auf ganze km/h gerundet sein. Ebene Strecke nur bei passender Route bestätigen. Angenommene 0 % Gefälle bleiben unsicher. Telefon im Stand einrichten und befestigen, Sensoren vorbereiten und Bereitschaft prüfen. Nur sicher und legal aufzeichnen. Keine bestimmte Drehzahl halten. Im Stand Stopp wählen, Speicherung abwarten und im Verlauf prüfen.

## Spitzenwerte lesen

Die Beschleunigungskomponente beschreibt die Leistung für den Geschwindigkeitsanstieg. Die geschätzte Radleistung berücksichtigt auch modellierte Widerstände. Motorleistung braucht eigene Nachweise. Ein beobachteter Peak kann bei ausreichender Abtastung kürzer als eine Sekunde sein. Der validierte Peak erfüllt Zeit- und Unsicherheitskriterien. Dauerleistung braucht ein separates stabiles Fenster. Im Diagramm Zeit und Datenreihe prüfen. DSG-Schaltungen können Beschleunigung und Drehzahl-Geschwindigkeits-Verhältnis ändern. Lastversatz und Ablehnungsgründe prüfen. Nicht verfügbar bedeutet fehlende Nachweise. 1 kW ≈ 1,36 PS.

## Drei reale Fahrten im November 2026

21. November: 25,38 kW / 34,50 PS. 22. November: 42,03 kW / 57,15 PS. 23. November: 60,90 kW / 82,80 PS. Alle drei sind beobachtete Spitzen der Beschleunigungskomponente. Keine validierten Radleistungspunkte. Am 23. bei 19,06 s und 79 km/h betrug die geschätzte Beschleunigung 1,68 m/s², Komponentenintervall 30,01–96,28 kW. Die Unsicherheit der Radleistung betrug dort 66,44 %. Ein anderer Punkt bei 20,12 s ergab 100,61 PS geschätzte Radleistung, Intervall 31,07–124,70 kW und 68,51 % Unsicherheit bei 40 % Grenze. Am ersten Spitzenwert betrugen die oberen Grenzen des Zeitversatzes zu Last und Drehzahl 879 und 888 ms. Beide lagen über der Zuordnungsgrenze von 650 ms. Die Motorleistung blieb unbekannt. Ein Prüfstand misst unter kontrollierten Bedingungen.

Das Alter gibt an, wie viel Zeit zwischen dem Zeitstempel des Geschwindigkeitswerts und seinem Empfang liegt. Bei OBD verwendet Guardian die Mitte zwischen Anfrage und Antwort. Der Wert hinter ± ist die halbe Laufzeit, auf ganze Millisekunden aufgerundet. Bei GPS stammt der Zeitstempel aus der Positionsbestimmung. Fehlt die Zeitgenauigkeit, setzt Guardian 50 ms an. Bei der Zuordnung von Drehzahl oder Last zählen zusätzlich der Zeitversatz zwischen den Messungen und die Zeitunsicherheit des anderen Signals.

## Verlauf, Export und Fehlerbehebung

In Performance → Verlauf Fahrzeug und Zeitpunkt wählen. In den Details Reihe, Quelle, Einheit, Intervall und Ablehnungsgrund prüfen. CSV enthält Beobachtungen und Zeiten, PDF die Zusammenfassung. Android-Ziel wählen und Datei erneut öffnen. Fehlende Daten bedeuten nicht null. Bei seltenen Werten Frequenz und Adapterverbindung prüfen. Nach Abbruch verfügbare Daten speichern, im Stand verbinden und Verlauf prüfen. Berechtigungen unter Android-Einstellungen → Apps → FLEETIQ. Empfänger von Exporten mit Kennungen sorgfältig wählen.

## Glossar

ECU: Fahrzeugsteuergerät. OBD: On-Board-Diagnose. PID: Parameterkennung. DTC: Fehlercode. CAN: Fahrzeugdatennetz. ELM327: Schnittstelle zwischen Telefon und OBD. RPM: Umdrehungen pro Minute. kW und PS: Leistungseinheiten. Nm: Newtonmeter, Drehmoment. AGR/EGR: Abgasrückführung. DPF: Dieselpartikelfilter. DSG: Doppelkupplungsgetriebe.

## Seltene Messungen und Datenqualität

In der CSV Zeitpunkt, Signal, Quelle, Wert und Einheit prüfen. Für jedes Bewegungsfenster Grenzen und Ablehnungsgrund im Bericht vergleichen. Werte einer Zusammenfassungszeile können zu verschiedenen Zeiten erfasst worden sein. Am 23. November lagen Drehzahl und OBD-Geschwindigkeit bei je rund 0,89 Hz, Last bei 0,36 Hz und Pedal bei 0,07 Hz. Keines der zehn Fenster hatte ausreichend synchronisierte Last. Erreichte Messrate mit Peakdauer vergleichen. Die ECU-Seiten des Golf meldeten keine Unterstützung für 01 62, 01 63 und 01 8E. Daraus lässt sich die Motorleistung nicht bestimmen.
