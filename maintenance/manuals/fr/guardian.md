# FLEETIQ · Guide Guardian

## Première connexion

1. Stationner et repérer la prise OBD-II dans le manuel du véhicule. Brancher un ELM327 Bluetooth classique compatible avec le protocole du véhicule et mettre le contact selon le manuel. 2. L’associer dans les réglages Bluetooth Android avec le code du fabricant. 3. Choisir le véhicule, ouvrir Guardian, autoriser les appareils à proximité, choisir l’adaptateur associé et connecter. Vérifier véhicule et état de connexion. Si absent, contrôler alimentation, association et connexion à une autre application. Arrêter l’enregistrement et déconnecter dans Guardian avant de débrancher.

## Analyse du véhicule et capteurs

Ouvrir l’analyse du véhicule et la préparation des capteurs. Attendre les pages de l’ECU puis vérifier protocole et liste des PID du véhicule. SUPPORTED indique une prise en charge déclarée, NOT_SUPPORTED une exclusion par l’ECU, UNKNOWN des preuves insuffisantes, READ_FAILED un échec de lecture. Un PID reconnu peut rester temporairement muet. Refaire l’analyse après un changement d’adaptateur ou d’ECU. Les fonctions constructeur exigent une identification concordante et une documentation.

## Diagnostic et données en direct

Lancer la vérification du véhicule. Lire séparément les codes mémorisés, en attente et permanents. NO DATA signifie qu’aucune réponse exploitable n’est arrivée. Dans Données en direct, choisir la sélection automatique ou les signaux disponibles. Pour régime, température, charge, EGR, turbo ou FAP, vérifier unité, heure et fréquence obtenue. Distinguer mesure brute, interprétation et indisponibilité. Les requêtes sont en lecture seule. Un canal absent ne prouve pas une panne. Demander un diagnostic professionnel si nécessaire.

Dans Guardian, ouvre Capteurs et compatibilité pour le véhicule sélectionné. Touche le résumé pour consulter le calculateur, les tables de prise en charge et les options d’export. La vérification rapide relit les signaux essentiels. L’analyse complète interroge chaque PID admissible. Dans les réglages des paramètres des données en direct, affiche la liste. Chaque libellé indique une lecture valide, une prise en charge déclarée ou une lecture en échec. Les capteurs dont la prise en charge est inconnue figurent dans une liste distincte. Masquer les paramètres conserve la sélection. Les commandes d’enregistrement et d’arrêt restent au-dessus de la liste.

## Configurer et enregistrer un essai Performance

Dans Guardian → Performance, saisir la masse totale en kg avec passagers et bagages. Choisir vitesse automatique, GPS ou OBD selon disponibilité. Pour le GPS, autoriser la localisation et attendre une position récente. L’OBD peut arrondir au km/h. Confirmer un terrain plat uniquement pour un trajet adapté. Une pente supposée de 0 % reste incertaine. Configurer et fixer le téléphone à l’arrêt, préparer les capteurs et vérifier leur disponibilité. Enregistrer uniquement dans des conditions sûres et légales. Aucun régime à maintenir. À l’arrêt, toucher Arrêter, attendre la sauvegarde et vérifier dans Historique.

## Lire les maxima

La composante d’accélération représente la puissance pour gagner de la vitesse. Le total aux roues tient aussi compte des résistances modélisées. La puissance moteur exige d’autres preuves. Un pic observé peut durer moins d’une seconde si l’échantillonnage le permet. Un pic validé respecte les critères de temps et d’incertitude. La puissance soutenue exige une fenêtre stable distincte. Sur le graphique, lire le temps et la série. Un passage DSG peut interrompre l’accélération et modifier le rapport régime/vitesse. Vérifier le décalage de charge et les motifs de rejet. Indisponible signifie preuves insuffisantes. 1 kW ≈ 1,36 ch.

## Trois sessions réelles en novembre 2026

21 novembre : 25,38 kW / 34,50 ch. 22 novembre : 42,03 kW / 57,15 ch. 23 novembre : 60,90 kW / 82,80 ch. Ce sont trois maxima observés de la composante d’accélération. Aucun point validé aux roues. Le 23, à 19,06 s et 79 km/h, accélération estimée 1,68 m/s², intervalle de composante 30,01–96,28 kW. L’incertitude du total aux roues y était de 66,44 %. Un autre point à 20,12 s donnait 100,61 ch estimés aux roues, intervalle 31,07–124,70 kW et incertitude 68,51 %, au-delà de la limite de 40 %. Au premier pic, les bornes supérieures du décalage avec la charge et le régime étaient de 879 et 888 ms. Elles dépassaient toutes deux la limite de 650 ms pour associer les relevés. La puissance moteur restait indisponible. Un banc mesure en conditions contrôlées.

L’âge indique le temps écoulé entre l’instant attribué à la mesure de vitesse et sa réception. En OBD, Guardian prend le milieu de l’intervalle entre la requête et la réponse. La valeur après ± est la moitié de cet intervalle, arrondie à la milliseconde supérieure. Pour le GPS, l’horodatage vient du relevé de position. Si sa précision temporelle manque, Guardian utilise 50 ms. Pour associer le régime ou la charge, il tient aussi compte du décalage entre relevés et de l’incertitude de l’autre signal.

## Historique, export et dépannage

Dans Performance → Historique, choisir véhicule et heure. Dans les détails, vérifier série, source, unité, intervalle et motif de rejet. Le CSV conserve observations et temps, le PDF résume les résultats. Choisir une destination Android et rouvrir le fichier. Une donnée absente ne vaut pas zéro. Si les lectures sont rares, vérifier fréquence et connexion. Après coupure, sauvegarder les données disponibles, reconnecter à l’arrêt et vérifier l’historique. Autorisations dans Paramètres Android → Applications → FLEETIQ. Choisir avec soin le destinataire des exports qui peuvent contenir des identifiants.

## Glossaire

ECU : calculateur. OBD : diagnostic embarqué. PID : identifiant de paramètre. DTC : code de défaut. CAN : réseau de communication du véhicule. ELM327 : interface entre téléphone et OBD. RPM : tours par minute. kW et ch : unités de puissance. Nm : newton-mètre, couple. EGR : recirculation des gaz. DPF/FAP : filtre à particules diesel. DSG : transmission à double embrayage.

## Lectures espacées et qualité des données

Dans le CSV contrôler temps, signal, source, valeur et unité. Pour chaque fenêtre comparer les bornes et le motif de rejet dans le rapport. Les valeurs d’une ligne de synthèse peuvent provenir de temps différents. Le 23 novembre, régime et vitesse OBD atteignaient environ 0,89 Hz chacun, charge 0,36 Hz et pédale 0,07 Hz. Aucune des dix fenêtres n’avait une charge suffisamment synchronisée. Comparer le débit obtenu à la durée du pic. Les pages ECU de la Golf ne prenaient pas en charge les PID de couple 01 62, 01 63 et 01 8E. Ces données ne permettent pas de déterminer la puissance moteur.
