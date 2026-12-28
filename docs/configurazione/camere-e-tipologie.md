---
title: Camere e tipologie
description: "L'archivio delle camere e delle piazzole, con il loro numero, i posti, le misure e lo stato."
percorso: Configurazione ▸ Struttura ▸ Camere e tipologie
pagina: CamereView.vue
---

# Camere e tipologie

Tutte le camere, gli alloggi del villaggio e le piazzole, divisi per tipologia (singola, matrimoniale, family…). Qui li
crei, uno per volta o tanti insieme, li modifichi e li metti fuori servizio.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Struttura ▸ **Camere e tipologie**
    - **Quando si usa:** alla prima configurazione; poi quando una camera cambia, si guasta o non si usa più

---

## A cosa serve

I prezzi e la disponibilità si calcolano per **tipologia**; gli ospiti dormono in una **camera**. Se hai sei
matrimoniali, crei la tipologia *Matrimoniale* una volta e poi le sei camere, ognuna con piano, posti e
caratteristiche.

Nel campeggio la tipologia si chiama **categoria**: crei la categoria *Piazzola grande* con le sue misure e la corrente,
poi le piazzole, che prendono da lei tutto quello che non scrivi.

La tipologia dice anche ogni quanti giorni cambiare lenzuola e asciugamani e se si paga la tassa di soggiorno.

## Prima di cominciare

- Per la tassa di soggiorno serve la sua voce in [Voci di addebito](voci-di-addebito.md).
- Le disposizioni dei letti si creano in [Tabelle](tabelle.md).
- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, la schermata si guarda soltanto.

## La schermata

![Camere e tipologie](../assets/img/configurazione/camere-e-tipologie.png)

- **In alto** le schede **Hotel**, **Villaggio** (solo se ha alloggi o tipologie) e **Campeggio**, la ricerca (camera o piazzola, vista, inserviente) e il riepilogo di camere, posti e tipologie, con quante sono fuori servizio.
- **Nella scheda Villaggio**, sopra l'elenco, il **Nome delle unità** e la **Sigla**.
- **A sinistra** le tipologie, o le categorie, della scheda scelta.
- **A destra** il riassunto della tipologia e l'elenco delle sue camere, in ordine di numero: 2, 2B, 10, A2, A10.

Sugli schermi piccoli la colonna **Disposizione** non c'è: la trovi nella scheda della camera.

### Senza il permesso

![Camere e tipologie in sola lettura](../assets/img/configurazione/camere-e-tipologie-sola-lettura.png)

In alto leggi *Solo lettura: serve il permesso Struttura dell'hotel*. Non ci sono i comandi per creare, salvare ed eliminare;
al posto di **Modifica** trovi **Vedi**, che apre la scheda da leggere.

## Campi e indicatori

### Stato della camera

| Elemento | Descrizione |
|---|---|
| *In vendita* | Camera normale |
| *Fuori servizio* | Temporaneamente non utilizzabile: guasto, lavori |
| *Non in uso* | Tolta per sempre: resta solo per lo storico |
| Fiocco di neve | La camera ha il condizionatore |

### Scheda della camera

| Elemento | Descrizione |
|---|---|
| **Numero** | Il numero che si legge sulla porta o sulla piazzola. Fino a 10 caratteri, anche con lettere: `101`, `12B`, `A5`. Obbligatorio; si può cambiare |
| **Descrizione** | Fino a 30 caratteri. Obbligatoria per le camere; per le piazzole, se è vuota diventa *Piazzola A5* |
| **Gruppo** (piazzole: **Zona**) | Sigla libera, fino a 4 caratteri |
| **Tipologia** (piazzole: **Categoria**) | Obbligatoria; non si cambia dopo la creazione |
| **Struttura (CIN)** | A quale struttura appartiene. Compare solo se hai [strutture aggiuntive](strutture-e-accessi.md) |
| **Settore** | Di solito non compare: vale quello della tipologia. Si sceglie solo se la tipologia non ne ha uno, o se una camera vecchia ne ha uno diverso |
| **Piano**, **Posti** | Piano e numero di posti letto |
| **Caratteristica** | Per esempio *Vista mare* |
| **Disposizione** | Com'è fatto il letto |
| **Inserviente** | Chi la pulisce, fino a 25 caratteri |
| **Interno** | Il numero di telefono interno. Solo cifre |
| **Ultimo day use** | Si legge soltanto |
| **Condizionatore** | Spunta |
| **Fuori servizio** (piazzole: **Segnala fuori servizio**) | Toglie la camera dalla disponibilità |
| **Non più in uso** | La camera non si vende e non si assegna più |

