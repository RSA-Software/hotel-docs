---
title: Scheda della prenotazione
description: "Inserire e modificare una prenotazione: soggiorno, ospite, prezzo pattuito, prezzo di ogni notte, caparra e conferma."
percorso: Prenotazioni ▸ Prenotazioni ▸ Nuovo o Modifica
pagina: PrenotazioniEdit.vue
---

# Scheda della prenotazione

Contiene tutto quello che riguarda una prenotazione: date, camera, ospite, persone, prezzo, caparra, agenzia, transfer e note.

Per tenda, camper, roulotte e furgone la scheda è un po' diversa: vedi [Prenotare una piazzola](prenotazione-piazzola.md).

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ Prenotazioni, poi **Nuovo** oppure doppio clic su una riga
    - **Quando si usa:** per registrare una richiesta, cambiarla, concordare il prezzo, inviare la conferma

---

## A cosa serve

Una coppia chiede una matrimoniale in mezza pensione dal 10 al 17 luglio. Scrivi le date, scegli camera, trattamento e ospite: il prezzo si calcola da solo e vedi quanto costa ogni notte. Se concordi 90 € per l'ultima notte, scrivi l'importo su quella notte.

Con il salvataggio il prezzo diventa **pattuito**: resta quello anche se poi cambi il listino. Se invece cambi date, camera o persone il prezzo si rifà: leggi il totale prima di salvare.

## Prima di cominciare

- Le [camere e tipologie](../configurazione/camere-e-tipologie.md)
- I [trattamenti](../configurazione/trattamenti.md)
- Un listino con i prezzi del periodo: [Listini nuovi](../configurazione/listini-nuovi.md) o [Listino prezzi](../configurazione/listino-prezzi.md)
- Se servono: [Supplementi](../configurazione/supplementi.md), [Sconti](../configurazione/sconti.md), [Agenzie](../configurazione/agenzie.md), [Convenzioni](../configurazione/convenzioni.md), [Allotment](../configurazione/allotment.md)

## La schermata

![Scheda della prenotazione](../assets/img/front-office/prenotazione.png)

- **Che cosa prenoti?** Solo in una prenotazione nuova, se hai più settori: **Camera**, il nome degli alloggi del villaggio o **Piazzola**. Scelta la camera compaiono le tipologie.
- **Testata:** ospite, camera, date, notti e stato; accanto **Quota cliente**, **Quota agenzia**, **Totale**, **Caparra** e **Saldo**. Finché il prezzo non c'è si legge *Da calcolare*.
- **Striscia della multipla:** compare se la camera fa parte di una prenotazione con più camere; con **Apri** la vedi tutta.
- **Generale:** soggiorno, dati della prenotazione, camera e trattamento, ospite e persone.
- **Prezzo e conto:** come si calcola il prezzo, il dettaglio notte per notte, supplementi, totali e caparra.
- **Agenzia e gruppo**, **Transfer e garanzia**, **Note:** gli altri dati.
- **Documenti:** le stampe e gli invii più usati.

## Campi e indicatori

**Generale**

| Elemento | Descrizione |
|---|---|
| **Arrivo**, **Notti**, **Partenza** | Obbligatori. La partenza segue l'arrivo. Se hai anche un campeggio resta vuota finché non la scrivi, e in testata si legge *partenza da scrivere* |
| **Inizio con** | Il primo pasto: Niente, Colazione, Pranzo o Cena |
| **Prenotata il** | Il giorno in cui la prenotazione è stata registrata: vedi le Note |
| **Waiting** | **Sì** se è un'opzione da confermare, **No** se è confermata |
| **Opzione fino al** | La scadenza dell'opzione |
| **Camera** | La camera assegnata. Si può lasciare vuota e scegliere solo la tipologia |
| **Tipologia** | Se scegli la camera si prende la sua |
| **Trattamento** | Obbligatorio |
| **Disposizione** | Come preparare la camera |
| **Blocco trasferimento camera** | La camera promessa non si può cambiare finché il blocco resta attivo: né da questa scheda, né trascinando nel [Tableau](tableau.md), né dalla [Sostituzione camera](sostituzione-camera.md). Date, persone e resto si cambiano |
| **Ospite** | Obbligatorio. **Telefono** ed **Email** arrivano dall'archivio [Ospiti](../configurazione/ospiti.md) e qui non si cambiano |
| **Adulti**, **Ragazzi**, **Bambini**, **Infant** | Quante persone dormono nella camera |
| **Ragazzo**, **Bambino**, **Infant** con il numero | L'età di ognuno. *Facoltativa: con l'età il listino usa la fascia giusta.* |

