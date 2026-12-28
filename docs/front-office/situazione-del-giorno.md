---
title: Situazione del giorno
description: "Le camere del giorno in quattro colonne: chi arriva, chi parte, chi resta e cosa è libero."
percorso: Ricevimento ▸ Situazione del giorno
pagina: SituazioneGiorno.vue
---

# Situazione del giorno

Tutte le camere in un giorno a scelta, divise fra arrivi, partenze, ospiti in casa e camere libere. Da ogni camera si raggiungono le operazioni del banco.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Situazione del giorno**
    - **Quando si usa:** durante il turno, per seguire arrivi, partenze e pulizie

---

## A cosa serve

La mattina di sabato la governante chiede da dove cominciare. Clicchi **Da pulire** e vedi solo quelle camere; quelle in cui oggi arriva qualcuno riportano anche il nome di chi le occuperà. Quando la 112 è pronta la scegli e premi **Pulita**. Un cambio di ospite nella stessa camera compare due volte: fra chi parte e fra chi arriva.

## Prima di cominciare

- Le camere devono esistere in [Camere e tipologie](../configurazione/camere-e-tipologie.md).

## La schermata

![Situazione del giorno](../assets/img/front-office/situazione-del-giorno.png)

- **Fascia in alto**: il giorno, la casella *Camera o ospite* e i comandi, che agiscono sulla camera selezionata.
- **Contatori**: il numero di camere per stato. Cliccandone uno restano solo quelle camere.
- **Quattro colonne**: **Arrivano**, **Partono**, **In casa** e **Libere**. In fondo a ogni colonna, chi non ha ancora la camera o la piazzola.
- **Piede**: gli alloggi **Libere da vendere**, tipologia per tipologia, e gli arrivi in piazzola ancora senza numero.

La data ha accanto le scritte *oggi*, *domani*, *tra N giorni*: cliccandola torni a oggi.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Tutte**, **Arrivi**, **Partenze**, **In casa**, **Libere**, **Riservate**, **Da pulire**, **Fuori servizio** | Contatori che fanno anche da filtro |
| **Tutti**, **Hotel**, **Villaggio**, **Campeggio** | Il settore mostrato. Con un settore solo il comando non c'è: vedi [Hotel, villaggio e campeggio insieme](settori.md) |
| **Tipologia** | **Tutte** o una sola tipologia |
| **Arrivano** | Camere con un arrivo nel giorno e totale delle persone. *parte &lt;ospite&gt;* avvisa che la camera è ancora di chi lascia |
| **Partono** | Camere in partenza. Accanto al titolo, *&lt;n&gt; da fare, &lt;n&gt; già partite*: conta tutto il giorno, anche se hai scelto un filtro. Chi è già partito si legge fra le **Libere**. *poi arriva &lt;cognome&gt;* indica che la camera serve di nuovo in giornata |
| **In casa** | Ospiti che restano, o che sono già arrivati (*arrivato*). *da registrare* indica una prenotazione con l'arrivo già passato e senza check-in |
| **Libere** | Camere senza ospiti, con quelle da pulire in testa. Comprende le riservate e le fuori servizio (*non vendibile*) |
| *libera fino al &lt;data&gt;* | Il prossimo arrivo sulla camera |
| **Libere da vendere** | Gli stessi numeri del [Tableau](tableau.md): comprende la camera che si libera in giornata e toglie chi ha prenotato senza camera |
| *&lt;n&gt; arrivi in piazzola senza numero* | Nel piede; cliccando si apre [Assegna piazzole](assegna-piazzole.md) |
| *nessun arrivo in vista* | Nessun arrivo nei 60 giorni successivi |
| *riservata fino al &lt;data&gt;* | Camera chiusa per un allotment, di cui leggi il nome: non è fra le **Libere da vendere** |
| *Contratto: &lt;titolare&gt;* | Piazzola di un [contratto stagionale](contratti-stagionali.md): è fra le **Riservate** e non è fra le **Libere da vendere**. Un doppio clic apre il contratto |
| *&lt;n&gt; rate scadute dei contratti* | Nel piede; cliccando si apre [Rate dei contratti](rate-contratti.md) |
| *Lasciata da &lt;cognome&gt;* | Camera liberata oggi |
| *Senza camera*, *Senza piazzola* (o la parola scelta per il villaggio, per esempio *Senza bungalow*) | Una prenotazione che non ha ancora il suo alloggio. Si vede dal giorno di arrivo a quello di partenza e conta fra arrivi, ospiti in casa e partenze, come nella [Home](home.md) |

Fermando il mouse su una camera vedi pulizia, ospite, soggiorno, persone e trattamento.

