---
title: Prenotazione con più camere
description: "Famiglie e gruppi: inserire più camere insieme, cambiarle, dare i nomi da Excel, dividere caparra e prezzo concordato."
percorso: Prenotazioni ▸ Prenotazioni ▸ Nuova multipla
pagina: NuovaMultipla.vue, PrenotazioneMultipla.vue
---

# Prenotazione con più camere

Tiene insieme le camere di una famiglia o di un gruppo sotto un solo referente. Ogni camera resta una prenotazione a sé, con la sua scheda, ma prezzo, caparra, date e conferma si gestiscono in una volta.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ Prenotazioni, poi **Nuova multipla**. Per riaprirne una: tasto destro su una sua camera ▸ **Apri la prenotazione multipla**
    - **Quando si usa:** quando la stessa persona prenota due o più camere

---

## A cosa serve

Una scuola chiede dieci doppie e due singole dal 3 al 6 maggio, senza ancora i nomi. Scrivi due righe e le dodici prenotazioni nascono insieme, con il nome da dare. Quando arriva l'elenco dei partecipanti lo carichi da Excel e ogni nome va nella sua camera.

Per una famiglia che prende due camere il programma applica da solo lo sconto previsto dal listino, se c'è. In entrambi i casi puoi concordare un totale unico: lo divide il programma fra le camere.

## Prima di cominciare

- Il referente nell'archivio [Ospiti](../configurazione/ospiti.md)
- Le [tipologie di camera](../configurazione/camere-e-tipologie.md) e i [trattamenti](../configurazione/trattamenti.md)
- Un listino con i prezzi del periodo; la regola per le famiglie in più camere si scrive in [Listini nuovi](../configurazione/listini-nuovi.md)

## La schermata

![Prenotazione con più camere](../assets/img/front-office/prenotazione-piu-camere.png)

**Nuova prenotazione multipla**

- **Chi e quando:** referente, nome, date e condizioni comuni a tutte le camere.
- **Righe:** una per ogni tipo di camera, con quante ne servono e quante persone dormono in ognuna.
- **Prezzo:** di listino o concordato, con il numero di camere, le persone e il totale.

**Prenotazione multipla già registrata**

- **Prenotazione** e **Contatto:** i dati comuni e la persona da sentire.
- **Avvisi:** la regola del listino per le famiglie, o le prenotazioni del gruppo rimaste fuori.
- **Camere:** una riga per camera. Scegliendone una o più compaiono i pulsanti per cambiarle insieme.
- **Piede:** ultima conferma inviata, numero di camere, totale, caparra e saldo.

## Campi e indicatori

**Nuova prenotazione multipla**

| Elemento | Descrizione |
|---|---|
| **Tipo** | **Famiglia** o **Gruppo**. Per un gruppo nasce anche la voce nell'archivio [Gruppi](../configurazione/gruppi.md) |
| **Referente** | Obbligatorio: chi prenota |
| **Nome della prenotazione** | Obbligatorio. È proposto con il cognome del referente |
| **Arrivo**, **Partenza** | Obbligatori, uguali per tutte le camere |
| **Trattamento**, **Listino**, **Stagionalità** | Se li lasci vuoti valgono quelli della ditta |
| **Scadenza opzione** | Fino a quando tenere le camere: vedi le Note |
| **Agenzia che prenota**, **Agenzia che paga** | Se c'è un'agenzia |
| **Tipologia**, **Quante camere** | Il tipo di camera e quante uguali, da 1 a 200 |
| **Adulti**, **Ragazzi**, **Bambini**, **Infant** | Le persone **in ogni camera** della riga |
| **Età di chi non è adulto** | Le età in fila, prima i ragazzi, poi i bambini e gli infant: per esempio 9, 4 |
| **Prezzo di listino**, **Prezzo concordato** | Il concordato è un totale unico per tutte le camere; se paga anche un'agenzia si divide in **Paga il cliente** e **Paga l'agenzia** |

**Prenotazione multipla già registrata**