**Prezzo e conto**

| Elemento | Descrizione |
|---|---|
| **Listino**, **Stagionalità** | Da dove si prende il prezzo. In una prenotazione nuova, se li lasci vuoti, valgono il listino della ditta e la stagionalità che comprende l'arrivo |
| **Calcola come tipologia** | Fa pagare la camera come se fosse di un'altra tipologia |
| **Sconto** | Uno sconto dell'archivio |
| **% sconto**, **Sconto in valore** | Uno sconto scritto per questa prenotazione |
| **Conto manuale** | Il listino non si usa più: scrivi tu **Quota cliente** e **Quota agenzia** |
| **Come si arriva al totale** | Il prezzo di ogni notte con il suo periodo (o *scritto a mano*), quello che è già compreso, i supplementi e gli sconti |
| **1° … 4° supplemento** | I supplementi da aggiungere |
| **Quota agenzia**, **Quota cliente** | Quanto paga ognuno. Si scrivono solo con **Conto manuale** |
| **Totale**, **Saldo** | Calcolati. Il saldo è il totale meno la caparra |
| **Caparra** | L'importo ricevuto |
| **Ricevuta della caparra** | Il numero della ricevuta, oppure *Non stampata* |

**Agenzia e gruppo**

| Elemento | Descrizione |
|---|---|
| **Agenzia prenotante** | Chi ha fatto la prenotazione |
| **Agenzia pagante** | Chi paga la quota agenzia. Il suo listino e la sua convenzione entrano da soli; se manca, valgono quelli dell'agenzia prenotante |
| **Allotment** | La riserva di camere da cui si prende il posto |
| **Convenzione** | L'accordo che divide il prezzo fra agenzia e cliente |
| **Gruppo** | Il [gruppo](../configurazione/gruppi.md) di cui fa parte |
| **N. pratica** | Il riferimento dell'agenzia o del portale |

**Transfer e garanzia**

| Elemento | Descrizione |
|---|---|
| **All'arrivo**, **Alla partenza**, **Importo** | I trasferimenti richiesti e il loro costo |
| **Totale transfer** | La somma dei due |
| **Numero**, **Scadenza** | La carta di credito a garanzia. Del numero si vedono solo le ultime quattro cifre: vedi le Note |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Registra la prenotazione |
| **Elenco** | Torna alle [Prenotazioni](prenotazioni.md) |
| **Check-in** | Apre un arrivo nuovo con questi dati |
| **Aggiungi camera** | Un'altra camera per la stessa famiglia o lo stesso gruppo: nasce una [prenotazione con più camere](prenotazione-piu-camere.md) |
| **Disponibilità** | Apre la [Disponibilità](disponibilita.md) |
| **Ricalcola il prezzo** | Confronta il prezzo pattuito con quello del listino di oggi e, se vuoi, lo sostituisce |
| **Stampa la ricevuta della caparra** | Non disponibile: il programma non emette ricevute fiscali |

In **Altri** (++f7++) trovi anche:

| Comando | Effetto |
|---|---|
| **Invia la conferma** | Prepara l'email per l'ospite con il voucher allegato |
| **Stampa voucher** | Stampa il voucher |
| **Estratto conto agenzia** | Stampa l'estratto conto dell'agenzia |
| **Ricevuta CNP all'agenzia** | Emette il documento per la quota che l'agenzia deve pagare |
| **Duplica** | Prepara una prenotazione uguale, senza ospite, camera, caparra, pratica, transfer e note |
| **Rileggi la prenotazione** | Prende le modifiche salvate da un collega e tiene le tue, ancora da salvare |
| **Cambia alloggio da una data** | Solo se hai un campeggio: vedi [Cambiare alloggio da una data](cambiare-alloggio.md) |
| **Unisci ad altre prenotazioni** | La mette insieme ad altre già registrate |
| **Disponibilità per tipologia**, **Situazione del giorno** | Aprono le schermate corrispondenti |
| **Storico modifiche** | Chi ha cambiato la prenotazione, quando, e com'era prima |
| **No show** | L'ospite non si è presentato: la prenotazione si chiude e la camera torna libera |
| **Annulla per scadenza** | Chiude un'opzione non confermata in tempo |
| **Annulla la prenotazione** | La annulla: resta in archivio e la camera torna libera |