La piazzola 2 si legge *P 2* e il bungalow 101 *B 101*. Nella casella *Camera o ospite* scrivi il numero, la sigla o il nome: *101*, *b 101*, *b101*, *bungalow 101*.

Se leggi *Piazzola cod. 12* o *Camera cod. 12*, l'elenco degli alloggi non si è letto: quello è il codice d'archivio, non il numero. Controlla la rete e riapri la schermata.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Check-in** | Apre l'[arrivo](arrivo.md) con i dati della prenotazione. Per una piazzola un avviso dice che non si può ancora fare |
| **Assegna** | Su chi è senza camera o piazzola: gli dà un alloggio |
| **Cambio camera** | Sposta il soggiorno intero in una camera libera nel giorno. Su chi è senza alloggio fa come **Assegna** |
| **Addebito** | Apre il conto della camera e la finestra dell'addebito |
| **Pulita** | *Segna la camera pulita o da pulire* |
| **Stampa** | Prepara la stampa della situazione del giorno |
| **Conto** (colonna **Partono**) | Apre [Conto e partenza](conto-e-partenza.md) sulla camera |
| **Ricevuta fiscale** (tasto destro) | Apre il conto della camera, da cui emetti il documento |
| **Stampa addebiti**, **Riepilogo addebiti** (tasto destro) | Stampano gli addebiti già registrati, senza ricalcolare il conto |
| **Schedina P.S.** (tasto destro) | Apre [Questura e ISTAT](../adempimenti/questura-e-istat.md) |
| **Sostituzione camera**, **Trasferimento ospiti** (tasto destro) | Aprono le due schermate con camera e giorno già scritti |
| **Disponibilità** (tasto destro) | Apre la [Disponibilità](disponibilita.md) |

## Come si fa

### Registrare un arrivo

1. Nella colonna **Arrivano** premi **Check-in** sulla camera.
2. Completa e salva l'arrivo.
3. Torna alla situazione: la camera è fra quelle **In casa**.

### Prenotare una camera libera

1. Fai doppio clic su una camera della colonna **Libere**.
2. Si apre una prenotazione nuova con la camera e il giorno già scritti.

### Dare la camera a chi non ce l'ha

1. Trova la riga *Senza camera* o *Senza piazzola*, in fondo alla colonna.
2. Premi **Assegna**.
3. Scegli l'alloggio. L'elenco ha solo quelli del suo settore, liberi per **tutto** il soggiorno, anche se si liberano il giorno dell'arrivo. Prima vengono quelli della sua tipologia.
4. Premi **Assegna**: compare *&lt;ospite&gt;: senza camera → camera &lt;numero&gt;*.

Se scegli un'altra tipologia, prima di registrare leggi che cosa succede al prezzo. Con un doppio clic sulla riga apri la prenotazione.

### Seguire una camera che cambia ospite in giornata

Nell'immagine Martin lascia la 208 e Moretti la occupa lo stesso giorno. Le righe sono due: in **Partono** chi va via, con *poi arriva Moretti*; in **Arrivano** chi entra, con *parte Martin Francesca*. Le due righe ci sono anche nella stampa.

### Vedere le piazzole a contratto

1. Scegli **Campeggio** e premi **Riservate**.
2. Ogni riga dice di chi è il contratto e fino a quando. Con un doppio clic lo apri.

![Le piazzole a contratto](../assets/img/front-office/situazione-contratti.png)

### Cambiare camera a un ospite

1. Clicca la camera dell'ospite.
2. Premi **Cambio camera**.
3. Scegli la **Nuova camera** fra quelle libere nel giorno.
4. Premi **Sposta**: compare *&lt;ospite&gt;: camera &lt;vecchia&gt; → &lt;nuova&gt;*.

Se la nuova camera è di un'altra tipologia, prima di spostare una prenotazione leggi il totale: resta quello della tipologia prenotata. Verso una piazzola, o viceversa, si continua nella scheda che si apre.

Si sposta tutto il soggiorno, comprese le notti già passate. Per spostare l'ospite solo da oggi in poi usa [Trasferimento ospiti](trasferimento-ospiti.md).

### Segnare una camera pulita

1. Clicca la camera.
2. Premi **Pulita**: l'icona *Da pulire* scompare. Premendo di nuovo la camera torna da pulire.

### Stampare la situazione

