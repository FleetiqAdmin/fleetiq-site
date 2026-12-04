# FLEETIQ

Site-ul oficial al aplicației Android FLEETIQ, în română, engleză, germană, franceză, italiană și spaniolă. Site static pentru GitHub Pages, în directorul de proiect /fleetiq-site/.

## Întreținere

Conținutul editabil al paginilor se găsește în maintenance/content. Cele patru manuale per limbă se găsesc în maintenance/manuals; informațiile publice pentru perioada de pregătire se află în maintenance/notices.json. Documentele juridice supuse aprobării titularului sunt păstrate separat. Stilurile, accesibilitatea navigării și elementele vizuale folosesc style.css, script.js și assets. Fișierul de licență al fontului este inclus lângă font.

După editarea surselor, rulează comanda de mai jos cu Python 3 și include fișierele generate în același commit. Pentru previzualizare servește directorul sub /fleetiq-site/, inclusiv când lucrezi local. Verifică pagina principală, meniul mobil, selecția limbii, /privacy.html și ghidurile înaintea publicării.

    python3 maintenance/build.py

Capturile demonstrative aprobate au șase poziții, configurate în maintenance/screens.json. Cheile sunt limba și categoria (overview, vehicle, service, live, check sau performance); valoarea este denumirea imaginii, de exemplu ro-vehicle.png. Amplasează PNG-ul real și aprobat în assets/screens. Când nu există capturi aprobate, galeria aferentă rămâne ascunsă. Imaginile editoriale ale automobilului și adaptorului sunt ilustrații ale subiectului.

GitHub Pages distribuie fișierele statice din main. După schimbare verifică rularea Pages și URL-urile HTTPS. Pentru revenire folosește un commit git revert al actualizării publice, după verificarea eventualelor schimbări intervenite între timp.
