---
title: Tableau
description: "Il planning delle camere: prenotazioni, arrivi e allotment giorno per giorno, da spostare e modificare."
percorso: Tableau
pagina: Tableau.vue
---

# Tableau

Il planning dell'albergo: le camere in riga, i giorni in colonna, un soggiorno per ogni barra. Da qui prenoti, sposti i soggiorni, segui le pulizie e apri ogni scheda.

!!! info "In sintesi"

    - **Dove si trova:** voce **Tableau** in cima al menu
    - **Quando si usa:** tutto il giorno, per vedere l'occupazione e assegnare o cambiare le camere

---

## A cosa serve

Un cliente chiede una doppia dal 10 al 13 giugno. Sul Tableau vai al 10 giugno, guardi la riga *libere* delle doppie, trascini il mouse sulle tre notti della camera 205 e scegli **Nuova prenotazione**: la maschera si apre con camera e date già scritte. Se più tardi la 205 serve a un altro ospite, trascini la barra sulla 207 e confermi lo spostamento.

## Prima di cominciare

- Camere e tipologie devono essere in archivio: vedi [Camere e tipologie](../configurazione/camere-e-tipologie.md).
- Per chiudere una camera a favore di un allotment serve almeno un allotment in [Camere su allotment](../configurazione/camere-su-allotment.md).

## La schermata

![Tableau](../assets/img/front-office/tableau.png)

- **Fascia in alto**: frecce *Settimana precedente* e *Settimana successiva*, **Oggi**, periodo in vista (cliccalo per andare a una data), casella *Cerca ospite o camera* e comandi.
- **Seconda barra**: a sinistra le evidenze del giorno, poi il settore, l'ampiezza del periodo e il pulsante **?** (*Come si usa*).
- **Griglia**: le camere raggruppate per tipologia. Ogni tipologia si può comprimere e mostra, giorno per giorno, quante camere sono libere. Se hai più settori, con **Tutti** sopra le tipologie c'è un gruppo per settore. I gruppi chiusi restano chiusi.
- **Senza numero**: in fondo a ogni tipologia, le prenotazioni che non hanno ancora la camera o la piazzola.
- **Riquadro laterale**: si apre cliccando una barra o il numero di una camera.

### Le barre

Ogni barra va da metà del giorno di arrivo a metà del giorno di partenza, così nello stesso giorno si vedono chi parte e chi arriva. Se lo spazio è poco il nome si accorcia. Fermando il mouse sopra una barra compaiono ospite, date, persone, trattamento, agenzia, stato e importo da saldare.

La catena segnala un soggiorno che prosegue in un'altra camera: una freccia unisce i due pezzi. Passando il mouse su una barra si accendono anche gli altri pezzi dello stesso soggiorno e le altre camere della stessa prenotazione.

### Le barre dei contratti

![Tableau - le piazzole a contratto](../assets/img/front-office/tableau-contratti.png)

Una barra verde petrolio è un [contratto stagionale](contratti-stagionali.md). Un clic apre il contratto; con il tasto destro hai solo **Apri** e **Addebiti**. Non si trascina e non si
allunga: piazzola e date si cambiano dal contratto.

Se il contratto ha cambiato piazzola c'è una barra per ogni periodo, sulla sua piazzola. Il suggerimento riporta tutto il periodo: *Contratto n. 1/2027, in tutto … → …*.

### La scheda del soggiorno

Cliccando una barra si apre a lato il riepilogo: numero della prenotazione o dell'arrivo, camera, soggiorno, eventuale percorso in più camere, altre camere della stessa prenotazione, ospiti, trattamento, numero di pratica, scadenza dell'opzione, totale, caparra o importo già pagato e saldo. In fondo ci sono i comandi adatti allo stato del soggiorno.

### La scheda della camera

