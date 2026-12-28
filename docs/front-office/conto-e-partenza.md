---
title: Conto e partenza
description: "Il conto della camera: addebiti, fattura, scontrino, corrispettivo non pagato dell'agenzia e check-out."
percorso: Ricevimento ▸ Conto e partenza
pagina: Conto.vue
---

# Conto e partenza

Il conto dell'ospite: controlli le voci, aggiungi gli extra, emetti fattura o scontrino e registri il check-out.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Conto e partenza**
    - **Quando si usa:** alla partenza dell'ospite e, durante il soggiorno, per gli addebiti

---

## A cosa serve

La camera 305 parte stamattina. Apri il suo conto, aggiungi due consumazioni del bar e stampi il preconto da far controllare. L'ospite vuole la fattura del soggiorno alla sua azienda e gli extra a parte: spunti le sole voci del soggiorno, scegli l'azienda come intestatario ed emetti la fattura. Poi emetti lo scontrino per gli extra e registri il check-out.

## Prima di cominciare

- L'ospite deve essere arrivato: vedi [Arrivo](arrivo.md).
- Gli extra si scelgono dalle [Voci di addebito](../configurazione/voci-di-addebito.md).
- Per la fattura serve l'intestatario in [Clienti](../configurazione/clienti.md).
- Per lo scontrino serve una stampante fiscale collegata, e il cliente deve pagare subito.

## La schermata

![Conto e partenza](../assets/img/front-office/conto-e-partenza.png)

### La scelta della camera

Sotto la domanda *Di chi facciamo il conto?* c'è una scheda per ogni camera occupata, con ospite, date e **Soggiorno**: è il prezzo del soggiorno, con l'eventuale caparra scritta a parte. Quanto resta da pagare, con extra e documenti già emessi, lo dice il conto. **Partono oggi** mostra solo le partenze di oggi, **Tutti in casa** tutte le camere. Se oggi non parte nessuno vedi subito tutte le camere. Con la ricerca *Camera o ospite* trovi un conto per nome dell'ospite, per numero o per sigla: *101*, *b 101*, *b101*, *bungalow 101*.

### Il conto

- **Riga in alto**: camera, ospiti, date, tipologia, trattamento, agenzia (o *Cliente diretto*), prenotazione e numero dell'arrivo. Se la camera fa parte di una prenotazione con più camere, qui è scritto chi paga, con il collegamento **Conto di tutte le &lt;numero&gt; camere**.
- **Il conto · spunta le voci da fatturare**: le voci divise in **Soggiorno** ed **Extra e addebiti**. I giorni uguali stanno su una riga sola.
- **Nuovo documento**: il tipo di documento, l'intestatario, il pagamento e il totale.
- **Documenti dell'arrivo**: i documenti già emessi.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Da fatturare**, **Tutte**, **Dettaglio importi** | Le voci ancora senza documento, tutte le voci, oppure la divisione fra cliente e agenzia |
| *Cliente*, *Agenzia*, *Misto* | Chi paga la voce. Se la voce è già in un documento ne compare il numero |
| **Totale soggiorno** | Il totale di tutte le voci |
| **A carico agenzia**, **A carico cliente** | La divisione del totale |
| **Voci spuntate** | Il totale delle voci scelte per il documento. All'apertura sono spuntate quelle interamente a carico del cliente |
| **Intestatario** | A chi è intestata la fattura (obbligatorio). Per lo scontrino diventa **Cliente (facoltativo)** |
| **Pagamento** | Proposto dalla scheda del cliente |
| **Sconto %** | Sconto sul documento. Non si applica all'imposta di soggiorno |
| **Incasso in prima nota** | Registra l'incasso insieme al documento. È già accesa con i pagamenti immediati e la puoi togliere; con gli altri è spenta: vedi sotto |
| **Fattura** | La fattura non ancora emessa a cui aggiungere le voci (solo con **Aggiungi**) |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Altro conto** | *Torna alla scelta della camera* |
| **Addebito** | *Aggiungi un addebito al conto* |
| **Preconto** | *Stampa il conto da far controllare all'ospite* |
| **Ricalcola** | Rifà le righe automatiche del conto dal listino |
| **Check-out** | *Registra la partenza* |
| **Apri l'arrivo** | Apre l'[arrivo](arrivo.md). Nel conto di più camere c'è **Apri la prenotazione** |
| **Tutte**, **Nessuna** | Spuntano o tolgono la spunta a tutte le voci |
| **Modifica**, **Elimina** | Sulle righe degli addebiti inseriti a mano e non ancora in un documento |
| **Fattura** | Prepara una fattura con *le voci spuntate* |
| **Scontrino** | Stampa lo scontrino *dalla cassa fiscale* |
| **Aggiungi** | Aggiunge le voci *a una fattura salvata* e non ancora emessa |
| **CNP agenzia** | Emette il *corrispettivo non pagato* per la quota dell'agenzia |
| **Emetti la fattura**, **Stampa lo scontrino**, **Aggiungi alla fattura**, **Emetti la CNP** (++f2++) | Conclude il documento scelto, dopo conferma |
| **PDF**, **Invia per email** | Aprono o inviano un documento già emesso |
| **Annulla il documento** | Annulla il documento: le voci restano legate al documento annullato |
| **Elimina** (su un documento annullato) | Cancella il documento: le sue voci tornano da fatturare |