Per le piazzole non ci sono piano, disposizione, inserviente, interno e condizionatore. Ci sono invece i riquadri qui sotto.

### Misure, corrente, mezzi e dotazioni

Compaiono nella scheda della categoria di campeggio e in quella della piazzola. Sulla piazzola compila solo quello che è
diverso: un campo vuoto vale come nella categoria, e in grigio leggi il valore, per esempio *categoria: 9*.

![Scheda di una piazzola](../assets/img/configurazione/camere-e-tipologie-piazzola.png)

Nell'esempio la piazzola ha 16 ampere, diversi dai 6 della categoria; misure, mezzi e dotazioni sono quelli della categoria.

| Elemento | Descrizione |
|---|---|
| **Lunghezza (m)**, **Larghezza (m)** | Le misure |
| **Corrente (A)** | Gli ampere della presa |
| **Contatore** | Solo sulla piazzola: il numero del contatore, fino a 20 caratteri |
| **Tenda**, **Camper**, **Roulotte**, **Furgone** | I mezzi ammessi. Sulla piazzola, senza nessuna spunta valgono quelli della categoria: sotto leggi quali sono |
| **Lunghi al massimo (m)** | La lunghezza massima del mezzo |
| **Ombra**, **Acqua**, **Scarico**, **Bagno privato** | Le dotazioni |
| **Come la categoria** | Solo sulla piazzola: spuntato, le dotazioni sono quelle della categoria |

### Nome e sigla degli alloggi del villaggio

| Elemento | Descrizione |
|---|---|
| **Nome delle unità** | La parola con cui chiami gli alloggi, per esempio *Bungalow*. Fino a 20 caratteri; vuoto = *Camera* |
| **Sigla** | Da 1 a 3 lettere, davanti al numero dove manca spazio: *B 101*. Se la lasci vuota vale quella in grigio, cioè l'iniziale del nome; se il nome comincia per P, le prime due lettere. Si scrive solo se c'è un nome |

### Creazione in blocco

![Creazione in blocco](../assets/img/configurazione/camere-e-tipologie-blocco.png)

| Elemento | Descrizione |
|---|---|
| **Prefisso** | Le lettere davanti al numero, fino a 9 caratteri. Può restare vuoto |
| **Dal**, **Al** | Il primo e l'ultimo numero. Al massimo 500 per volta |
| **Tipologia** o **Categoria** | Quella delle nuove unità |
| **Gruppo** o **Zona**, **Posti** | Uguali per tutte; i posti sono proposti dalla categoria |
| **Struttura (CIN)** | Compare solo se hai strutture aggiuntive |
| Anteprima | Quante sono nuove e quali esistono già, per esempio *A40 … A45: 5 nuove, 1 esiste già (A40)* |

### Dati della tipologia

| Elemento | Descrizione |
|---|---|
| **Codice** | Fino a 4 caratteri. Non si cambia dopo la creazione |
| **Descrizione** | Fino a 30 caratteri. Obbligatoria |
| **Gruppo** (campeggio: **Zona**) | Sigla libera, fino a 4 caratteri |
| **Settore** | **Hotel**, **Villaggio** o **Campeggio**: decide in quale scheda sta. Si sceglie finché la tipologia non ha camere. Se hai solo l'hotel il campo non c'è: per la prima categoria di campeggio o villaggio parti dalla scheda **Campeggio** |
| **Clienti max** | Quante persone al massimo |
| **Camere previste** (campeggio: **Piazzole previste**) | Quante camere di questa tipologia hai. Le camere create non possono superarle |
| **Inserite** | Quante ne hai già create e in uso. Si legge soltanto |
| **Lenzuola ogni (gg)**, **Asciugamani ogni (gg)** | Ogni quanti giorni si cambiano |
| **Addebito** | La voce della tassa di soggiorno |
| **Applica** | Se la tassa si paga |
| **Esenti sotto (anni)** | Sotto questa età non si paga |
| **Max giorni** | Per quante notti si paga al massimo |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova camera**, **Nuova piazzola** o **Nuovo alloggio** (++f2++) | Apre una scheda vuota, con la tipologia scelta e il numero successivo al più alto: dopo `A40` propone `A41`, dopo `A09` propone `A10`. Contano solo i numeri che finiscono con una cifra: se non ce n'è nessuno, il campo è vuoto |
| **Crea in blocco** (++f6++) | Crea tante camere o piazzole in una volta. Compare quando c'è una categoria o un alloggio di villaggio o campeggio |
| **Nuova tipologia** o **Nuova categoria** | Apre una tipologia vuota |
| **Salva il nome** | Nella scheda **Villaggio**: registra il **Nome delle unità** e la **Sigla** |
| **Caratteristiche** | L'archivio delle caratteristiche (vista mare, balcone…) |
| **Verifica disponibilità** | Apre la [Disponibilità](../front-office/disponibilita.md) |
| **Stampa** | A scelta *Archivio alloggi (camere)* o *Tipologie camere* |
| **Dati della tipologia** | Apre la scheda della tipologia scelta |
| **Modifica &lt;camera&gt;** | Apre la camera scelta. Anche con il doppio clic |
| **Vedi nel tableau** | Dalla scheda della camera, apre il [Tableau](../front-office/tableau.md) su quella camera |
| **Elimina**, **Annulla**, **Salva** (++f2++) | In fondo alla scheda |