1. Premi **Stampa**.
2. Scegli **Giorno**, **Formato** (**Standard** o **Nuovo**), **Settore** e **Tipologia**.
3. Conferma: si apre il PDF, una riga per camera. In fondo all'elenco c'è chi è *Senza camera* o *Senza piazzola*, nel settore della sua tipologia.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegli prima una camera* | Hai premuto un comando senza selezionare una camera | Clicca una camera e ripeti |
| *La camera &lt;numero&gt; non ha arrivi da registrare* | **Check-in** su una camera senza arrivi nel giorno | Scegli una camera della colonna **Arrivano** |
| *Il cambio camera serve a una camera occupata o in arrivo* | La camera scelta è libera | Scegli la camera dell'ospite |
| *&lt;ospite&gt; parte in giornata: non c’è un soggiorno da spostare. Per &lt;ospite&gt;, che arriva, scegli la riga in «Arrivano».* | Hai premuto **Cambio camera** su chi parte, in una camera che si riempie lo stesso giorno | Scegli la riga di chi arriva |
| *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; è bloccata: togli il blocco per cambiare camera.* | La camera è promessa al cliente | Apri la prenotazione e togli il blocco |
| *Piazzola &lt;numero&gt;: le pulizie si segnano solo per camere e alloggi* | Hai premuto **Pulita** su una piazzola | Niente: le piazzole non si puliscono |
| *Non ci sono camere libere in cui spostare l’ospite* | Nel giorno non c'è nessuna camera libera | Usa [Sostituzione camera](sostituzione-camera.md) |
| *Non ci sono camere libere per tutto il soggiorno di &lt;ospite&gt;: guarda la Disponibilità o sposta un'altra prenotazione dal tableau* (o *piazzole*) | Hai premuto **Assegna**, ma nessun alloggio del settore è libero per tutte le notti | Libera un alloggio dal [Tableau](tableau.md), o cambia tipologia o date nella prenotazione |
| *Senza camera: prima va assegnata* (o *Senza piazzola*) | Pulizia, sostituzione e trasferimento vogliono un alloggio | Premi prima **Assegna** |
| *&lt;Funzione&gt;: la camera &lt;numero&gt; non è occupata* | Schedina, addebiti e conto valgono solo per camere occupate | Scegli una camera occupata |
| *Camera &lt;numero&gt;: fuori servizio* | Doppio clic su una camera fuori servizio | Rimettila in servizio dal [Tableau](tableau.md) |
| *La camera &lt;numero&gt; è occupata la notte del &lt;data&gt; (&lt;movimento&gt;)* | La nuova camera non è libera per tutto il soggiorno | Scegline un'altra |
| *Il &lt;data&gt; è prima dell'esercizio &lt;anno&gt;* / *Il &lt;data&gt; è dopo l'esercizio &lt;anno&gt;* | La stampa chiede un giorno fuori dall'esercizio aperto | Cambia giorno, o entra nell'esercizio giusto |
| *Piazzole dei contratti non aggiornate: controlla prima di assegnare* | Le piazzole a contratto non si sono lette: una potrebbe sembrare libera | Rileggi la schermata: l'avviso si toglie da solo quando la lettura riesce |
| *Rate dei contratti non disponibili* | Le rate non si sono lette | Controlla la rete e riapri la schermata |

## Note

- **Prenotazioni riportate dal vecchio anno.** Una prenotazione ricopiata nel nuovo esercizio si conta **una volta sola**. Vale qui, nella Home, nel Tableau, in Disponibilità e Statistiche, negli arrivi e nelle partenze previsti, al ristorante e nel riepilogo delle presenze con le previsioni.
- Se la copia nuova è stata poi cambiata (date, persone o totale) il programma non può essere certo che sia la stessa: si vedono **tutte e due**. Controlla e annulla quella vecchia.
- Una prenotazione con la data di arrivo già passata e mai registrata compare fra gli ospiti **In casa** con la scritta *da registrare*: premi **Check-in**, oppure segnala come no show o annullata. Finché non è registrata non ha un conto.
- Se in giornata una camera cambia ospite, i comandi riguardano la riga scelta: in **Partono** chi lascia la camera, in **Arrivano** chi la occuperà.
- Se in giornata una camera cambia ospite, il cambio camera di chi arriva si fa dalla colonna **Arrivano**.
- Se un ospite fa il check-out prima della data prevista, la camera resta **In casa** finché sull'arrivo non accorci la partenza.
- Il titolare di un contratto non conta fra arrivi, partenze e ospiti in casa. Se il contratto cambia piazzola, dal giorno del cambio quella di prima è libera.

## Vedi anche

- [Hotel, villaggio e campeggio insieme](settori.md)
- [Tableau](tableau.md)
- [Conto e partenza](conto-e-partenza.md)
- [Arrivi e partenze](arrivi-e-partenze.md)
- [Contratti stagionali](contratti-stagionali.md)
- [Sostituzione camera](sostituzione-camera.md)
- [Trasferimento ospiti](trasferimento-ospiti.md)