## Come si fa

### Inserire una prenotazione

1. Da **Prenotazioni** premi **Nuovo**.
2. Scrivi **Arrivo** e **Notti**, oppure **Partenza**.
3. Scegli **Camera**, oppure solo **Tipologia** se la camera la assegnerai dopo.
4. Scegli **Trattamento** e **Ospite**.
5. Scrivi quante persone sono e, se ci sono ragazzi o bambini, la loro età.
6. Controlla il prezzo in **Prezzo e conto** e scrivi la **Caparra**, se l'hai ricevuta.
7. Premi **Salva**: compare *Prenotazione n. &lt;numero&gt;/&lt;anno&gt; salvata* e la testata riporta il numero.

Nei campi d'archivio puoi cercare per codice o descrizione: l'elenco mostra fino a dieci voci e ++enter++ sceglie la prima.

Nel campo **Camera** puoi scrivere *2*, oppure la sigla o il nome: *b 2*, *b2*, *bungalow 2*. Se una camera e un alloggio del villaggio
hanno lo stesso numero, *2* da solo prende la camera dell'hotel. Se quello che scrivi indica due alloggi, per esempio *PA2* quando
ci sono *Palazzina 2* e la piazzola *A2*, l'elenco resta aperto con tutti e due e scegli tu; se esci senza scegliere il campo
resta vuoto e un avviso ti dice come scrivere.

### Confermare il totale

Il programma non registra mai un totale che non hai visto. Premendo **Salva** può comparire una domanda:

| Domanda | Perché | Che cosa premere |
|---|---|---|
| *Conferma il totale* | Hai premuto **Salva** prima che il prezzo si vedesse | **Salva a &lt;importo&gt;**, oppure **Non salvare** |
| *Il totale è cambiato* | In una prenotazione nuova, mentre scrivevi qualcuno ha modificato il listino: leggi il totale di prima e quello di adesso | **Salva a &lt;importo&gt;** se va bene al cliente, oppure **Non salvare** |
| *Il prezzo non è stato calcolato* | Il servizio non ha risposto, o al listino manca qualcosa | **Riprova**, oppure **Non salvare** |

Finché non confermi non è registrato niente. Con **Non salvare** resti sulla scheda, con quello che avevi scritto. In una prenotazione già registrata *Conferma il totale* non compare se il totale è lo stesso.

### Quando il servizio non risponde

Se la rete cade mentre salvi, il programma non può sapere se la prenotazione è stata registrata. Lo dice con *Non si sa se è stata registrata* e **non la rimanda da solo**.

1. Chiudi il messaggio. Quello che hai scritto resta.
2. Se la prenotazione è **nuova**, cercala nell'elenco delle prenotazioni. Se c'era già, il programma la rilegge: guarda se ci sono le tue modifiche.
3. Se manca, premi di nuovo **Salva**. Per una prenotazione nuova compare *Forse è già registrata*: premi **Ho controllato: registra**.
4. Se invece c'è, premi **Non registrare** e continua da quella dell'elenco.

### Registrare un'opzione

1. Compila la prenotazione.
2. In **Waiting** scegli **Sì**.
3. In **Opzione fino al** scrivi la scadenza.
4. Premi **Salva**: lo stato diventa **Opzione** e la prenotazione compare in [Opzioni in scadenza](opzioni-in-scadenza.md).

### Cambiare il prezzo di una notte

1. Apri **Prezzo e conto**.
2. In **Come si arriva al totale** clicca l'importo della notte.
3. Scrivi il prezzo e premi ++enter++; con ++esc++ lasci quello di prima.
4. Premi **Salva**: la notte risulta *scritto a mano* e il totale è aggiornato.

Per tornare al listino premi la freccia **Rimetti il prezzo del listino** accanto alla notte.

### Completare le notti senza prezzo