## Come si fa

### Creare una tipologia e le sue camere

1. Premi **Nuova tipologia**.
2. Scrivi **Codice** (`MAT`), **Descrizione** e **Clienti max**.
3. In **Camere previste** scrivi quante ne hai. Con 0 non potrai aggiungere camere.
4. Compila i cambi della biancheria e la tassa di soggiorno.
5. Premi **Salva**. La tipologia compare a sinistra.
6. Con la tipologia scelta premi **Nuova camera**, scrivi numero, descrizione, piano e posti.
7. Premi **Salva**. Compare *Camera &lt;numero&gt; salvata* e la camera è nell'elenco.

### Creare le piazzole del campeggio

1. Apri la scheda **Campeggio** e premi **Nuova categoria**.
2. Scrivi **Codice** (`PGR`), **Descrizione** e **Clienti max**, controlla che **Settore** sia **Campeggio** e compila misure, corrente, mezzi ammessi e dotazioni.

    ![Scheda di una categoria di campeggio](../assets/img/configurazione/camere-e-tipologie-categoria.png)

3. Premi **Salva**: la categoria compare a sinistra.
4. Premi **Crea in blocco**.
5. Scrivi **Prefisso** `A`, **Dal** `1`, **Al** `40`, poi scegli **Categoria** e **Posti**.
6. Leggi l'anteprima. Se un numero esiste già il pulsante resta spento: cambia l'intervallo.
7. Premi **Crea 40 (F2)**: sul pulsante leggi quante ne crei. Compare *40 piazzole create*; le **Piazzole previste** aumentano da sole.
8. Apri con il doppio clic le piazzole diverse dalle altre e scrivi solo quello che cambia.

### Dare un nome agli alloggi del villaggio

1. Apri la scheda **Villaggio**. Se non c'è, creane la prima tipologia: dalla scheda **Campeggio** premi **Nuova categoria** e in **Settore** scegli **Villaggio**.
2. In **Nome delle unità** scrivi la parola che usi, per esempio *Bungalow*, fino a 20 caratteri.
3. Se vuoi, scrivi la **Sigla**. Vuota, per *Bungalow* vale *B*.
4. Premi **Salva il nome**. Accanto al pulsante compare *Salvato: «Bungalow 2», in breve «B 2»*.

![Nome e sigla del villaggio](../assets/img/configurazione/camere-e-tipologie-villaggio.png)

Da quel momento il numero 5 si legge *Bungalow 5* nei messaggi, nelle schermate e sul tagliando del ristorante; dove lo
spazio è poco e nelle stampe si legge *B 5*. Se lasci il campo vuoto gli alloggi si chiamano *Camera*, senza sigla.

### Cambiare il numero di una camera

1. Fai doppio clic sulla camera.
2. Scrivi il nuovo **Numero** e premi **Salva**.

Prenotazioni, soggiorni e conti restano collegati alla camera e mostrano il numero nuovo.

### Mettere una camera fuori servizio

1. Fai doppio clic sulla camera.
2. Spunta **Fuori servizio**.
3. Premi **Salva**. In elenco la camera è *Fuori servizio* e non conta più fra quelle disponibili.