Cliccando il numero di una camera vedi lo stato delle pulizie, chi c'è **Adesso** e il **Prossimo arrivo**. Se oggi è fuori servizio, al posto di *Libera* c'è scritto **Fuori servizio**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Arrivano**, **Partono**, **In casa**, **Opzioni da confermare** | Il numero di oggi; un clic evidenzia le barre corrispondenti, un altro clic le spegne |
| **Tutti**, **Hotel**, **Villaggio**, **Campeggio** | Il settore mostrato. Con un settore solo il comando non c'è: vedi [Hotel, villaggio e campeggio insieme](settori.md) |
| **2 sett.**, **4 sett.**, **8 sett.** | L'ampiezza del periodo; all'apertura è **4 sett.** |
| *libere* | Camere della tipologia che puoi ancora vendere quella notte: esclude quelle occupate, fuori servizio o chiuse per allotment, e **toglie anche le prenotazioni senza camera**. Fermando il mouse leggi quante. Lo zero è in rosso; sottolineato in giallo se le prenotazioni sono più dei posti |
| Icona accanto alla camera | **Pronta**, **Da pulire** o **Fuori servizio** |
| Barra verde | **Prenotata** |
| Barra rossa | **In casa** |
| Barra arancione a righe | **Opzione (waiting)** |
| Barra grigia | **Partita** |
| Barra verde petrolio | **Contratto stagionale**. Quando il periodo è finito diventa grigia |
| Barra tratteggiata, o con i colori dell'allotment | **Allotment** |
| Fondo rosa a righe | **Fuori servizio** |
| Bordino colorato della barra | L'agenzia della prenotazione |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Visualizza** | Accende o spegne **Ospiti già partiti**, **Stato pulizie delle camere** e **Camere libere per tipologia**; mostra la **Legenda** |
| **Disponibilità** | Apre la [Disponibilità](disponibilita.md) |
| **Stampa** | Chiede il periodo e prepara il PDF del tableau |
| **Check-in** | Apre l'[arrivo](arrivo.md) con i dati della prenotazione. Per una piazzola apre l'[arrivo in piazzola](arrivo-piazzola.md) |
| **Conferma l'opzione** | Trasforma l'opzione in prenotazione confermata |
| **Caparra** | Apre la prenotazione sulla parte del conto |
| **Invia conferma** | Prepara l'email all'ospite con il voucher allegato |
| **Annulla** | Annulla la prenotazione, dopo conferma |
| **Check-out e conto**, **Addebiti** | Aprono [Conto e partenza](conto-e-partenza.md), dove scegli la camera |
| **Schedina P.S.** | Apre [Questura e ISTAT](../adempimenti/questura-e-istat.md) |
| **Cambia camera**, **Cambia piazzola** | Sposta il soggiorno intero in un altro alloggio libero |
| **Dai il numero** | Al posto del precedente, per una piazzola ancora senza numero |
| **Cambia alloggio da una data** (tasto destro) | Solo se hai un campeggio: vedi [Cambiare alloggio da una data](cambiare-alloggio.md) |
| **Sostituzione camera**, **Trasferimento ospiti** | Aprono [Sostituzione camera](sostituzione-camera.md) o [Trasferimento ospiti](trasferimento-ospiti.md) con la camera già scritta |
| **Duplica** | Apre una prenotazione nuova copiata da quella scelta, senza ospite, camera e caparra |
| **Apri allotment** | Apre l'allotment a cui è riservata la camera |
| **Libera la camera** | Toglie la chiusura per allotment, dopo conferma |
| **Segna pronta**, **Segna da pulire** | Cambia lo stato delle pulizie della camera |
| **Fuori servizio** | Toglie la camera dalla vendita nelle notti che indichi |
| **Rimetti in servizio** | Nella scheda della camera, accanto a ogni periodo di fuori servizio: la camera torna in vendita da stanotte |
| **Prenota da oggi** | Inizia una prenotazione sulla camera da oggi; è spento se la camera è occupata o fuori servizio |

I comandi del soggiorno si trovano nella scheda laterale e nel menu del tasto destro. Il doppio clic su una barra apre direttamente la maschera completa.

## Come si fa

### Prenotare dal Tableau

1. Trascina il mouse sulle notti libere della camera, dalla prima all'ultima.
2. Nel menu scegli **Nuova prenotazione**, oppure **Check-in diretto** se l'ospite è già al banco.
3. Controlla **Arrivo**, **Notti** e **Partenza**, scrivi **Cognome** e **Nome**, le persone e il **Trattamento**.
4. Leggi il **Totale da listino**: è quello che si registra.
5. Premi **Salva** e scegli l'ospite dalla ricerca, già compilata con il nome. Se non c'è premi **Nuovo ospite**.
6. Compare *Prenotazione n. &lt;numero&gt;/&lt;anno&gt; salvata, totale &lt;importo&gt;* e la barra è sul Tableau.

![Nuova prenotazione dal Tableau](../assets/img/front-office/tableau-nuova.png)

Con **Salva** la prenotazione è registrata subito, senza passare dalla maschera completa. Premi invece **Continua nella maschera completa** se servono caparra, note o un'opzione: ci trovi tutto quello che hai scritto.

