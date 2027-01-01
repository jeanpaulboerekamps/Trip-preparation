# Trip Preparation 2.2.2 – GitHub Pages

Deze editie is volledig zelfstandige HTML/CSS/JavaScript. Er is geen Python, Streamlit, server, laptop, Render of betaald hostingabonnement nodig.

## Installeren vanaf een iPad

1. Download de ZIP en open die in de app **Bestanden**. Tik op het ZIP-bestand om het uit te pakken.
2. Open in Safari **https://github.com/new**. Maak een **nieuwe** repository, bijvoorbeeld `biodiversiteit-verkenner-2`. Kies Public (GitHub Pages is gratis voor openbare repositories). Voeg desgewenst een README toe om de repository meteen te initialiseren.
3. Open de repository, kies **Add file → Upload files**. Selecteer uit de uitgepakte map uitsluitend de twee bestanden **index.html** en **sw.js**. Upload deze naar de hoofdmap van de repository (niet naar een submap). Kies **Commit changes**.
4. Open **Settings → Pages**. Bij Build and deployment kies je **Deploy from a branch**, vervolgens **main** en **/ (root)**, en **Save**.
5. Zodra GitHub Pages klaar is staat bovenaan Settings → Pages de URL. Deze heeft normaal de vorm `https://<GitHub-gebruikersnaam>.github.io/biodiversiteit-verkenner-2/`.
6. Open de URL in Safari. Eventueel: Delen → Zet op beginscherm.

Bestaande repositories en de Streamlit-app blijven ongemoeid. De ZIP zelf hoeft **niet** op GitHub. Alleen index.html is nodig voor de online werking. Met sw.js kan na een geslaagde online eerste start ook de app-shell uit de lokale cache worden geopend; gegevens en fotolinks staan los daarvan. Apps die via de Bestanden-app worden geopend als lokaal HTML-bestand zijn niet een gelijkwaardige test: de echte app verwacht HTTPS en browseropslag.

## Updaten van een bestaande versie

Vervang uitsluitend index.html en sw.js in de bestaande GitHub-repository. Open na de groene GitHub Pages-deployment de site opnieuw (ververs zo nodig in Safari). De versie rechts naast de titel moet 2.2.2 zijn. De bestaande gebieden, verkenningen en API-cache blijven opgeslagen; open een bewaarde verkenning via het beginscherm. Maak voor de zekerheid vooraf een JSON-back-up.

## Gebruik

- Kies op het beginscherm **Verder met een verkenning**, **Bekend gebied kiezen** of **Nieuw gebied verkennen**. De laatste route toont eerst de kaart en gebiedsopslag; pas daarna verschijnen de zoekfilters.
- Kies jaren, maanden, soortgroep, kwaliteit, en desgewenst orde/familie of openbare iNaturalist-gebruikersnaam.
- Klik **Gebied verkennen**; bij dezelfde instellingen wordt de eerdere verkenning hergebruikt.
- Klik **Actuele gegevens ophalen** voor een nieuwe verkenning met verse API-pagina's.
- Sorteer op aantallen of taxonomie, stel minimum of aantal zichtbare fotokaarten in, download CSV of een PDF (16 fotokaarten per A4-pagina). Omdat sommige fotohosts geen browser-CORS toestaan, is ook **Afdrukvoorbeeld** beschikbaar. Open het afdrukvoorbeeld, wacht tot de foto’s geladen zijn en tik op **Afdrukken / PDF bewaren**. Reageert de geïnstalleerde webapp niet, tik op **Open in Safari** of kopieer de Safari-link en plak die in de adresbalk van de gewone Safari-app. Kies daar Delen → Druk af en bewaar het afdrukvoorbeeld als PDF in Bestanden. Deze route neemt de reeds weergegeven foto's over zonder dat JavaScript de fotobytes hoeft te downloaden.
- De kaart en verkenningsstatus staan bovenaan naast elkaar, de soortenlijst daaronder over de volle breedte. Gebruik **Zoekinstellingen** om de bewerkbare kaart en filters te openen; **Beginscherm** brengt je terug naar de drie keuzes. Een directe link met een verkennings-ID opent de betreffende verkenning.
- **Back-up en herstel** onderaan het beginscherm maakt een JSON-back-up van gebieden, zoekopdrachten, voltooide resultaten en taxonomie. Foto's, PDF-bestanden en afzonderlijke API-pagina's zijn niet in die back-up opgenomen. Importeren voegt de resultaten toe of herstelt dezelfde opgeslagen sleutel.