Così la camera è fuori servizio senza date, finché non togli la spunta. Per fermarla solo in certe notti usa il
[Tableau](../front-office/tableau.md#mettere-una-camera-fuori-servizio).

### Togliere una camera che non usi più

1. Sposta le prenotazioni future in un'altra camera.
2. Apri la camera e spunta **Non più in uso**.
3. Premi **Salva**. In elenco è *Non in uso*; i vecchi soggiorni restano consultabili.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il numero della camera.* / *Manca il numero della piazzola.* | **Numero** è vuoto | Scrivilo |
| *Manca la descrizione della camera.* / *Manca la tipologia della camera.* / *Manca la categoria della piazzola.* | Campo obbligatorio vuoto | Compilalo |
| *Manca il codice della tipologia.* / *Manca la descrizione della tipologia.* / *Manca il codice della categoria.* / *Manca la descrizione della categoria.* | Campo obbligatorio vuoto | Compilalo |
| *Per applicare la tassa di soggiorno scegli l'addebito.* | **Applica** è spuntato ma manca l'**Addebito** | Scegli l'addebito o togli la spunta |
| *Il numero è al massimo di 10 caratteri* | Il numero, compreso il prefisso, è troppo lungo | Accorcialo |
| *C'è già la camera &lt;numero&gt;* / *C'è già la piazzola &lt;numero&gt;* / *C'è già «&lt;nome&gt; &lt;numero&gt;»* | Un'altra unità in uso dello stesso settore ha quel numero | Scegline un altro |
| *C'è già la camera &lt;numero&gt; nel villaggio: scegli prima una parola per il villaggio o usa un altro numero* / *C'è già la camera &lt;numero&gt; in hotel: scegli prima una parola per il villaggio o usa un altro numero* | Finché il villaggio non ha un nome suo, hotel e villaggio non possono avere numeri uguali | Scrivi il **Nome delle unità**, o cambia numero |
| *Il numero &lt;numero&gt; è già della camera «&lt;descrizione&gt;»: cambialo prima di rimetterla in uso* / *Il numero &lt;numero&gt; è già della piazzola «&lt;descrizione&gt;»: cambialo prima di rimetterla in uso* / *Il numero &lt;numero&gt; è già di «&lt;descrizione&gt;»: cambialo prima di rimettere in uso l'alloggio* | Hai tolto **Non più in uso**, ma nel frattempo il numero è passato a un'altra unità | Scrivi un altro numero e salva |
| *In archivio c'è già la tipologia &lt;codice&gt;* | Codice già usato | Scegline un altro |
| *Prima crea una categoria: qui non ce n'è nessuna.* / *Prima crea una tipologia: qui non ce n'è nessuna.* | Hai premuto **Crea in blocco** in una scheda senza categorie o senza tipologie | Premi **Nuova categoria** o **Nuova tipologia** |
| *La creazione di una camera dal web si può fare solo su PostgreSQL* | I dati dell'hotel sono ancora nell'archivio di HotWin, non in PostgreSQL | Crea la camera da HotWin, o chiedi all'assistenza il passaggio a PostgreSQL |
| *La creazione in blocco si può fare solo su PostgreSQL* / *Il salvataggio delle impostazioni dell'hotel si può fare solo su PostgreSQL* | I dati dell'hotel sono ancora nell'archivio di HotWin: lì **Crea in blocco** e **Nome delle unità** non funzionano | Chiedi all'assistenza il passaggio a PostgreSQL |
| *La tipologia &lt;codice&gt; è del campeggio: non può avere alloggi di un altro settore* / *La tipologia &lt;codice&gt; è dell'hotel: non può avere alloggi di un altro settore* / *La tipologia &lt;codice&gt; è del villaggio: non può avere alloggi di un altro settore* | Camera e tipologia sono di settori diversi | Scegli una tipologia dello stesso settore |
| *La tipologia &lt;codice&gt; ha già &lt;n&gt; camere: il settore non si può togliere* / *La tipologia &lt;codice&gt; ha &lt;n&gt; camere di un altro settore: il settore non si può cambiare* | La tipologia ha già camere | Crea una tipologia nuova per l'altro settore |
| *Le misure non possono essere negative* / *Gli ampere non possono essere negativi* | Numero con il meno | Correggilo |
| *L'ultimo numero (&lt;n&gt;) viene prima del primo (&lt;n&gt;)* / *In una volta se ne creano al massimo 500* | In **Crea in blocco** l'intervallo non va bene | Correggi **Dal** e **Al** |
| *Non è stato creato niente. &lt;motivi&gt;* | Un numero è stato usato da un'altra postazione mentre preparavi il blocco | Cambia l'intervallo e ripeti |
| *Il nome delle unità del villaggio è al massimo di 20 caratteri* | Nome troppo lungo | Accorcialo |
| *«Piazzola» è il nome delle unità del campeggio: per il villaggio scegli un'altra parola* | Hai scritto *Piazzola* come nome del villaggio | Scegli un'altra parola |
| *Ci sono camere con lo stesso numero in hotel e villaggio, per esempio la &lt;numero&gt;: scegli prima una parola per il villaggio o cambia i numeri* | Stai togliendo il nome, ma senza quello due camere sarebbero uguali | Lascia il nome, o cambia prima i numeri |
| *La sigla del villaggio è fatta di sole lettere, al massimo 3* | Nella **Sigla** ci sono cifre o segni | Usa da 1 a 3 lettere |
| *«P» è la sigla delle piazzole: per il villaggio scegline un'altra* | Hai scritto *P* nella **Sigla** | Scegli altre lettere |
| *Un'altra postazione ha cambiato il nome delle unità: ora in archivio c'è «&lt;nome&gt;» (sigla &lt;sigla&gt;). Quello che hai scritto è rimasto nel campo: salvalo di nuovo se vuoi sostituirlo.* / *Un'altra postazione ha cambiato il nome delle unità: ora il nome è vuoto («Camera»). Quello che hai scritto è rimasto nel campo: salvalo di nuovo se vuoi sostituirlo.* | Due persone hanno cambiato nome o sigla insieme | Se va bene il nome dell'altra postazione, scrivilo nel campo; se vuoi il tuo, premi di nuovo **Salva il nome** |
| *Le impostazioni dell'hotel sono state modificate dopo che le hai aperte: ricaricale* | Come sopra, ma il programma non è riuscito a rileggere il nome | Esci e rientra nella schermata, poi ripeti |
| *Non hai il permesso di modificare la struttura dell'hotel. Chiedilo a chi amministra il programma.* | Il permesso ti è stato tolto mentre lavoravi | Fattelo ridare in [Permessi](permessi.md), poi rientra |
| *La tipologia &lt;codice&gt; ha già &lt;n&gt; camere su &lt;n&gt; previste: aumenta prima le camere previste della tipologia* | Stai aggiungendo più camere di quelle previste | Apri **Dati della tipologia** e aumenta **Camere previste** |
| *La tipologia ha già &lt;n&gt; camere in archivio: le camere previste non possono essere &lt;n&gt;* | Hai ridotto troppo **Camere previste** | Scrivi almeno il numero di camere inserite |
| *La camera &lt;numero&gt; ha ancora notti impegnate, la prima il &lt;data&gt; (…): spostale prima di toglierla dall'uso* | Ci sono prenotazioni o soggiorni futuri | Spostali, poi riprova |
| *L'età di esenzione va da 0 a 130 anni* / *I clienti della tipologia vanno da 0 a 99* | Numero fuori limite | Correggilo |
| *La camera &lt;numero&gt; è stata modificata da &lt;utente&gt; dopo che l'hai aperta: ricaricala* | Due persone sulla stessa camera | Chiudi, riapri e riscrivi |
| *La camera &lt;numero&gt; non si può eliminare: compare in &lt;elenco&gt;* (o *La piazzola*) | Ha arrivi, prenotazioni, chiusure o contratti stagionali, anche finiti | Usa **Non più in uso** |
| *La tipologia &lt;codice&gt; non si può eliminare: compare in &lt;elenco&gt;* | Ha camere, prezzi, arrivi, prenotazioni o allotment | Lasciala in archivio |
| *Eliminare la caratteristica "&lt;descrizione&gt;"? La usano &lt;n&gt; camere, che resteranno senza.* | Caratteristica usata | Conferma o torna indietro |

## Note

- La tassa di soggiorno si applica solo se c'è la spunta **Applica** **e** è scelto l'**Addebito**: senza addebito la
  tipologia non si salva.
- Una camera e una piazzola possono avere lo stesso numero: nelle schermate la piazzola 2 si legge *P 2*. Lo stesso vale per camera e bungalow: *101* e *B 101*.
- Quando la camera non è più in uso, il suo numero si può dare a un'altra.
- Nei messaggi leggi *La piazzola &lt;numero&gt;* al posto di *La camera &lt;numero&gt;*; per il villaggio con un nome suo, *L'alloggio «Bungalow 5»*.
- La casella di ricerca trova un alloggio per numero, per nome e per sigla: *2*, *bungalow 2*, *b 2*, *b2*.
- Le stampe riportano il numero che leggi a video, con la sigla: *12B*, *P 2*, *B 101*. Le schedine e il registro riportano il solo numero. Una fattura ristampata dopo il cambio di numero mostra quello nuovo.
- Se un modulo di stampa fatto apposta per la tua struttura riporta ancora il numero vecchio, chiedi all'assistenza di aggiornarlo.
- Se chiudi la scheda senza salvare, le modifiche si perdono senza conferma.

## Vedi anche

- [Strutture e accessi](strutture-e-accessi.md)
- [Listini nuovi](listini-nuovi.md)
- [Listino piazzole](listino-piazzole.md)
- [Disponibilità](../front-office/disponibilita.md)
- [Tableau](../front-office/tableau.md)