## Come si fa

### Aggiungere un addebito

1. Apri il conto della camera.
2. Premi **Addebito**.
3. Scegli **Ospite**, **Data** e **Addebito**.
4. Controlla **Tipo** (**Extra** o **Trattamento**), **Descrizione**, **Quantità**, **Prezzo** e **Reparto**.
5. Conferma: compare *Addebito aggiunto al conto*.

### Leggere il conto di una piazzola

Il conto riporta il prezzo **pattuito**, senza rifarlo dal listino. Le voci sono raccolte in **Piazzola**, **Persone**, **Voci**, **Consumi** ed **Extra**. Ogni giorno ha una riga per la piazzola, una per ogni fascia di persone e una per ogni voce, tutte a nome dell'intestatario; un pacchetto ha una riga sola. Una voce aggiunta o tolta a metà soggiorno si paga solo nei suoi giorni.

- L'**imposta di soggiorno** è a parte e segue la tipologia di ogni ospite: chi è esente non ha righe. Nelle notti di piazzola vuota non si paga.
- La corrente a consumo sta fra i **Consumi**: le letture si scrivono da qui o dall'arrivo, vedi [Contatore della corrente](contatore-corrente.md).
- L'uscita in ritardo sta fra le **Voci**: vedi [Arrivo in piazzola](arrivo-piazzola.md).
- Con **Conto manuale** il totale delle righe è quello che hai scritto.
- Le voci già in un documento non cambiano: se il prezzo è cambiato, il conto aggiunge lo storno e la voce giusta.

### Stampare il preconto

1. Premi **Preconto**.
2. Scegli l'**Ospite** e le **Voci**: **Generale**, **Solo extra** o **Solo trattamento**.
3. Premi **Stampa**: si apre il PDF. Il preconto non è un documento fiscale.

### Emettere la fattura

1. Spunta le voci da fatturare.
2. In **Nuovo documento** scegli **Fattura**.
3. Scegli l'**Intestatario** e controlla **Pagamento** e **Sconto %**.
4. Premi **Emetti la fattura** e conferma.
5. Compare *Fattura n. &lt;numero&gt; emessa* e puoi premere **Apri il PDF**.

Per dividere il conto ripeti con le altre voci e un altro intestatario.

### Emettere lo scontrino

1. Spunta le voci pagate dall'ospite.
2. Scegli **Scontrino** e controlla **Pagamento** e **Incasso in prima nota**.
3. Premi **Stampa lo scontrino**.
4. Conferma: la cassa stampa lo scontrino e il programma lo registra.

La cassa registra lo scontrino come pagato: per questo **si emette solo se incassi subito**, con **Incasso in prima nota** accesa. Vanno bene contanti, carta e assegno; senza un pagamento scelto esce in contanti. Se il cliente paga dopo, o con un bonifico, emetti una fattura: la scadenza resta aperta.

Gli scontrini emessi in passato senza incasso si annullano e si eliminano come sempre.

### Emettere la CNP dell'agenzia

1. Apri il conto di un arrivo nato da una prenotazione con una quota a carico dell'agenzia.
2. Scegli **CNP agenzia**.
3. Controlla la **Quota agenzia** e premi **Emetti la CNP**.
4. Conferma: il documento compare fra quelli dell'arrivo.

### Registrare l'incasso, o lasciarlo alla scadenza

Fatture e scontrini emessi da qui creano le loro [scadenze](../adempimenti/scadenze.md). Se nascono pagate o da incassare lo decide **Incasso in prima nota**:

| Pagamento | La spunta | Che cosa succede |
|---|---|---|
| Contanti, carta, assegno, assegno circolare o contrassegno, in una rata sola e senza giorni di attesa | Accesa, la puoi togliere | L'incasso va in prima nota e la scadenza nasce già pagata |
| Gli stessi, se togli la spunta | Spenta | Solo fattura. La scadenza resta aperta: la incassi quando arrivano i soldi |
| Bonifico, RiBa, rimessa diretta (anche a vista) e pagamenti a termine | Spenta, non si può accendere | Solo fattura. La scadenza resta aperta finché non la incassi dallo scadenzario |
| Nessun pagamento scelto | Accesa, la puoi togliere | L'incasso va in prima nota; nello scadenzario non compare niente. Senza la spunta, solo fattura: resta da incassare e nello scadenzario non c'è |

Togli la spunta se il cliente dice che paga in contanti ma non ha ancora pagato.

**Rimessa diretta** non dice se il cliente ha già pagato: la scadenza nasce aperta e la chiudi quando paga davvero.

Lo scontrino senza un cliente non crea scadenze. Per i documenti emessi prima di questa versione le scadenze non si creano.

### Annullare o eliminare un documento già incassato

1. Premi **Annulla il documento**, oppure **Elimina** se è già annullato.
2. Se l'incasso era stato registrato all'emissione, leggi quanto è stato incassato e che cosa succede. Scegli **Annulla lo stesso** o **Elimina lo stesso** per procedere.
3. **Togli tu l'incasso** dalla [prima nota](../adempimenti/prima-nota.md) se hai restituito i soldi o se non vale più: il programma non lo toglie.

| | L'incasso in prima nota | La scadenza |
|---|---|---|
| Documento annullato | Resta | Resta pagata |
| Documento eliminato | Resta | Sparisce |

Se l'incasso è arrivato **dopo** l'emissione, dallo scadenzario o con una [distinta](../adempimenti/distinte.md), il documento non si annulla e non si elimina finché non togli quell'incasso.

### Fare il conto di più camere insieme

1. Apri il conto di una delle camere.
2. Clicca **Conto di tutte le &lt;numero&gt; camere**.
3. Controlla le voci già spuntate: dipendono da chi paga secondo la [prenotazione](prenotazione-piu-camere.md).
4. Emetti il documento.

In questo conto non si aggiungono né modificano addebiti, non si emette la CNP e non si fa il check-out: si torna alla singola camera.

### Addebitare un extra a chi ha un contratto

1. Apri il conto dalla scheda del [contratto](contratto.md) con **Conto**, oppure scegli la piazzola in **Tutti in casa**. Nell'elenco leggi *contratto stagionale* al posto del trattamento.
2. Premi **Addebito** e registra l'extra.
3. Emetti il documento come per gli altri ospiti.

In questo conto ci sono gli extra. **Le rate si fatturano dal contratto**: quelle già fatturate qui si vedono ma non si cambiano. Al posto di **Ricalcola** e **Check-out** c'è
**Apri il contratto**.

### Registrare la partenza