| Elemento | Descrizione |
|---|---|
| **Stato** | **Attiva**, *&lt;n&gt; di &lt;n&gt; arrivate*, **Conclusa** (tutte partite) o **Annullata** |
| **Chi paga** | **Tutto al referente**, **Soggiorno al referente, extra a ognuno** oppure **Ognuno il suo** |
| **Gruppo (vuoto = nuovo)** | Solo per i gruppi: la voce dell'archivio Gruppi |
| **Persona da sentire**, **Telefono**, **Email per la conferma** | Il contatto; senza email si usa quella del referente |
| **Pren.** | Il numero della prenotazione della camera |
| **Ospite** | Il nome, oppure *nome da dare* |
| **Da pagare** | Quanto resta sul conto. Compare quando è arrivata almeno una camera |
| **Stato** della camera | Attiva, Arrivata, Partita, Scaduta, No show o Annullata |
| **Totale**, **Caparra**, **Saldo** | Le somme delle camere attive e arrivate |
| **Caparre su camere annullate** | Le caparre rimaste su camere chiuse: non sono comprese nel saldo |

## Pulsanti e comandi

**Nuova prenotazione multipla**

| Comando | Effetto |
|---|---|
| **Controlla posto e prezzo** | Verifica se le camere ci sono e quanto costano, senza registrare niente |
| **Altre camere** | Aggiunge una riga; la **X** la toglie |
| **Salva** | Registra tutte le camere. Se una non trova posto non se ne registra nessuna |
| **Elenco** | Torna alle [Prenotazioni](prenotazioni.md) |

**Prenotazione multipla già registrata**

| Comando | Effetto |
|---|---|
| **Salva** | Registra i dati comuni e il contatto |
| **Aggiungi camera** | Aggiunge camere con le stesse date e condizioni |
| **Unisci prenotazioni** | Aggiunge prenotazioni già registrate |
| **Prezzo concordato** | Assegna un totale unico alle camere scelte, o a tutte le attive |
| **Nomi da Excel** | Dà i nomi alle camere che non l'hanno. C'è solo se ne mancano |
| **Conto della prenotazione** | Apre [Conto e partenza](conto-e-partenza.md). C'è solo se è arrivata almeno una camera |
| **Invia la conferma** | Prepara una sola email per il referente con tutte le camere, senza voucher |
| **Date**, **Trattamento**, **Listino**, **Agenzia**, **Scadenza** | Cambiano insieme le camere scelte |
| **No show**, **Annulla** | Chiudono le camere scelte |
| **Modifica** accanto alla caparra | Registra la caparra di tutta la prenotazione |
| **Applica**, **Ricalcola**, **Togli** | Mettono, rifanno o tolgono lo sconto del listino per le famiglie |
| **Unisci** | Porta dentro le prenotazioni dello stesso gruppo rimaste fuori |

In fondo a ogni riga: **Apri la prenotazione**, **Apri l'arrivo** e **Stacca**.

## Come si fa

### Inserire una famiglia o un gruppo

1. Da **Prenotazioni** premi **Nuova multipla**.
2. Scegli **Tipo** e **Referente**, poi scrivi le date.
3. In ogni riga scegli **Tipologia**, scrivi quante camere e quante persone in ciascuna.
4. Premi **Altre camere** se ne serve un altro tipo.
5. Premi **Controlla posto e prezzo** e leggi totale e avvisi.
6. Premi **Salva**. Se il totale non era a video, o intanto è cambiato, leggilo e premi **Salva a &lt;importo&gt;**.
7. Compare *Prenotazione multipla n. &lt;numero&gt;/&lt;anno&gt; registrata: &lt;n&gt; camere, totale &lt;importo&gt;*.

In una famiglia la prima camera prende il nome del referente; le altre, e tutte quelle di un gruppo, restano con il nome da dare.

### Una camera e una piazzola insieme

I nonni in camera, i figli con il camper: una prenotazione sola, con due alloggi.

1. Premi **Nuova multipla** e compila **Chi e quando**.
2. Nella prima riga scegli la tipologia della camera, nella seconda la categoria della piazzola. In elenco ci sono tutte e due.
3. Premi **Controlla posto e prezzo**, poi **Salva**.
4. Apri la prenotazione della piazzola e aggiungi mezzo, voci e tessera: qui non si chiedono, e accanto al totale leggi *senza mezzo e voci: si aggiungono in ogni piazzola*.
5. Torna alla multipla e leggi il totale aggiornato.

Ogni alloggio usa il listino del suo settore. Il **Trattamento** vale solo per le camere. Per aggiungere una piazzola a una camera già prenotata premi **Aggiungi camera** e scegli la categoria del campeggio.

Se con **Date** cambi il soggiorno di una o più piazzole, può comparire la scelta fra due totali, con il titolo *La durata è cambiata* o *Le date sono cambiate*: i due totali sono la somma di tutte. Vedi [Quando la prenotazione in piazzola cambia](prenotazione-piazzola-modifiche.md).

### Dare i nomi da un file Excel

