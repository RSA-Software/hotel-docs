---
title: Portali
description: "Il collegamento con WuBook: prenotazioni dai portali, camere libere, prezzi, soggiorno minimo e chiusure."
percorso: Prenotazioni ▸ Portali
pagina: Portali.vue
---

# Portali

Collega l'albergo a Booking.com, Expedia e agli altri portali attraverso WuBook. Le prenotazioni entrano da sole; le camere libere e, se vuoi, i prezzi partono da soli.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ Portali
    - **Quando si usa:** ogni giorno per guardare la scheda **Da sistemare**; a inizio stagione per abbinamenti e prezzi

---

## A cosa serve

WuBook sta in mezzo fra l'albergo e i portali: tu mandi camere e prezzi a WuBook, e WuBook li passa a tutti.

- **In entrata:** un ospite prenota su Booking.com e la prenotazione compare fra le tue, con il prezzo del portale e il suo numero come pratica. Anche modifiche e cancellazioni arrivano da sole.
- **In uscita:** se vendi al telefono l'ultima matrimoniale del 14 agosto, al giro successivo quella notte non è più in vendita sui portali.
- **Prezzi:** con l'invio acceso, cambiare il listino in Facile Hotel cambia anche i prezzi sui portali.

## Prima di cominciare

- Un contratto con WuBook, che ti dà il codice della struttura e il token
- Le [camere e tipologie](../configurazione/camere-e-tipologie.md)
- I [trattamenti](../configurazione/trattamenti.md) e, se le vuoi collegare ai portali, le [agenzie](../configurazione/agenzie.md)
- Per inviare i prezzi: un listino **attivo** in [Listini nuovi](../configurazione/listini-nuovi.md)
- Per il collegamento e gli abbinamenti: il permesso **Struttura dell'hotel**, in [Permessi](../configurazione/permessi.md). Prenotazioni, invii e prezzi non lo richiedono

## La schermata

![Portali](../assets/img/front-office/portali.png)

- **Riquadri in alto:** se il collegamento è attivo, quando sono state lette le prenotazioni e inviate le camere, quante prenotazioni sono in coda o da sistemare.
- **Schede:** **Da sistemare**, **Ultime arrivate**, **Camere**, **Prezzi**, **Trattamenti** e **Portali**. Ognuna ha i suoi pulsanti, che lavorano sulla riga scelta.
- **Nota in basso:** spiega la scheda aperta. In **Prezzi** dice quale listino parte e se l'invio è acceso.

## Campi e indicatori

**Riquadri**

| Elemento | Descrizione |
|---|---|
| **Collegamento** | *Attivo con WuBook* o *Non attivo*. Fermando il mouse leggi il motivo |
| **Ultima lettura** | L'ultima volta che sono state lette le prenotazioni |
| **Camere libere inviate** | L'ultimo invio delle disponibilità |
| **In coda** | Prenotazioni ricevute e non ancora importate |
| **Da sistemare** | Prenotazioni che non sono potute entrare |

**Da sistemare** e **Ultime arrivate**

| Elemento | Descrizione |
|---|---|
| **Arrivata** | Quando è arrivata da WuBook |
| **Tipo** | **Nuova**, **Modifica** o **Cancellazione** |
| **Portale** | Il portale e il suo numero di prenotazione |
| **Ospite**, **Soggiorno** | Chi e quando |
| **Stato** | **Da importare**, **Importata**, **Ignorata** o **Da sistemare** |
| **Motivo**, **Esito** | Perché non è entrata, o che cosa è successo |

**Camere**

| Elemento | Descrizione |
|---|---|
| **Tipologia** | La tua tipologia di camera |
| **Stato** | **Abbinata**, **Da abbinare** o **Non si fa** (*Le piazzole non vanno sui portali*) |
| **Camera WuBook** | La camera corrispondente su WuBook |

**Prezzi**

| Elemento | Descrizione |
|---|---|
| **Stato** | **Pronta**, **Non abbinata**, **Da impostare** (manca il listino) o **Senza prezzi** |
| **Prezzo per** | Per quanti adulti è calcolato il prezzo |
| **A notte** | Dal prezzo più basso al più alto |
| **Note** | Che cosa manca |

**Trattamenti** e **Portali**