## Technische keuzes

- De oorspronkelijke Python-rekenmotor is vervangen door JavaScript in een Web Worker. iNaturalist wordt rechtstreeks vanuit de browser bevraagd.
- De gebiedstaken, afzonderlijke pagina's van API-antwoorden, persoonlijke vergelijkingen, taxonomie en PDF-resultaten worden in IndexedDB opgeslagen. De browser kan gegevens zelfstandig wissen (bijvoorbeeld bij opslagdruk of na het verwijderen van websitegegevens). Maak daarom geregeld een back-up. Opslag is lokaal per browser/apparaat; dit is geen cloudsync.
- De app houdt rekening met de iNaturalist-aanvraagsnelheid en slaat succesvolle API-pagina's op voordat ze verdergaat. Er is geen onzichtbare server. Laat de app open tijdens grote berekeningen; iPadOS kan een app pauzeren wanneer hij op de achtergrond staat. Na heropenen of opnieuw proberen worden succesvolle pagina's hergebruikt.
- Gebruik bij voorkeur één tabblad tegelijk om dubbele taken te vermijden.
- De snelle soortenlijst gebruikt net als de vorige versie de omsluitende rechthoek rond een gebied. De eigen waarnemingen worden wel tegen de getekende polygonen getoetst. GeoJSON wordt gecontroleerd op basisvorm, grenzen en oppervlak; complexe topologische fouten zoals zelfsnijdingen worden niet altijd herkend.
- Nieuw in 2.1.1: alleen de soorten uit het gekozen gebied worden in groepjes van maximaal 50 tegelijk vergeleken met alle openbare waarnemingen van de opgegeven gebruiker wereldwijd. Het aantal soorten op de totale persoonlijke lijst is daardoor niet langer een blokkade. De aantallen (ook bevestigde nullen) worden per gebruiker en soort lokaal gecachet en tussen gebieden hergebruikt. Een vergelijking wordt pas gebruikt wanneer alle benodigde groepen volledig zijn opgehaald. Bestaande gebiedsgegevens en lokale waarnemingen blijven bewaard.
- Kaarten en nog niet gecachte foto's vragen internet. Fotocodes in de PDF worden zo mogelijk op het apparaat bewaard. Als een foto niet kan worden opgehaald, wordt dat in de PDF-status gemeld. De printfunctie is dan een alternatief. Bij een echte test blokkeerde static.inaturalist.org de toegang voor JavaScript, ondanks een normaal zichtbare foto. Dit is niet op te lossen met uitsluitend gratis statische hosting. De offline app-shell werkt alleen als de serviceworker daadwerkelijk geïnstalleerd is.
- Er worden geen gebruikersaccounts, wachtwoorden of centrale databases gebruikt. De iNaturalist-gebruikersnaam is optioneel en wordt uitsluitend lokaal onthouden.
- De broncode van de originele Streamlit-versie blijft ongewijzigd. Bestaande servercaches worden niet automatisch overgenomen.
- De UI is Nederlands; de eerder gebruikte Engelse algemene soortnamen en wetenschappelijke namen zijn behouden.

## Broncode