1. Controlla che non restino voci da fatturare.
2. Premi **Check-out**.
3. Conferma: compare *Check-out della camera &lt;numero&gt; registrato, camera da pulire*, o *Check-out della piazzola &lt;numero&gt; registrato*, con la data e l'ora sull'arrivo. Se il villaggio ha un nome suo leggi *Check-out dell'alloggio «Bungalow 5» registrato, alloggio da pulire*.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna camera in partenza oggi.* / *Nessuna camera occupata oggi.* | Non c'è nessun conto da mostrare nella vista scelta | Premi **Tutti in casa** |
| *La camera &lt;numero&gt; non ha un conto aperto.* | La camera non risulta occupata oggi | Cerca l'arrivo in [Arrivi](arrivi.md) |
| *Il conto non è stato ricalcolato: &lt;motivo&gt;* | Manca un dato necessario al calcolo | Risolvi il motivo indicato e premi **Ricalcola** |
| *Il conto non è stato ricalcolato: prima risolvi quello che dice l’avviso.* | Stai emettendo un documento da un conto non aggiornato | Come sopra |
| *Il soggiorno n. &lt;numero&gt; non ha un prezzo pattuito: usa «Ricalcola il prezzo»* | L'arrivo non ha il prezzo delle notti | Ricalcola il prezzo dall'[arrivo](arrivo.md) |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt; in camera &lt;numero&gt;: l'ospite n. &lt;n&gt; non ha ancora un nome e l'imposta di soggiorno gli è contata per intero. Scrivi nome e data di nascita nella sua schedina, dalla scheda dell'arrivo* | Non si sa se quella persona è un bambino | Completa la sua schedina nella [scheda dell'arrivo](arrivo.md): l'imposta si ricalcola |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt; in camera &lt;numero&gt;: &lt;nome&gt; non ha la data di nascita e l'imposta di soggiorno gli è contata per intero, anche se è un bambino. Scrivila nella sua schedina, dalla scheda dell'arrivo* | è registrato come ragazzo, bambino o infant, ma senza la data il programma non sa se è esente | Scrivi la data nella sua schedina prima di fare il documento: l'imposta si ricalcola |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt; in camera &lt;numero&gt;: la tipologia della camera manca o non è in archivio, e serve all'imposta di soggiorno. Correggila nell'arrivo e riprova* | L'arrivo non ha una tipologia valida | Scegli la **Tipologia** nella [scheda dell'arrivo](arrivo.md) e salva |
| *Nell'archivio degli addebiti manca il codice &lt;codice&gt;: senza, il conto non si può comporre* | Manca una voce usata dal calcolo automatico | Creala in [Voci di addebito](../configurazione/voci-di-addebito.md) |
| *Il conto non ha righe: mancano listino o addebiti.* | Il calcolo non ha prodotto voci | Controlla listino e prezzo dell'arrivo |
| *Spunta le voci da mettere nel documento.* | Nessuna voce scelta | Spunta almeno una voce |
| *Scegli l’intestatario della fattura.* | Manca il cliente | Compila **Intestatario** |
| *Scegli la fattura a cui aggiungere le voci.* | Con **Aggiungi** non hai scelto la fattura | Sceglila in **Fattura** |
| *Non ci sono fatture salvate e non ancora emesse* | **Aggiungi** è spento | Usa **Fattura** |
| *La prenotazione non ha una quota agenzia* | **CNP agenzia** è spento | Controlla l'agenzia che paga nella prenotazione |
| *La CNP è già stata emessa: emetterne un’altra?* | L'arrivo ha già una CNP | Conferma solo se ne serve davvero una seconda |
| *L'addebito è già in un documento* | La voce è già fatturata e non si cambia più | Annulla ed elimina prima il documento |
| *Un addebito scelto non c'è più: riapri il conto* | Un'altra postazione ha cambiato il conto | Premi **Altro conto** e riapri |
| *L'esercizio della ditta è il &lt;anno&gt; ma la data del documento è del &lt;anno&gt;: cambia esercizio prima di emettere* | È aperto un anno diverso | Entra nell'esercizio giusto |
| *Nei parametri contabili della ditta manca la causale «&lt;nome&gt;», o non è più in archivio* | Manca la causale degli incassi: **Incassi per Cassa** o **Incassi per Banca**, oppure **Incassi Ricevute Fiscali** per lo scontrino al solo ospite. Non è stato emesso niente | Impostala in **Parametri contabili** della [ditta](../configurazione/ditte.md) |
| *Manca la causale contabile della CNP nei parametri della ditta* | Configurazione incompleta | Completa i parametri della [ditta](../configurazione/ditte.md) |
| *Nessuna stampante fiscale configurata nel servizio* | Lo scontrino non ha una cassa a cui andare | Fai configurare la stampante fiscale |
| *La cassa non ha stampato: &lt;motivo&gt;* | La stampante fiscale ha risposto con un errore | Risolvi il problema della cassa e ripeti |
| *Lo scontrino è uscito?* | La cassa non ha confermato la stampa | Guarda la cassa: se lo scontrino c'è premi **È uscito, registralo** |
| *Lo scontrino è uscito dalla cassa ma non si è registrato (&lt;motivo&gt;). Conferma di nuovo: la cassa non lo ristampa.* | Lo scontrino c'è, manca la registrazione | Conferma di nuovo |
| *Il documento è emesso ma non contabilizzato: &lt;motivo&gt;* | Il documento è valido, manca la scrittura contabile | Vedi [Contabilizza fatture](../adempimenti/contabilizza-fatture.md) |
| *Il registro &lt;registro&gt; ha già documenti fino al &lt;data&gt;: questo è del &lt;data&gt;* | La data è precedente a quella dell'ultimo documento | Controlla la data |
| *Il pagamento non è immediato: l'incasso andrà alla scadenza* | Il pagamento scelto è a termine | Quando arrivano i soldi incassa la scadenza dalle [Scadenze](../adempimenti/scadenze.md) |
| *Lo scontrino si emette solo se si incassa subito: scegli contanti, carta o assegno, oppure emetti una fattura.* | Con quel pagamento i soldi arrivano dopo, e la cassa darebbe lo scontrino per pagato | Cambia pagamento o scegli **Fattura** |
| *Lo scontrino si emette solo se si incassa subito: accendi «Incasso in prima nota», oppure emetti una fattura.* | La spunta è tolta | Se il cliente ha pagato accendila, altrimenti scegli **Fattura** |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | Il cliente o il pagamento scritto non corrisponde a niente in archivio. Non è stato emesso niente | Scegli con ++f4++, o svuota il campo |
| *Pagamento non trovato* | Il pagamento del documento non è più in archivio. Non è stato emesso niente | Scegline un altro, o ricrealo in [Pagamenti](../configurazione/pagamenti.md) |
| *Senza un pagamento non si crea la scadenza: il documento resta da incassare ma nello scadenzario non c'è* | Hai emesso una fattura senza scegliere il pagamento e senza la spunta | Quando arrivano i soldi registra l'incasso a mano in [prima nota](../adempimenti/prima-nota.md) |
| *Non riesco a leggere il tipo di pagamento: riprova.* | Il programma non sa se il pagamento scelto è immediato. Non è stato emesso niente | Premi di nuovo il pulsante di emissione |
| *L'incasso non avrebbe importi: nella causale contabile &lt;codice&gt; «&lt;descrizione&gt;» metti l'imputazione «1 - MANUALE» sulla riga in dare e su quella in avere, poi riprova* | La causale degli incassi non riporta l'importo. Il documento non è stato emesso | Correggi la [causale](../adempimenti/causali-contabili.md) e riprova. Se hai fretta, con la fattura puoi togliere la spunta **Incasso in prima nota**: la scadenza resta aperta. Lo scontrino invece non si emette |
| *L'incasso non è stato registrato: &lt;motivo&gt;* | Lo scontrino era già uscito: il documento c'è, l'incasso no | Risolvi il motivo e registra l'incasso a mano in [prima nota](../adempimenti/prima-nota.md) |
| *L'incasso con la carta è andato sul conto della cassa: nei parametri contabili della ditta manca la causale «Incassi per Banca»* | L'incasso è registrato, ma in cassa e non in banca | Imposta **Incassi per Banca** in **Parametri contabili** della [ditta](../configurazione/ditte.md) |
| *Senza cliente non si crea la scadenza: il documento resta da incassare ma nello scadenzario non c'è* | Lo scontrino era già uscito dalla cassa senza incasso e senza cliente | Quando arrivano i soldi registra l'incasso a mano in [prima nota](../adempimenti/prima-nota.md) |
| *Il documento non ha niente da pagare: l'incasso non serve* | Il totale da pagare è zero | Nulla |
| *Le scadenze non sono state create: nello scadenzario ci sono ancora quelle di un documento eliminato con lo stesso numero, &lt;numero&gt;. Eliminale e inserisci a mano quelle nuove* | Il numero era già stato usato da un documento eliminato | Elimina quelle vecchie dalle [Scadenze](../adempimenti/scadenze.md) e inserisci le nuove con **Nuova** |
| *La fattura n. &lt;numero&gt; del &lt;data&gt; è già incassata per &lt;importo&gt;. Se la annulli, l'incasso resta in prima nota con il movimento n. &lt;n&gt; e la scadenza resta pagata: se restituisci i soldi, prima annulla l'incasso dallo scadenzario, che toglie anche la prima nota. Vuoi annullarla?* | L'incasso è stato registrato all'emissione | Se l'incasso non vale più scegli **Non annullare** e annullalo prima dalle [Scadenze](../adempimenti/scadenze.md). **Annulla lo stesso** lascia la prima nota |
| *La fattura n. &lt;numero&gt; del &lt;data&gt; è già incassata per &lt;importo&gt;. Se la elimini, la scadenza sparisce ma l'incasso resta in prima nota con il movimento n. &lt;n&gt;: se non vale più, prima annulla l'incasso dallo scadenzario, che toglie anche la prima nota. Vuoi eliminarla?* | Come sopra | **Elimina lo stesso** o **Non eliminare** |
| *La fattura n. &lt;numero&gt; del &lt;data&gt; ha incassi arrivati dopo l'emissione. Toglili prima dallo scadenzario o dalla distinta, poi riprova* | Il documento è stato incassato dopo. Non è cambiato niente | Annulla l'incasso dalle [Scadenze](../adempimenti/scadenze.md), o elimina la [distinta](../adempimenti/distinte.md), e riprova |
| *Fattura n. &lt;numero&gt; non è più contabilizzata: per annullarla ripeti il comando.* | Il documento era contabilizzato: il primo comando toglie solo la contabilizzazione | Premi di nuovo **Annulla il documento** |
| *Restano &lt;numero&gt; voci del cliente da fatturare.* | Stai registrando il check-out con voci aperte | Torna indietro ed emetti il documento, se serve |
| *Il check-out non può essere dopo la partenza del &lt;data&gt;* | La partenza dell'arrivo è già passata | Correggi la data di partenza nell'[arrivo](arrivo.md) |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; non è in casa: il conto si apre dal check-in alla partenza.* | L'ospite non è ancora arrivato o è già partito | Controlla le date dell'arrivo |
| *Nessuna camera è ancora arrivata: il conto si fa dopo l'arrivo* | Conto di più camere senza nessun arrivo registrato | Registra prima gli arrivi |
| *Il conto non ha righe: le rate si fatturano dal contratto, qui vanno gli extra.* | È il conto di un contratto senza addebiti | Premi **Addebito**, o **Apri il contratto** per le rate |
| *Il contratto n. &lt;n&gt;/&lt;anno&gt; non ha ancora un conto: prima va attivato.* | Il contratto è una bozza | Attivalo dalla sua [scheda](contratto.md) |
| *L'addebito è la rata &lt;n&gt; del contratto n. &lt;n&gt;/&lt;anno&gt;: si cambia solo dal contratto* | Vuoi cambiare o togliere una rata | Vedi [Rate di un contratto](contratto-rate.md) |
| *La fattura è la rata di un contratto: non ci si aggiunge altro* | Con **Aggiungi** hai scelto la fattura di una rata | Fai una fattura a parte |
| *Piazzole dei contratti non aggiornate: controlla prima di assegnare* | Le piazzole a contratto non si sono lette | Riapri la schermata: l'avviso si toglie da solo quando la lettura riesce |