| Elemento | Descrizione |
|---|---|
| **Trattamento del portale** | Solo pernottamento, Colazione, Mezza pensione, Pensione completa, All inclusive |
| **Il tuo trattamento** | Il trattamento corrispondente. Se manca si usa quello predefinito della ditta |
| **La tua agenzia** | L'agenzia con cui entrano le prenotazioni di quel portale |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Leggi prenotazioni** | Scarica subito quelle nuove da WuBook |
| **Invia camere libere** | Invia subito le disponibilità |
| **Aggiorna** | Rilegge la schermata, senza inviare niente |
| **Collegamento…** | Il codice della struttura e il token di WuBook, con la prova |
| **Togli collegamento…** | Smette di scambiare dati con WuBook; gli abbinamenti restano |
| **Riprova** | Tenta di nuovo di importare la prenotazione scelta |
| **Abbina a una prenotazione…** | La collega a una prenotazione che hai già inserito a mano |
| **Cambia camera WuBook…** | Abbina la tipologia a una camera di WuBook |
| **Togli abbinamento** | Scollega la tipologia o il trattamento |
| **Carica su WuBook…** | Crea su WuBook una camera per la tipologia scelta e la abbina |
| **Listino…** | Sceglie da quale listino e trattamento partono i prezzi, con un'eventuale variazione in percentuale |
| **Adulti…** | Per quanti adulti è il prezzo della tipologia; con 0 si usano i suoi posti |
| **Anteprima…** | Mostra prezzi, notti minime, giorni di arrivo e chiusure che partirebbero |
| **Accendi invio**, **Sospendi** | Comincia o ferma l'invio dei prezzi |
| **Invia ora** | Invia subito tutti i prezzi |
| **Cambia trattamento…** | Abbina il trattamento del portale al tuo |
| **Cambia agenzia…**, **Senza agenzia** | Collega il portale a un'agenzia, o lo lascia senza |

## Come si fa

### Collegare WuBook

Servono due dati che dà WuBook a chi collega un gestionale: il **codice della struttura** (*lcode*) e il **token**.

1. Premi **Collegamento…**.
2. Scrivi **Codice della struttura (lcode)** e **Token**.
3. Premi **Avanti**.
4. Alla domanda **Prenotazioni già su WuBook** scegli **Sono già nel programma: non portarle dentro** se le hai già
   inserite a mano, altrimenti **Non ci sono ancora: portale dentro**.
5. Premi **Prova e registra**: il programma legge le camere da WuBook e, se i dati sono giusti, li registra.
6. Compare *WuBook ha risposto: &lt;n&gt; camere trovate.* e il riquadro **Collegamento** diventa *Attivo con WuBook*.
7. Continua con **Abbinare le camere**.

!!! warning "Attenzione alle prenotazioni già inserite"
    Se hai già scritto a mano le prenotazioni dei portali e scegli di portarle dentro, entrano una seconda volta e i
    portali ricevono meno camere libere del vero. Se invece le lasci fuori, WuBook le segna come lette e non arrivano più.

Il token registrato non si può rileggere. Per cambiare solo il codice della struttura lascia vuoto **Token**: resta quello
di prima, e la domanda sulle prenotazioni torna. Se passi a un'altra struttura, gli abbinamenti delle camere che non le appartengono si tolgono.

### Abbinare le camere

1. Apri la scheda **Camere** e clicca una tipologia **Da abbinare**.
2. Premi **Cambia camera WuBook…** e scegli la camera corrispondente.
3. Lo stato diventa **Abbinata**: da ora le sue camere libere vanno su WuBook.

Se su WuBook la camera non esiste ancora premi **Carica su WuBook…**, scrivi un prezzo di base e il trattamento e premi **Crea su WuBook**. Poi, dal pannello di WuBook, collega la camera nuova ai portali.

### Sistemare una prenotazione rimasta ferma

1. Apri la scheda **Da sistemare** e leggi il **Motivo**.
2. Togli la causa: per esempio libera una camera o abbina la tipologia.
3. Clicca la riga e premi **Riprova**.
4. Compare *Prenotazione riprovata: non è più in errore* e la riga sparisce.

### Collegare una prenotazione inserita prima del collegamento

1. In **Da sistemare** clicca la riga e premi **Abbina a una prenotazione…**.
2. Scrivi **prima l'anno e poi il numero**, per esempio 2026/1402. Per più camere separa con la virgola, nell'ordine del portale. L'anno si può scrivere una volta sola: 2026/1402, 1403.
3. Conferma: la modifica o la cancellazione del portale si applica a quella prenotazione.

### Inviare i prezzi ai portali

![Portali, scheda Prezzi](../assets/img/front-office/portali-prezzi.png)