1. Apri la prenotazione multipla e premi **Nomi da Excel**.
2. Premi **Scarica il modello**: contiene già una riga per ogni camera senza nome.
3. Compila **Cognome** e **Nome**; se vuoi anche data di nascita, numero camera, persone e note.
4. Premi **Carica il file**, oppure incolla le righe copiate da Excel.
5. Premi **Controlla**: per ogni riga vedi in quale prenotazione va, o perché non ha trovato posto. Non è ancora registrato niente.
6. Premi **Registra &lt;n&gt; nomi**: le camere mostrano gli ospiti.

Puoi usare anche un file tuo (.xlsx, .xls, .csv, .txt). Se non ha le intestazioni, le colonne devono essere in quest'ordine: cognome, nome, tipologia, numero camera, adulti, ragazzi, bambini, note.

### Cambiare più camere insieme

1. Spunta le camere; la casella in alto le sceglie tutte.
2. Premi quello che vuoi cambiare, per esempio **Date**, e scrivi i nuovi valori.
3. Premi **Vedi i prezzi** o **Avanti** e controlla i totali prima e dopo.
4. Premi **Registra**: compare *Camere cambiate*.

### Concordare un prezzo unico

1. Spunta le camere interessate, o nessuna per tutte quelle attive.
2. Premi **Prezzo concordato** e scrivi il totale.
3. Premi **Vedi come si divide**: ogni camera prende la sua parte secondo il prezzo di listino.
4. Premi **Registra**: le camere passano a **Conto manuale**.

### Registrare la caparra

1. Nel piede premi **Modifica** accanto a **Caparra**.
2. Scrivi l'importo totale ricevuto e conferma.
3. La caparra si divide fra le camere secondo quanto paga il cliente per ognuna.

### Aggiungere una camera

1. Premi **Aggiungi camera**.
2. Scegli la tipologia, o una camera precisa, e scrivi quante uguali e quante persone.
3. Se il listino non ha il prezzo di qualche notte, scrivilo nei campi che compaiono.
4. Premi **Aggiungi**: compare *Conferma il totale*, con quanto costa la camera in più e come cambia il totale. Non è ancora registrato niente.
5. Premi **Salva a &lt;importo&gt;**: compare *Camera aggiunta: prenotazione n. &lt;numero&gt;/&lt;anno&gt;, totale &lt;importo&gt;*. Con **Non salvare** torni al riquadro, con quello che avevi scritto.

Dopo la conferma il programma rilegge il totale: se intanto è cambiato, te lo chiede di nuovo. Se avevi scritto a mano il prezzo delle notti che il listino non ha, **Non salvare** conserva anche quello: lo ritrovi già compilato, da rivedere se hai cambiato camera.

**Esempio.** La prenotazione è di 300 € e aggiungi una piazzola da 60 €: leggi *Piazzola in più: 60,00 €. Il totale passa da 300,00 € a 360,00 €.* Se con una camera in più scatta la regola per le famiglie, c'è una riga anche per ogni altra camera che cambia prezzo: *n. 12 · DBL 101: da 100,00 € a 80,00 €.*

Scelta la tipologia, l'elenco delle camere mostra solo le sue. Fra una camera e una piazzola listino e trattamento cambiano: valgono quelli del settore scelto.

### Annullare solo alcune camere

1. Spunta le camere e premi **Annulla**.
2. Se hanno una caparra, scegli se spostarla sulle altre camere o lasciarla sulla camera annullata.
3. Premi **Sì, procedi**: le altre camere restano attive.

### Staccare una camera

1. In fondo alla riga premi **Stacca** e conferma.
2. La camera torna una prenotazione singola, con date, prezzo e caparra che aveva.

### La conferma al cliente

Una email sola per tutti gli alloggi. Con almeno una piazzola gli elenchi sono due, *Camere* e *Piazzole*:

- ogni **camera** ha accanto il suo trattamento, così la colazione non sembra compresa anche per chi è in piazzola;
- ogni **piazzola** ha categoria, mezzo e lunghezza, le voci con i giorni, e a parte quello che si misura alla partenza. Il numero c'è solo se la piazzola è **Bloccata**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il referente.* | **Referente** è vuoto | Sceglilo |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | Il testo scritto non corrisponde a niente in archivio. Non è stato salvato niente | Scegli con ++f4++, o svuota il campo |
| *Manca il nome della prenotazione.* | Il nome è vuoto | Scrivilo |
| *Mancano le date.* | Manca l'arrivo o la partenza | Scrivile |
| *La partenza viene dopo l'arrivo.* | Le date sono invertite | Correggile |
| *Scegli la tipologia di ogni riga, o togli la riga.* | Una riga è incompleta | Completala o toglila |
| *Una prenotazione multipla ha almeno due camere: per una sola usa «Nuovo».* | Hai chiesto una camera sola | Usa **Nuovo** nelle [Prenotazioni](prenotazioni.md) |
| *Le età si scrivono in fila, prima i ragazzi, poi i bambini e gli infant: per esempio 9, 4.* | Le età non sono scritte bene | Correggile |
| *Scrivi quante persone dormono in ogni camera* | Una riga non ha persone | Scrivi almeno una persona |
| *Più persone del massimo* | In una riga ci sono più persone dei posti della piazzola | **Va bene lo stesso**, o torna indietro e cambia |
| *Tipologia &lt;codice&gt; esaurita la notte del &lt;data&gt;: &lt;n&gt; camere impegnate su &lt;n&gt;* | Le camere non bastano. Non è stato registrato niente | Riduci le camere, cambia tipologia o date |
| *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; è stata modificata da &lt;utente&gt; dopo che l'hai aperta: ricarica la multipla* | Un collega ha cambiato una camera | Riapri la prenotazione e ripeti |
| *Rileggere la prenotazione?* | È stata cambiata da un'altra postazione | Premi **Rileggi** |
| *Conferma il totale* / *&lt;Alloggio&gt; in più: &lt;importo&gt;. Il totale passa da &lt;importo&gt; a &lt;importo&gt;. Non è ancora registrato niente.* | Stai aggiungendo camere o piazzole | **Salva a &lt;importo&gt;**, o **Non salvare** |
| *Il totale è cambiato da &lt;importo&gt; a &lt;importo&gt;: il listino è stato modificato. Non è ancora registrato niente.* | Il listino è cambiato mentre compilavi una multipla nuova, o mentre leggevi la conferma | **Salva a &lt;importo&gt;**, o **Non salvare** |
| *Il totale registrato è &lt;importo&gt;, non &lt;importo&gt; come avevi confermato: il listino è cambiato mentre salvavi.* | È già registrata, con un altro totale | Controlla il conto e avvisa il cliente |
| *Non si sa se è stata registrata* / *Il servizio non ha risposto dopo l'invio: può averla registrata oppure no.* *Controlla le camere della prenotazione prima di aggiungerne ancora.* | La rete è caduta dopo **Aggiungi camera**. Il riquadro si chiude e la prenotazione si rilegge | Guarda se la camera c'è già |
| *Non si sa se è stata registrata* / *… Prima di salvarla di nuovo controlla l'elenco delle prenotazioni. Quello che hai scritto resta qui.* | Lo stesso, con una multipla nuova | Cercala nell'elenco. Premendo ancora **Salva** compare *Forse è già registrata*: **Ho controllato: registra** solo se non c'è |
| *Non si sa se è stata registrata* / *… Controlla la prenotazione prima di rifarlo.* | Lo stesso, cambiando una multipla già registrata | Controlla le camere e le date, e rifai solo se manca |
| *Salva prima le modifiche.* | Ci sono dati comuni non registrati | Premi **Salva** e riprova |
| *Il totale scritto a mano resta com'era: &lt;prenotazioni&gt;* | Hai cambiato date o listino a camere con prezzo concordato | Ripeti **Prezzo concordato** se il totale deve cambiare |
| *Le altre camere tengono il prezzo scritto a mano: se il totale è cambiato, ripeti «Prezzo concordato»* | Hai aggiunto o annullato camere | Ripeti **Prezzo concordato** |
| *Nessuna camera ha un'agenzia che paga: scrivi tutto nella quota del cliente* | Hai scritto una quota agenzia senza agenzia | Indica l'agenzia che paga, o scrivi tutto al cliente |
| *Per la prenotazione n. &lt;numero&gt;/&lt;anno&gt; la CNP n. &lt;numero&gt; è già stata emessa con la quota agenzia di &lt;importo&gt;, che ora diventa &lt;importo&gt;: se non va più bene, eliminala ed emettila di nuovo* | Hai concordato un prezzo nuovo dopo aver emesso la ricevuta per l'agenzia | Se la quota nuova è giusta, elimina la CNP ed emettila di nuovo |
| *Il prezzo di una prenotazione dei portali lo decide il portale* | La prenotazione arriva da un portale | Non si concorda un prezzo |
| *Le camere sono cambiate: nel prezzo resta &lt;importo&gt; della regola per le famiglie* | Lo sconto era per un altro numero di camere | Premi **Ricalcola** o **Togli** |
| *Il listino non ha una regola per una famiglia in queste camere* | Non c'è uno sconto adatto | Niente, oppure aggiungi la regola al listino |
| *Non ci sono camere su cui mettere la caparra: sono arrivate o hanno già la ricevuta fiscale* | Nessuna camera può prendere la caparra | Registra il pagamento dal conto |
| *Le camere arrivate o con la ricevuta fiscale hanno già &lt;importo&gt; di caparra: il totale non può essere più basso* | Quella parte è bloccata | Scrivi un totale più alto |
| *La caparra è rimasta sulla camera annullata: non c'è un'altra camera attiva che la possa prendere, o la sua ricevuta fiscale è già uscita* | La caparra non si è potuta spostare | La trovi nel piede, fra le caparre su camere annullate |
| *La camera della prenotazione n. &lt;numero&gt;/&lt;anno&gt; è in un documento insieme ad altre: per staccarla elimina prima il documento* | È già stata fatturata con altre camere | Vedi [Fatture](../adempimenti/fatture.md) |
| *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; fa già parte della multipla n. &lt;numero&gt;/&lt;anno&gt;* | Vuoi unirla a due insiemi | Staccala prima dall'altra |
| *Nel file non c'è nessun nome: servono almeno le colonne Cognome e Nome* | Il file è vuoto o ha altre intestazioni | Parti da **Scarica il modello** |
| *Riga &lt;n&gt;: manca il cognome di &lt;nome&gt;* | Una riga ha solo il nome | Completala |
| *Riga &lt;n&gt;: «&lt;testo&gt;» non è una data di nascita. Scrivila come 31/12/1980* | La data non si legge | Correggila |
| *Il file Excel non si apre: salvalo di nuovo come .xlsx e riprova* | Il file è rovinato o protetto | Salvalo di nuovo da Excel |
| *il numero &lt;numero&gt; non c'è* | Il numero di camera scritto nel file non esiste | Correggilo o lascialo vuoto |
| *la camera &lt;numero&gt; non è una &lt;tipologia&gt;* | Numero e tipologia della riga non vanno insieme | Correggi uno dei due |
| *il numero &lt;numero&gt; è sia una camera sia un alloggio «&lt;nome&gt;»: indica la tipologia* | Lo stesso numero c'è in hotel e nel villaggio | Scrivi la tipologia nella riga; se il messaggio dice *lascialo vuoto*, togli il numero |
| *non ci sono altre &lt;tipologia&gt; senza nome* | Ci sono più nomi che camere di quel tipo | Aggiungi una camera o correggi il file |