`index.html` bevat de gehele werkende browserapp, inclusief de lokaal ingesloten Leaflet- en jsPDF-bibliotheken. `sw.js` bewaart de app-shell. In de map `source` staan de bewerkbare bronnen; die map hoeft niet naar GitHub te worden geüpload. Met `python build.py` kan een ontwikkelaar de HTML opnieuw samenstellen; dit is uitsluitend nodig na het aanpassen van de broncode, niet om de app te gebruiken.

Leaflet 1.9.4 (BSD-2-Clause) en jsPDF 3.0.4 (MIT) zijn meegeleverd met licentieteksten. Kaarttegels: OpenStreetMap. Waarnemingen en fotolinks: iNaturalist.

## Getest

- Een echte gebiedsquery bij iNaturalist vanuit de browser; echte fotokaarten en de print-PDF met beide foto's.
- Chromium met gesimuleerde API-data op iPad- en telefoonformaat: gebiedsselectie, taxonzoekfunctie, persoonlijke randen, taxonomisch sorteren, CSV, PDF, heropenen met cache, offline app-shell, en import van een back-up in een nieuw browserprofiel.
- Onderbroken berekening door een testfout: na het sluiten en heropenen van de browser is uitsluitend de ontbrekende API-pagina opnieuw opgehaald.
- Fysieke iPad/Safari en grote Ecuador-datasets zijn nog niet in de praktijk getest.

Optionele ontwikkelaarstests: installeer Playwright en Pillow met `pip install playwright pillow`, daarna `python -m playwright install chromium`, en draai `python tests/browser_smoke.py` en `python tests/resume_smoke.py`. Voor gewoon gebruik op GitHub is dit niet nodig.

**Extra regressietest 2.1.1:** gesimuleerde upgrade van een bestaande 606-soortenverkenning met een wereldlijst van 11.000 taxa. De 606 gebiedssoorten zijn met 13 gerichte API-aanvragen gecontroleerd; gebiedsgegevens en lokale waarnemingen zijn niet opnieuw opgehaald. Bij een tweede gebied met dezelfde soorten zijn de persoonlijke resultaten volledig uit de cache gebruikt. Een echte iNaturalist-aanvraag met 50 soorten tegelijk is eveneens geslaagd. Voor ontwikkelaars: `tests/upgrade_personal.py` verwacht `BV_OLD_DIR` met de uitgepakte vorige versie.

## Nieuw in 2.1.2

- Nieuwe naam: **Trip Preparation**, ook in het PDF-rapport en de titel van de webapp. De technische namen van IndexedDB en het back-upformaat blijven bewust ongewijzigd zodat bestaande verkenningen bewaard blijven. De naam van een bestaand beginschermicoon wordt door iPadOS beheerd; die kun je zo nodig opnieuw toevoegen.
- De afdrukknop opent eerst een zichtbaar afdrukvoorbeeld met 16 kaarten per A4. De daadwerkelijke afdrukopdracht vraagt een aparte tik nadat de foto’s geladen zijn. Ook als de iPad-webapp geen afdrukdialoog opent blijft het voorbeeld zichtbaar.
- De Safari-link bevat de geselecteerde fotokaarten en hun aantallen in het URL-fragment (niet als query naar een server); er is geen gedeelde browseropslag of nieuwe API-berekening nodig. De link bevat geen iNaturalist-gebruikersnaam, maar wel de persoonlijke aantallen als die worden getoond. Deel hem daarom alleen als je die aantallen wilt delen. Voor zeer grote exports kan de link te lang zijn; kies dan minder fotokaarten tegelijk. Foto’s moeten in Safari opnieuw geladen kunnen worden.

- Browsertest met 50 gesimuleerde fotokaarten: vier A4-pagina’s; afdrukken pas na afzonderlijke tik; Safari-link in een schoon browserprofiel zonder nieuwe API-aanroepen. Testen op een fysieke iPad blijft nodig.

## Nieuw in 2.2.0