1. Apri la scheda **Prezzi** e premi **Listino…**.
2. Scegli listino e trattamento. In **Variazione in %** puoi aumentare o ridurre: con +15 una notte da 100 € va sui portali a 115 €.
3. Clicca ogni tipologia e, se serve, premi **Adulti…**: il portale riceve un solo prezzo per camera.
4. Premi **Anteprima…** e controlla prezzi, notti minime e periodi con *Chiuso alla vendita*.
5. Premi **Accendi invio** e conferma.
6. La nota in basso dice *Invio acceso*. I prezzi partono con il prossimo invio delle camere libere; per non aspettare premi **Invia ora**.

### Sospendere l'invio dei prezzi

1. Nella scheda **Prezzi** premi **Sospendi**.
2. Compare *Invio dei prezzi sospeso: su WuBook restano gli ultimi arrivati*. Da ora i prezzi si cambiano dal pannello di WuBook.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Tipologia &lt;codice&gt; esaurita la notte del &lt;data&gt;: &lt;n&gt; camere impegnate su &lt;n&gt;* | Il portale ha venduto una camera che non hai più | Libera una camera e premi **Riprova**, oppure senti l'ospite |
| *Camera &lt;codice&gt; del portale senza tipologia: va abbinata in Portali, scheda Camere, poi riprovare* | La camera WuBook non è abbinata | Abbinala nella scheda **Camere** e premi **Riprova** |
| *Prenotazione WuBook &lt;codice&gt; nata prima del collegamento: abbinala alla tua prenotazione con «Abbina a una prenotazione», poi riprova…* | Il programma non sa a quale tua prenotazione si riferisce | Usa **Abbina a una prenotazione…** |
| *Prenotazione n. &lt;numero&gt;/&lt;anno&gt; già arrivata: la modifica del portale va riportata a mano* | L'ospite è già in casa. Lo stesso accade se è scaduta, annullata o no show | Fai la modifica a mano |
| *overbooking su &lt;tipologia&gt; dal &lt;data&gt;: usa camere riservate agli allotment* | La prenotazione è entrata prendendo una camera riservata | Verifica con l'agenzia dell'[allotment](../configurazione/allotment.md) |
| *Trattamento del portale «&lt;nome&gt;» non abbinato: usato &lt;codice&gt;* | Il trattamento non è abbinato | Abbinalo e controlla la prenotazione |
| *bambini distribuiti sulle camere: controllare* | Il portale non dice in quale camera dormono | Correggi le persone nelle camere |
| *Ancora da sistemare: &lt;motivo&gt;* | Dopo **Riprova** la prenotazione ha ancora un errore | Togli la causa indicata e riprova |
| *Rimessa in coda, ma l'importazione si è fermata: &lt;motivo&gt;* | La lettura della coda si è interrotta | Riprova fra qualche minuto |
| *Scrivi anno/numero, per esempio 2026/1402* | Il numero non è scritto nel modo giusto | Scrivi prima l'anno |
| *Prezzi non inviati per &lt;tipologia&gt;: &lt;motivo&gt;* | Il listino non dà prezzi per quella camera | Correggi il listino o le impostazioni |
| *Nessun listino attivo: preparane uno in Listini e attivalo* | Non c'è un listino utilizzabile | Attivalo in [Listini nuovi](../configurazione/listini-nuovi.md) |
| *Il listino &lt;codice&gt; è del campeggio: per i portali scegli un listino degli alloggi* | Hai scelto un [Listino piazzole](../configurazione/listino-piazzole.md) | Scegli un listino delle camere |
| *Il listino &lt;codice&gt; non è attivo: attivalo prima di inviare i prezzi* | Il listino è in preparazione o chiuso | Attivalo, o scegline un altro |
| *La tipologia &lt;codice&gt; non è abbinata: abbinala prima nella scheda Camere* | Manca l'abbinamento | Abbinala |
| *La variazione va da -99% a 200%* | La percentuale è fuori misura | Correggila |
| *Un altro giro e' ancora in corso* | È già in corso una lettura o un invio | Aspetta un minuto e riprova |
| *I prezzi non si sono letti: premi Aggiorna.* | La lettura non è riuscita | Premi **Aggiorna** |
| *WuBook non è ancora collegato: premi Collegamento e scrivi il token e il codice della struttura* | Mancano le credenziali | Vedi **Collegare WuBook** |
| *WuBook non accetta queste credenziali. Controlla il token e il codice della struttura. (&lt;motivo&gt;)* | Uno dei due dati è sbagliato: non si è registrato niente | Copiali di nuovo da WuBook |
| *WuBook non risponde: controlla la connessione a internet e riprova* | Manca la connessione o WuBook è fermo | Riprova più tardi |
| *L'archivio è stato copiato o spostato: per non mandare a WuBook i dati di una copia, premi Collegamento e conferma* | Il programma lavora su una copia dei dati, o su un altro server | Se è l'archivio vero premi **Collegamento…** e **Prova e registra**, senza riscrivere il token. Se è una copia di prova non fare niente |
| *WuBook ha dato una risposta non valida: riprova più tardi, o controlla se la rete chiede un accesso* | Ha risposto qualcun altro, per esempio la pagina di accesso della rete | Controlla la connessione e riprova |
| *Il collegamento con WuBook è stato tolto: per riattivarlo premi Collegamento e scrivi di nuovo il token* | È stato premuto **Togli collegamento…** | Vedi **Collegare WuBook** |
| *Non attivo* nel riquadro **Collegamento** | Il collegamento non è configurato o è fermo | Leggi il motivo nella riga gialla |