## Note

!!! warning "Le camere annullate non tornano attive"

    Se servono di nuovo usa **Aggiungi camera**.

- **Scadenza opzione.** Se scrivi la data, tutte le camere nascono come opzioni e le trovi in [Opzioni in scadenza](opzioni-in-scadenza.md). Senza data sono confermate. Il comando **Scadenza** cambia soltanto la data: una camera già confermata resta confermata.
- **Sconto per le famiglie.** Vale solo per il tipo **Famiglia**, solo con un listino nuovo e solo sulle notti a prezzo di listino, non su quelle scritte a mano. Se il listino ha più regole vale quella per il maggior numero di camere raggiunto. Se lo togli, non torna da solo aggiungendo una camera.
- **Prezzo concordato.** Sconti e listino non si applicano più a quelle camere. Per tornare al listino togli **Conto manuale** dalla loro scheda.
- **Caparra.** Quella di una camera arrivata, o con la ricevuta già emessa, resta dov'è.
- **Camera sola.** Se staccando resta una sola camera, la prenotazione multipla si elimina e le due prenotazioni restano separate. Quelle dei portali restano anche con una camera.
- **Nomi già in archivio.** Un ospite viene riconosciuto solo se nel file c'è anche la data di nascita; altrimenti ne nasce uno nuovo.
- **Portali.** Se da un portale arrivano più camere, la prenotazione multipla nasce da sola.

## Vedi anche

- [Prenotazioni](prenotazioni.md)
- [Scheda della prenotazione](prenotazione.md)
- [Prenotare una piazzola](prenotazione-piazzola.md)
- [Conto e partenza](conto-e-partenza.md)
- [Gruppi](../configurazione/gruppi.md)
- [Listini nuovi](../configurazione/listini-nuovi.md)