- Drie afzonderlijke routes op het beginscherm, met aantallen opgeslagen verkenningen en gebieden; bij doorgaan is de laatst geopende verkenning standaard geselecteerd.
- Nieuwe gebieden worden eerst getekend of geïmporteerd en bewaard. Bekende gebieden openen meteen met zoekfilters. Nieuwe zoekopdrachten beginnen met de standaardfilters; eerdere verkenningen herstellen hun eigen filters en fotokaartinstellingen.
- De kaart en gebiedsopties zijn tijdens het bekijken van resultaten standaard ingeklapt. Back-up en herstel staat op het beginscherm. De gegevensstructuur en PDF-export zijn niet gewijzigd.
- Regressietest met gesimuleerde API-data: de drie routes, eerdere filters en resultaten, offline heropenen, back-up, CSV, PDF en geen nieuwe API-aanroepen bij het openen van een eerder resultaat. iPad- en telefoonformaat gecontroleerd in Chromium, niet op fysieke iPad.

## Nieuw in 2.2.1

- Bij een geopende verkenning staat de kaart van de bewaarde gebiedsgrens linksboven en het overzicht rechtsboven (op telefoons onder elkaar). De soortenlijst blijft schermbreed. De overzichtskaart volgt de opgeslagen verkenning, ook als je de zoekinstellingen nog niet hebt toegepast.
- **Bijwerken** start na bevestiging een nieuwe gegevensophaling voor de bestaande verkenning, inclusief gebiedssoorten en persoonlijke wereldwijde en plaatselijke waarnemingen. De vorige versie blijft in Bewaarde verkenningen beschikbaar. De opgeslagen zoekfilters blijven gelijk en de actuele sortering, minimum en aantal fotokaarten worden overgenomen. Nieuwe API-verzoeken gebruiken een nieuwe cachegeneratie en omzeilen de HTTP-cache van de browser. Taxonomie en fotobestanden kunnen nog worden hergebruikt. Tijdens het ophalen toont de knop de voortgang; als alle taken klaar zijn verschijnt de datum/tijd van de laatst voltooide berekening.
- Browsertest met gesimuleerde API-data (tests/refresh_overview.py): gelijkblijvende zoekfilters, daadwerkelijk nieuwe API-aanroepen voor alle drie de taken, aangepaste resultaten, oude gegevens behouden, weergave-instellingen behouden, kaart links van de status op tablet en gestapeld op telefoon. Geen fysieke iPad getest.

## Nieuw in 2.2.2

- Fotokaarten tonen staat standaard op **Alle** (leeg invoerveld; bestaande technische veiligheidsgrens van 20.000 kaarten). Eerder automatisch opgeslagen limiet 50 wordt eenmalig als standaard alle geïnterpreteerd. Andere handmatig gekozen limieten blijven behouden; vanaf deze versie wordt ook bewust gekozen 50 onthouden. Maak het veld leeg om alle soorten te tonen. PDF en afdrukvoorbeeld volgen de gekozen limiet. Foto’s in het gewone overzicht worden nog steeds pas bij het scrollen geladen.
- De afdrukweergave gebruikt per pagina vier vaste tabelrijen met maximaal vier kaarten, in plaats van een doorlopende flex/grid-indeling. Pagina’s en kaart-/tabelrijen hebben expliciete afbreekregels. Meer reservemarge voorkomt dat de laatste rij bij een andere printmarge over de pagina loopt. Kies in Safari Delen → Druk af en deel vanuit het afdrukmenu als PDF. Gebruik niet rechtstreeks de optie om een webpagina als PDF te bewaren. Een zeer lange Safari-link kan nog steeds een kleiner aantal kaarten vereisen.
- Regressietest (tests/print_all.py; vereist daarnaast PyMuPDF): 116 gesimuleerde kaarten, standaard alle, handmatig 50 opgeslagen, terug naar alle, acht pagina’s op A4 en Letter; elke kaartnaam en volledige foto staat op de juiste pagina. Chromium getest; afdrukken via fysieke iPad/Safari blijft te testen.