- **In piazzola** il trattamento non si sceglie: *Lo decide il listino*. Se il listino propone delle voci, sono già nel totale e il riquadro le nomina. Mezzo e altre voci si aggiungono nella maschera completa.
- **Check-in diretto** ha solo **Continua nella maschera completa**: servono i documenti degli ospiti.

### Spostare un soggiorno in un'altra camera

1. Trascina la barra sulla riga della nuova camera.
2. Leggi il riepilogo in *Confermi lo spostamento?*
3. Premi **Sposta**: la barra resta nella nuova camera.

La domanda dice anche che cosa succede al prezzo:

| Dove la sposti | Prezzo |
|---|---|
| Stessa tipologia, stesse date | Non cambia |
| Camera di un'altra tipologia | Resta quello della tipologia prenotata |
| Piazzola di un'altra categoria | Si rifà: leggi *Il totale passa da … a …* |
| Altre date o altra categoria, in piazzola | Se i totali sono due, dopo **Sposta** [scegli tu](prenotazione-piazzola-modifiche.md) |
| Un altro settore | Non si registra niente: [si continua nella schermata che si apre](settori.md) |

### Dare il numero a chi non ce l'ha

1. Trova la barra nella riga *Senza numero* della sua tipologia.
2. Trascinala su una camera o piazzola libera.
3. Premi **Sposta**.

Per molte piazzole insieme è più veloce [Assegna piazzole](assegna-piazzole.md).

### Allungare o accorciare un soggiorno

1. Trascina il bordo della barra fino alla nuova data.
2. Rispondi alla domanda *Confermi le nuove date?*
3. Compare *Nuove date di &lt;ospite&gt;* e il prezzo è ricalcolato.

### Chiudere una camera per un allotment

1. Trascina il mouse sulle notti da chiudere.
2. Scegli **Blocca per allotment**.
3. Scegli l'allotment in **Allotment su camere**.
4. Premi **Salva**: la camera non si vende più in quelle notti.

### Mettere una camera fuori servizio

1. Clicca il numero della camera.
2. Premi **Fuori servizio**.
3. Scrivi la prima e l'ultima notte in **Dalla notte del** e **Alla notte del**, e il **Motivo**. Senza la seconda data la camera resta fuori
   servizio finché non la rimetti in servizio.
4. Premi **Metti fuori servizio**. In quelle notti la camera è a righe rosa e non si prenota; prima e dopo si vende come sempre.

Se nel periodo c'è già una prenotazione o un ospite, il programma dice quale: spostalo in un'altra camera e ripeti. Se la camera è occupata,
la prima data proposta è il giorno in cui l'ospite parte.

Per finire prima, apri la scheda della camera e premi **Rimetti in servizio** accanto al periodo. Le notti già passate restano segnate.

### Trovare un ospite

1. Scrivi il nome dell'ospite, il numero della prenotazione o quello della camera in *Cerca ospite o camera*.
2. Premi ++enter++: si apre il primo risultato. Con il numero esatto di una camera si apre la scheda della camera.

Per una piazzola scrivi *2*, *p 2*, *p2* o *piazzola 2*; per un alloggio del villaggio *2*, *b 2*, *b2* o *bungalow 2*. Se una camera e una piazzola hanno lo stesso numero, con il solo *2* si apre
quella del settore che stai guardando. Nella griglia la piazzola 2 è scritta *P 2* e il bungalow 101 *B 101*: la
sigla del villaggio si sceglie in [Camere e tipologie](../configurazione/camere-e-tipologie.md).

### Inviare la conferma all'ospite

1. Clicca la prenotazione e premi **Invia conferma**.
2. Controlla l'indirizzo nel campo **A** e il testo.
3. Invia: l'ospite riceve l'email con il voucher in PDF.

### Stampare il Tableau