1. Leggi l'avviso in **Come si arriva al totale**: dice che cosa manca, per esempio *Una notte chiusa o senza prezzo: &lt;data&gt;*.
2. Premi **Scrivi il prezzo** sulle notti indicate e scrivi l'importo.
3. Quando non ne manca nessuna compare il totale e puoi salvare.

### Aggiornare il prezzo al listino di oggi

1. Salva le modifiche in sospeso.
2. In **Prezzo e conto** premi **Ricalcola il prezzo**.
3. Confronta notte per notte il prezzo di adesso e quello nuovo.
4. Premi **Usa &lt;importo&gt;**: compare *Prezzo ricalcolato*. Le notti scritte a mano restano come sono.

### Scrivere un totale concordato

1. In **Prezzo e conto** spunta **Conto manuale**.
2. Scrivi **Quota cliente** e, se paga anche un'agenzia, **Quota agenzia**.
3. Premi **Salva**: il totale è quello che hai scritto e il listino non lo cambia più.

### Inviare la conferma

1. Salva la prenotazione.
2. Premi **Invia la conferma**: la finestra dell'email si apre con testo e voucher già pronti.
3. Controlla l'indirizzo nel campo **A** e il testo.
4. Invia: in fondo alle note si aggiunge una riga con destinatario, data e utente.

### Il voucher

Si stampa con **Stampa voucher** e parte da solo con la conferma.

- **In testa** ci sono nome, indirizzo, partita IVA e telefono della [ditta](../configurazione/ditte.md): controlla che siano giusti.
- **La caparra** è confermata solo se nella prenotazione c'è una **Caparra**.
- **Per una piazzola** parla di campeggio e di piazzola, con la categoria, il mezzo e la sua lunghezza. Il **numero** è scritto solo se la prenotazione è **Bloccata** su quella piazzola.