!!! warning "Attenzione"

    L'eliminazione di un documento annullato è definitiva: il documento sparisce dall'archivio e le sue voci tornano da fatturare. Un incasso già in prima nota invece resta.

## Note

- Ogni volta che apri il conto le righe automatiche si ricalcolano. Gli addebiti inseriti a mano e le voci già fatturate non cambiano.
- Il check-out non blocca la partenza se restano voci da fatturare, e segna la camera **da pulire**, a meno che tu lo registri in ritardo e nella camera sia già entrato un altro ospite. Quando è pronta la segni pulita dalla [Situazione del giorno](situazione-del-giorno.md) o dal [Tableau](tableau.md).
- Chi è passato in un altro alloggio non è fra le partenze di quello che ha lasciato: il suo conto è nel nuovo.
- L'elenco delle camere comprende solo chi ha fatto il check-in. Una prenotazione con l'arrivo già passato e mai registrata non ha un conto: registra prima l'arrivo.
- Il totale accanto al pulsante di emissione è indicativo: vale quello del documento.
- L'imposta di soggiorno resta intera anche con lo **Sconto %**: lo sconto si scrive sulle altre righe e quello del documento resta a zero. Lo vedi con la frase *Lo sconto non si applica all’imposta di soggiorno.*
- Se a una fattura con lo sconto aggiungi l'imposta di soggiorno, lo sconto passa alle altre righe. Le voci che aggiungi dopo non lo prendono: mettilo sulla riga, dalla scheda del documento.
- Una voce con importo negativo, come la caparra, si riduce con lo sconto come le altre.
- Le fatture emesse da qui hanno ora le scadenze: per questo anche la fattura elettronica dovrebbe riportare modalità, scadenza e importo del pagamento. Sulle prime che emetti controllali prima dell'invio.

## Vedi anche

- [Situazione del giorno](situazione-del-giorno.md)
- [Fatture](../adempimenti/fatture.md)
- [Scadenze](../adempimenti/scadenze.md)
- [Ricevute](../adempimenti/ricevute.md)
- [Corrispettivi non pagati](../adempimenti/corrispettivi-non-pagati.md)
- [Prenotazione con più camere](prenotazione-piu-camere.md)
- [Contratti stagionali](contratti-stagionali.md)