1. Scegli il settore da stampare e, con **Visualizza**, se includere gli ospiti già partiti.
2. Premi **Stampa**.
3. Indica **Dal** e **Al**, al massimo 62 giorni.
4. Conferma: si apre il PDF *TABLEAU GENERALE*, in A4 orizzontale.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La camera &lt;numero&gt; è già occupata da &lt;ospite&gt; in quelle date* | Le notti scelte non sono tutte libere | Scegli un'altra camera o altre date |
| *La camera &lt;numero&gt; è fuori servizio*, con le date e il motivo se ci sono | La camera è tolta dalla vendita in quelle notti | Rimettila in servizio dalla sua scheda, o scegline un'altra |
| *La camera &lt;numero&gt; è già fuori servizio dal &lt;data&gt; al &lt;data&gt;* | Il periodo che scrivi si sovrappone a un altro | Cambia le date, o rimetti prima in servizio la camera |
| *Il fuori servizio finisce prima di cominciare: controlla le date* | Le due date sono invertite | Correggile |
| *La camera &lt;numero&gt; è occupata la notte del &lt;data&gt; (&lt;movimento&gt;)* | Nel frattempo la camera è stata presa, anche da un'altra postazione | Scegli un'altra camera |
| *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; è bloccata: togli il blocco per cambiare camera.* (o *piazzola*) | La camera è promessa al cliente | Apri la prenotazione e togli il blocco |
| *Tipologia &lt;codice&gt; esaurita la notte del &lt;data&gt;: &lt;n&gt; camere impegnate su &lt;n&gt;* | Le prenotazioni della tipologia hanno raggiunto le camere esistenti | Cambia date o tipologia, oppure sposta altre prenotazioni |
| *Forzare l’overbooking?* | Un arrivo supera le camere della tipologia | Conferma solo se sai come sistemare gli ospiti |
| *Tipologia: &lt;tipologia&gt; → &lt;tipologia&gt;, il prezzo resta quello di &lt;tipologia&gt;* | Stai spostando una prenotazione su una camera di un'altra tipologia | Leggi il totale e conferma |
| *La camera è di un'altra tipologia: il prezzo resta quello di prima* | Come sopra, per un ospite già arrivato | Conferma se va bene |
| *Categoria: &lt;categoria&gt; → &lt;categoria&gt;, il prezzo si rifà* / *Il totale passa da &lt;importo&gt; a &lt;importo&gt;* | Stai spostando su una piazzola di un'altra categoria | Conferma solo se il nuovo totale va bene al cliente |
| *Ci sono due prezzi: scegli subito dopo quale vale* | In piazzola, con le date o la categoria nuove i totali sono due | Premi **Sposta**, poi scegli |
| *Il prezzo nuovo adesso non si riesce a leggere: dopo lo spostamento controllalo nella prenotazione* | Il servizio non ha risposto sul prezzo | Puoi spostare lo stesso, poi apri la prenotazione |
| *Cambia settore: il prezzo si rifà, mezzo e voci si tolgono. Da qui non si registra niente: controlli il totale e salvi.* | Stai portando un soggiorno in un altro settore | Scegli che cosa spostare e premi **Continua** |
| *&lt;Alloggio&gt; e le date vengono dal tableau: controlla il prezzo e salva.* | La scheda si è aperta già compilata, ma non è salvata | Controlla e premi **Salva** |
| *Per togliere il numero apri la prenotazione.* | Hai trascinato la barra su *Senza numero* | Toglilo dalla scheda |
| *Per cambiare categoria apri la prenotazione, oppure trascinala su un alloggio.* | Hai trascinato una prenotazione senza numero sulla riga *Senza numero* di un'altra categoria | Trascinala su un alloggio, o cambia categoria dalla scheda |
| *Nessuna camera libera per tutto il soggiorno* | **Cambia camera** non trova camere libere in tutte le notti | Usa [Sostituzione camera](sostituzione-camera.md) o [Trasferimento ospiti](trasferimento-ospiti.md) |
| *&lt;Prenotazione o arrivo&gt; è stato modificato da &lt;utente&gt; dopo che l'hai aperto: ricaricalo* | Un altro utente l'ha cambiato nel frattempo | Riapri il Tableau e ripeti |
| *Annullare la prenotazione?* | Hai scelto **Annulla** | Premi **Annulla la prenotazione** per procedere |
| *Liberare la camera?* | Hai scelto **Libera la camera**: le notti tornano in vendita | Conferma se l'allotment non serve più |
| *Nessun ospite trovato* | La ricerca non corrisponde a nessun soggiorno | Controlla il testo |
| *«PA2» può essere Palazzina 2 o Piazzola A2: scrivi «PA 2» o «P A2».* | Quello che hai scritto indica più di un alloggio | Scrivilo con lo spazio, come dice il messaggio |
| *Scrivi il cognome dell'ospite* | Hai premuto **Salva** senza cognome | Compila **Cognome** |
| *Mancano le date: la partenza viene dopo l'arrivo.* | Date vuote o invertite nel riquadro | Correggile |
| *La prenotazione non è salvata: quello che hai scritto è ancora nel riquadro.* | Non hai scelto l'ospite, o non hai confermato il totale | Premi di nuovo **Salva** |
| *La prenotazione non è salvata. &lt;motivo&gt;. Puoi continuare nella maschera completa.* | Il prezzo non si calcola | Correggi, oppure **Continua nella maschera completa** e scrivi il prezzo |
| *Non si sa se è stata registrata* / *Il servizio non ha risposto dopo l'invio: può averla registrata oppure no.* *Prima di salvarla di nuovo controlla l'elenco delle prenotazioni. Quello che hai scritto resta qui.* | La rete è caduta dopo **Salva** nel riquadro. Il Tableau si rilegge | Guarda se la barra è comparsa. Premendo ancora **Salva** compare *Forse è già registrata*: **Ho controllato: registra** solo se non c'è |
| *Conferma il totale* / *Il totale è cambiato* | Il totale non era ancora a video, o il listino è appena cambiato | **Salva a &lt;importo&gt;**, o **Non salvare** |
| *Con &lt;voci&gt;, che il listino propone: per toglierle continua nella maschera completa.* | In piazzola, voci già comprese nel totale | Niente, se il cliente le vuole |
| *L'arrivo si registra nella maschera completa, con i documenti degli ospiti.* | Hai scelto **Check-in diretto** | **Continua nella maschera completa** |
| *Il riquadro è compilato* / *Quello che hai scritto per &lt;ospite&gt; non è registrato: chiudendo il riquadro va perso.* | Hai aperto altro, o premuto ++esc++, con il riquadro compilato | **Torna al riquadro**, o **Chiudi il riquadro** |
| *C'è una prenotazione lasciata a metà* / *C'è un arrivo lasciato a metà* | Nella maschera completa ce n'era già una non salvata | **Riprendi**, o **Comincia da capo** e quella va persa. Riprendendo, quello che hai scritto resta nel riquadro |
| *Piazzola &lt;numero&gt; non è del tutto adatta: &lt;motivo&gt;* | Nella domanda *Confermi lo spostamento?*: il mezzo o le persone non vanno bene per quel posto | Conferma solo se per te va bene |
| *Scegli l'allotment su camere* | Manca l'allotment da abbinare alla chiusura | Sceglilo dall'elenco |
| *Non c’è nessun allotment su camere: crealo da Agenzie › Camere su allotment* | L'archivio è vuoto | Crea l'allotment in [Camere su allotment](../configurazione/camere-su-allotment.md) |
| *L'ospite non ha un indirizzo email in archivio: scrivilo nel campo A.* | Manca l'email nella scheda dell'ospite | Scrivi l'indirizzo nel campo **A** |
| *Voucher non allegato: &lt;motivo&gt;* | Il PDF non è stato preparato | Leggi il motivo; puoi inviare l'email anche senza allegato |
| *La fine del periodo è prima dell'inizio* | Le date della stampa sono invertite | Correggi **Dal** e **Al** |
| *Si stampano al massimo 62 giorni alla volta.* | Il periodo di stampa è troppo lungo | Dividi la stampa in più periodi |
| *Piazzole dei contratti non aggiornate: controlla prima di assegnare* | Le piazzole a contratto non si sono lette: una potrebbe sembrare libera | Rileggi il Tableau: l'avviso si toglie da solo quando la lettura riesce |

## Note

- Gli ospiti già partiti non si spostano.
- I contratti stagionali non contano in **Arrivano**, **Partono** e **In casa**. Nella scheda della piazzola leggi **Contratto** e fino a quando.
- **Partono** comprende chi ha già fatto il check-out; **In casa** è chi resta anche stanotte.
- **Totale da listino** nel riquadro della nuova prenotazione resta vuoto (—) se il prezzo non si può calcolare: sotto leggi il motivo.
- **Check-out e conto** e **Addebiti** aprono il conto dell'ospite scelto, se è in casa.
- ++esc++ chiude la scheda laterale e toglie le evidenziazioni.

## Vedi anche

- [Prenotazione](prenotazione.md)
- [Arrivo](arrivo.md)
- [Disponibilità](disponibilita.md)
- [Hotel, villaggio e campeggio insieme](settori.md)
- [Situazione del giorno](situazione-del-giorno.md)
- [Camere su allotment](../configurazione/camere-su-allotment.md)
- [Contratti stagionali](contratti-stagionali.md)