!!! info "Se la tua ditta ha un voucher personalizzato"

    Vale il tuo, e non cambia da solo: per una piazzola può scrivere ancora «Hotel» e il trattamento, senza il mezzo, e confermare una caparra che non c'è. Se hai un campeggio chiedi all'assistenza di aggiornarlo.

    Se il programma lavora sugli archivi di HotWin (c-tree), si stampano i modelli di HotWin: in testa hanno i dati della ditta (niente, se due ditte dell'archivio hanno la stessa città), ma il testo per la piazzola e per la caparra resta quello di prima.

### Salvare quando un collega l'ha già cambiata

1. Premi **Salva**: compare la domanda *L'ha salvata un altro*.
2. Premi **Rileggi**. Vedi le sue modifiche; quello che avevi scritto tu è ancora nei campi, e un avviso elenca quali.
3. Se avete cambiato tutti e due lo stesso campo, resta il tuo e un secondo avviso lo nomina: controlla qual è giusto.
4. Premi di nuovo **Salva**.

Con **Non adesso** resti sulla scheda senza salvare. Il programma rilegge da solo anche quando torni su una linguetta lasciata aperta.

### Unire prenotazioni già registrate

1. In **Altri** scegli **Unisci ad altre prenotazioni**.
2. Cerca per ospite, numero, camera o agenzia e spunta quelle da unire. Ci sono solo le prenotazioni attive che non fanno già parte di una multipla.
3. Premi **Unisci**: compare *Prenotazioni unite*. Ognuna tiene date, prezzo e caparra.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Mancano: arrivo, partenza, camera o tipologia, trattamento, ospite.* | Mancano i dati elencati nel messaggio | Compilali e salva di nuovo |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | Il testo scritto non corrisponde a niente in archivio. Non è stato salvato niente | Scegli con ++f4++, o svuota il campo |
| *La data della prenotazione non può essere futura* | **Prenotata il** è dopo oggi | Scrivi oggi o un giorno passato |
| *La camera &lt;numero&gt; è occupata la notte del &lt;data&gt; (…)* | In quella notte c'è un'altra prenotazione, un arrivo o una chiusura, indicati fra parentesi | Scegli un'altra camera o altre date |
| *Tipologia &lt;codice&gt; esaurita la notte del &lt;data&gt;: &lt;n&gt; camere impegnate su &lt;n&gt;* | Non ci sono più camere di quella tipologia | Cambia tipologia o date |
| *La camera &lt;numero&gt; è di tipologia &lt;codice&gt;, non &lt;codice&gt;* | Camera e tipologia non corrispondono | Correggi la tipologia; per il solo prezzo usa **Calcola come tipologia** |
| *«&lt;categoria&gt;» è del campeggio, ma c'è già «Camera &lt;numero&gt;»: per prenotare una piazzola svuota il campo Camera.* | Hai scelto una categoria del campeggio, ma comanda la camera già scelta | Svuota **Camera** |
| *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; è bloccata: togli il blocco per cambiare camera* | È spuntato **Blocco trasferimento camera** | Togli la spunta e ripeti |
| *Nessun alloggio ha il numero &lt;numero&gt;.* | Il numero scritto in **Camera** non esiste | Controllalo, o scegli dall'elenco |
| *«PA2» può essere Palazzina 2 o Piazzola A2: scrivi «PA 2» o «P A2».* | Quello che hai scritto indica più di un alloggio | Scrivilo con lo spazio, come dice il messaggio |
| *Non riesco a leggere le camere: il numero &lt;numero&gt; non vale. Riprova.* | Il servizio non ha risposto e il campo è rimasto vuoto | Controlla la rete e riscrivi il numero |
| *La camera &lt;numero&gt; non è più in uso: scegline un'altra* | La camera è stata tolta dall'uso | Scegli un'altra camera |
| *Allotment &lt;numero&gt; esaurito per &lt;tipologia&gt; la notte del &lt;data&gt;* | La riserva è finita | Togli l'allotment o cambia date |
| *L'allotment &lt;numero&gt; è scaduto il &lt;data&gt;: le camere non prenotate sono tornate all'albergo. Togli l'allotment dalla prenotazione o sposta la scadenza* | La riserva dell'agenzia non vale più | Togli l'**Allotment**, o sposta la scadenza in [Allotment](../configurazione/allotment.md) |
| *Overbooking su &lt;tipologia&gt; dal &lt;data&gt;: usa camere riservate agli allotment* | La prenotazione è salvata, ma prende una camera tenuta per un'agenzia | Verifica con l'agenzia |
| *L'ha salvata un altro* / *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; è stata modificata da &lt;utente&gt; dopo che l'hai aperta. Rileggendola vedi le sue modifiche, e quello che hai scritto tu resta nei campi: poi salvi di nuovo.* | Un collega l'ha salvata prima di te | **Rileggi**, controlla e salva |
| *Prenotazione riletta. Da salvare restano le tue modifiche: &lt;campi&gt;.* | La rilettura è riuscita | Controlla e salva |
| *Intanto anche &lt;utente&gt; ha cambiato: &lt;campi&gt;. È rimasto quello che hai scritto tu: controlla.* | Avete scritto lo stesso campo | Decidi qual è giusto, poi salva |
| *Qualcosa non si può tenere* / *Come l'ha salvata &lt;utente&gt;, nella prenotazione non c'è più posto per: &lt;campi&gt;. Rileggendo si perdono.* | Il collega ha cambiato alloggio o tipo di conto | **Tieni la mia** per non perderli, o **Rileggi lo stesso** |
| *La prenotazione non si è riletta: qui c'è ancora quello che avevi. Riprova fra poco.* | Il servizio non ha risposto | Le tue modifiche sono nei campi: riprova |
| *Il prezzo non si può calcolare. &lt;motivo&gt;. Scrivi a mano il prezzo delle notti che mancano, oppure usa «Conto manuale»* | Il listino non copre tutto il soggiorno | Scrivi i prezzi mancanti o completa il listino |
| *Il listino &lt;codice&gt; &lt;stagione&gt; è ancora in preparazione e non dà prezzi: attivalo da Listini* | Il listino non è attivo | Attivalo da [Listini nuovi](../configurazione/listini-nuovi.md) |
| *Il listino &lt;codice&gt; &lt;stagione&gt; è tornato in preparazione, ma questo soggiorno lo usava già: il prezzo è calcolato da lì, controllalo* | Il listino con cui avevi fatto il prezzo è di nuovo in preparazione. Il salvataggio è permesso | Controlla il prezzo, oppure riattiva il listino da [Listini nuovi](../configurazione/listini-nuovi.md) |
| *Il listino avverte: &lt;testo&gt;* | Il soggiorno non rispetta una regola del listino, per esempio le notti minime. Il salvataggio è permesso | Decidi se accettarlo |
| *Per il listino chi ha &lt;n&gt; anni è nella fascia «&lt;nome&gt;»: le persone sono state corrette* | L'età scritta appartiene a un'altra fascia | Controlla adulti, ragazzi, bambini e infant |
| *Il listino &lt;codice&gt; &lt;stagione&gt; è del campeggio: non vale per &lt;alloggio&gt;. Scegli un listino degli alloggi o usa «Conto manuale»* | Hai scelto un [Listino piazzole](../configurazione/listino-piazzole.md) per una camera | Scegli un listino delle camere |
| *Il listino di questo soggiorno non c'è più: scegline un altro o usa «Conto manuale»* | Il listino è stato eliminato | Scegli un altro listino |
| *Arrivo del &lt;data&gt; prima dell'esercizio &lt;anno&gt;* | L'arrivo è in un anno precedente a quello di lavoro | Correggi la data |
| *Partenza del &lt;data&gt; oltre il 31/12/&lt;anno&gt;* | Si può prenotare fino a tre anni dopo quello di lavoro | Correggi la data |
| *Salva prima la prenotazione.* | Il comando vale solo per una prenotazione registrata | Premi **Salva** e riprova |
| *Salva prima le modifiche alla prenotazione.* | Vuoi ricalcolare il prezzo con modifiche in sospeso | Premi **Salva** e riprova |
| *Il prezzo è già quello del listino di oggi.* | Non c'è differenza | Niente |
| *L'ospite non ha un indirizzo email in archivio: scrivilo nel campo A.* | Manca l'email | Scrivila, e aggiungila anche in [Ospiti](../configurazione/ospiti.md) |
| *Voucher non allegato: &lt;motivo&gt;* | Il voucher non si è potuto preparare | Puoi inviare l'email senza, o riprovare |
| *Conferma il totale* / *Il totale è &lt;importo&gt;. Non è ancora registrato niente.* | Il totale non era ancora a video | Leggilo, poi **Salva a &lt;importo&gt;** o **Non salvare** |
| *Non si sa se è stata registrata* / *Il servizio non ha risposto dopo l'invio: può averla registrata oppure no.* *Prima di salvarla di nuovo controlla l'elenco delle prenotazioni. Quello che hai scritto resta qui.* | La rete è caduta dopo l'invio di una prenotazione nuova | Cercala nell'elenco prima di premere ancora **Salva** |
| *Non si sa se è stata registrata* / *… La prenotazione si rilegge: controlla se ci sono le tue modifiche. Quello che hai scritto resta nei campi.* | Lo stesso, modificando una prenotazione | Controlla, e salva di nuovo solo se le modifiche mancano |
| *Forse è già registrata* / *L'ultima volta il servizio non ha risposto, e la prenotazione può essere già stata registrata. Controlla prima l'elenco delle prenotazioni: registrandola ancora potresti averla due volte.* | Hai premuto di nuovo **Salva** | **Ho controllato: registra** solo se nell'elenco non c'è; altrimenti **Non registrare** |
| *Il totale è cambiato da &lt;importo&gt; a &lt;importo&gt;: il listino è stato modificato. Non è ancora registrato niente.* | Il listino è cambiato mentre scrivevi | Avvisa il cliente, poi **Salva a &lt;importo&gt;** o **Non salvare** |
| *Il totale registrato è &lt;importo&gt;, non &lt;importo&gt; come avevi confermato: il listino è cambiato mentre salvavi.* | La prenotazione è già salvata, con un altro totale | Controlla il prezzo e avvisa il cliente |
| *&lt;motivo&gt; La prenotazione non è salvata. Riprova, oppure scrivi gli importi con «Conto manuale».* | Il prezzo non si è calcolato | **Riprova**, o **Non salvare** e correggi |
| *C'è una prenotazione lasciata a metà* | Ne stai cominciando una, anche dal Tableau, e un'altra non è salvata | **Riprendi** per finirla; **Comincia da capo** e quella va persa |
| *Quello che hai scritto nel tableau è ancora nel suo riquadro.* | Hai premuto **Riprendi** | Finisci questa, poi torna al Tableau |
| *&lt;Ospite&gt; non è ancora nella prenotazione: scegli l'ospite o crealo dal suo campo.* | Hai chiuso la ricerca senza scegliere | Sceglilo nel campo **Ospite** |
| *Le note della prenotazione sono piene: l'invio non è stato annotato* | L'email è partita, ma non c'è posto nelle note | Accorcia le note |
| *La conferma si invia solo per le prenotazioni attive.* | È arrivata o chiusa | Niente |
| *La prenotazione non ha una quota agenzia.* | Hai chiesto la CNP, ma l'agenzia non paga niente | Controlla **Quota agenzia** |
| *Salva prima le modifiche alla prenotazione.* | Hai chiesto la CNP, un ricalcolo o un'altra camera con modifiche non salvate: varrebbero i dati registrati, non quelli a video | Salva e ripeti |
| *Manca l'agenzia che paga.* | Hai chiesto la CNP senza **Agenzia pagante** | Sceglila e salva |
| *La CNP n. &lt;numero&gt; è già stata emessa: ne emetti un'altra?* | Il documento esiste già | Premi **Emetti** solo se ne serve un altro |
| *Le ricevute fiscali non si emettono dal web: per il cliente c'è la fattura dal conto, per l'agenzia la CNP.* | Hai chiesto una ricevuta fiscale | Usa [Conto e partenza](conto-e-partenza.md) o la CNP |

## Note

!!! warning "Annullamento, no show e scadenza non si possono disfare"

    La prenotazione resta in archivio, ma non torna attiva. Se serve ancora, usa **Duplica**.

- **Ombrelloni, campi e sale.** Se la prenotazione ne ha, li vedi in **Risorse prenotate**. Annullandola si annullano anche quelli: vedi [Quando il soggiorno cambia](risorse-prenotazioni.md#quando-il-soggiorno-cambia).
- **Quando cambia il prezzo pattuito.** Una modifica del listino non tocca le prenotazioni già salvate. Il prezzo si rifà solo se cambi il soggiorno (date, camera o tipologia, trattamento, persone, età, listino), se premi **Ricalcola il prezzo** o se esegui il [Ricalcolo prenotazioni](ricalcolo-prenotazioni.md).
- **Allungare o accorciare il soggiorno in camera.** Il prezzo si rifà su tutte le notti con il listino di oggi; restano solo quelle scritte a mano. In piazzola è diverso: vedi [Quando la prenotazione in piazzola cambia](prenotazione-piazzola-modifiche.md).
- **Un'altra tipologia, stesso prezzo.** Se nel [Tableau](tableau.md) sposti la prenotazione su una camera di un'altra tipologia, **Calcola come tipologia** si compila da solo con quella prenotata, e il totale resta.
- **Il prezzo sullo schermo non è ancora registrato.** Si aggiorna mentre compili, ma vale solo dopo **Salva**.
- **Prenotazione multipla.** Se la camera ha uno sconto per famiglie, la sua parte resta nel prezzo: a ridividerlo fra tutte le camere è la [prenotazione con più camere](prenotazione-piu-camere.md).
- **Opzione confermata.** Metti **Waiting** a **No** e salva: da quel momento l'email è una conferma, anche se in **Opzione fino al** è rimasta la data.
- **Agenzia, listino e convenzione.** Un listino o una convenzione scelti da te non cambiano con l'agenzia. Se togli l'agenzia, i suoi se ne vanno con lei.
- **Storico modifiche.** Parte dal primo cambiamento dopo l'aggiornamento del programma. I dati della carta di credito non ci sono. Se la prenotazione viene eliminata si elimina anche il suo storico.
- **Data della prenotazione.** **Prenotata il** si può correggere, ma non può essere una data futura. Su una prenotazione già salvata il prezzo pattuito non cambia.
- **Carta di credito.** **Numero** e **Scadenza** si leggono soltanto. **Email dell'agenzia** resta vuota.

## Vedi anche

- [Prenotazioni](prenotazioni.md)
- [Prenotare una piazzola](prenotazione-piazzola.md)
- [Prenotazione con più camere](prenotazione-piu-camere.md)
- [Opzioni in scadenza](opzioni-in-scadenza.md)
- [Ricalcolo prenotazioni](ricalcolo-prenotazioni.md)
- [Scheda dell'arrivo](arrivo.md)
- [Listini nuovi](../configurazione/listini-nuovi.md)