## Note

!!! warning "Quello che scrivi sul pannello di WuBook viene sostituito"

    Con l'invio acceso, prezzi, notti minime e massime, giorni di arrivo e chiusure delle camere abbinate li decide Facile Hotel. Un valore cambiato a mano su WuBook può restare per qualche ora, ma l'invio completo di ogni notte lo riscrive. Lo stesso vale sempre per le camere libere.

!!! warning "Un giorno senza prezzo chiude la vendita"

    Se nel listino manca il prezzo di un giorno, o quel giorno è fuori dai periodi del listino, sui portali la camera risulta **chiusa**. Se chiudi il listino, le sue camere si chiudono in **tutti** i giorni. Prima di accendere l'invio controlla l'**Anteprima…**.

**Che cosa arriva ai portali**

- il prezzo a notte della camera, per il numero di adulti scelto, con i supplementi a notte e le offerte di stagione già compresi;
- le notti minime e massime, che valgono per chi arriva quel giorno;
- i giorni in cui non si può arrivare;
- le chiusure.

**Che cosa NON arriva**

- le quote che si pagano una volta sola, come pulizia finale e tessera, e gli sconti di un importo fisso a soggiorno;
- le notti gratuite come tali: nel prezzo a notte entra la media;
- gli sconti per famiglie in più camere e le offerte per i soggiorni lunghi;
- i prezzi di ragazzi e bambini;
- gli sconti e le convenzioni delle singole prenotazioni.

Se queste voci contano, tienine conto nella variazione in percentuale o scrivile nelle condizioni del portale.

**Altri comportamenti**

- Se nel listino vale solo l'offerta più conveniente, ai portali va la migliore fra quelle che possono stare nel prezzo di una notte. Con «50 € in meno a soggiorno» e «10% in meno», chi prenota in albergo prende quella che gli conviene, i portali il 10%.
- Con una variazione diversa da zero il prezzo si arrotonda all'euro intero.
- Se il listino non comprende una tipologia, i suoi prezzi su WuBook non si toccano. Se l'hai tolta dal listino dopo averne già inviato i prezzi, sui portali viene chiusa.
- Le camere libere tengono conto di prenotazioni, opzioni, arrivi, prenotazioni ancora senza numero di camera e riserve degli [allotment](../configurazione/allotment.md).
- Lettura e invii si ripetono da soli a intervalli regolari. L'intervallo e i giorni in avanti (di norma un anno) li imposta l'assistenza.
- Una prenotazione dei portali entra senza numero di camera, con **Conto manuale** e il prezzo del portale: il tuo listino non lo cambia. Assegna la camera dalla [Scheda della prenotazione](prenotazione.md) o dal [Tableau](tableau.md).
- Una prenotazione di più camere diventa una [prenotazione multipla](prenotazione-piu-camere.md).
- Se il portale cambia date o tipologia e la camera che avevi assegnato non è più libera, la prenotazione resta senza camera.
- **Togli abbinamento** su una camera manda le sue prossime prenotazioni in **Da sistemare**. Il numero scelto con **Adulti…** resta, se poi la abbini di nuovo.

## Vedi anche

- [Prenotazioni](prenotazioni.md)
- [Prenotazione con più camere](prenotazione-piu-camere.md)
- [Listini nuovi](../configurazione/listini-nuovi.md)
- [Camere e tipologie](../configurazione/camere-e-tipologie.md)
- [Agenzie](../configurazione/agenzie.md)
