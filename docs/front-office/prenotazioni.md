---
title: Prenotazioni
description: "L'elenco delle prenotazioni: cercarle, filtrarle, aprirle, duplicarle, annullarle e passare al check-in."
percorso: Prenotazioni ▸ Prenotazioni
pagina: PrenotazioniView.vue
---

# Prenotazioni

L'elenco delle prenotazioni dell'albergo. Da qui ne inserisci di nuove, trovi quelle già registrate e fai le operazioni più frequenti senza aprirle.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ Prenotazioni
    - **Quando si usa:** ogni giorno, per rispondere a un ospite, registrare una richiesta o preparare gli arrivi

---

## A cosa serve

Un ospite telefona per sapere se la sua prenotazione è confermata: scrivi il cognome nella ricerca e leggi subito date, camera, stato, caparra e totale. Se vuole cambiare qualcosa, un doppio clic apre la scheda.

L'elenco serve anche a controllare il lavoro da fare: chi arriva oggi, quali opzioni aspettano una conferma, quali prenotazioni sono ancora senza caparra.

Comprende tutte le prenotazioni ancora attive e quelle con arrivo nell'ultimo anno. Dopo il check-in il soggiorno si segue da [Arrivi](arrivi.md).

## Prima di cominciare

- Le camere e le loro tipologie: [Camere e tipologie](../configurazione/camere-e-tipologie.md)
- I [trattamenti](../configurazione/trattamenti.md) e almeno un listino: [Listini nuovi](../configurazione/listini-nuovi.md) o [Listino prezzi](../configurazione/listino-prezzi.md)

## La schermata

![Prenotazioni](../assets/img/front-office/prenotazioni.png)

- **Fascia in alto:** i comandi, la casella di ricerca e il pulsante dei filtri con il numero di quelli attivi.
- **Gruppi pronti:** una fila di pulsanti, ognuno con il numero di prenotazioni che contiene. All'apertura è scelto **Da arrivare**.
- **Tutti**, **Hotel**, **Villaggio**, **Campeggio:** il settore, se ne hai più d'uno. Vedi [Hotel, villaggio e campeggio insieme](settori.md).
- **Filtri attivi:** un'etichetta per ogni filtro; con la **X** lo togli, con **Togli tutti** li togli insieme.
- **Elenco:** una riga per prenotazione. Fermando il mouse su una riga compare una scheda con soggiorno, ospiti, trattamento, note e saldo.
- **Piede:** numero di prenotazioni, persone, caparre e totale dell'elenco che vedi.

## Campi e indicatori

**Gruppi pronti**

| Elemento | Descrizione |
|---|---|
| **Da arrivare** | Prenotazioni confermate e opzioni non ancora arrivate |
| **Arrivano oggi** | Quelle con arrivo nella giornata |
| **Opzioni da confermare** | Le prenotazioni in attesa di conferma |
| **Senza caparra** | Quelle per cui non risulta una caparra |
| **Annullate** | Le prenotazioni annullate, comprese quelle chiuse per scadenza dell'opzione |
| **No show** | Gli ospiti che non si sono presentati |
| **Tutte** | L'elenco completo |

**Colonne**

| Elemento | Descrizione |
|---|---|
| **Num.** | Numero della prenotazione |
| **Soggiorno** | Arrivo (con *oggi* o *domani*), partenza e notti |
| **Ospite** | Nome, nazione, persone e presenza di note |
| **Camera** | Numero della camera e, sotto, la tipologia. Il trattino vuol dire che non è ancora assegnata |
| **Multipla** | Numero e nome della prenotazione con più camere di cui fa parte. Compare solo se ce ne sono; cliccandola vedi solo le sue camere |
| **Tratt.** | Trattamento. Vuoto per le piazzole |
| **Agenzia** | Agenzia della prenotazione |
| **Stato** | Confermata, Opzione, Scaduta, Annullata o No show. Per le opzioni è indicata anche la scadenza: *scaduta*, *scade oggi*, *scade domani* o *fino al* giorno |
| **Caparra** | Importo ricevuto, oppure *manca* |
| **Totale** | Totale della prenotazione |

**Filtri**

| Elemento | Descrizione |
|---|---|
| **Periodo di arrivo** | Qualsiasi data, Oggi, Domani, Questa settimana, Prossima settimana, Prossimi 7 giorni, Questo mese, Prossimo mese, Prossimi 30 giorni o Date a scelta |
| **Arrivo dal**, **al** | Le date, quando il periodo è a scelta |
| **Ospite**, **Camera**, **N. pratica** | Il testo o il numero da cercare |
| **Caparra** | Tutte, Ricevuta o Manca |
| **Agenzia** | Un'agenzia, oppure **Diretta** per le prenotazioni senza agenzia |
| **Trattamento**, **Tipologia camera**, **Nazione** | Uno dei valori dell'archivio |
| **Data prenotazione** | Il giorno in cui è stata registrata |
| **Notti almeno** | La durata minima del soggiorno |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo** | Apre una [scheda della prenotazione](prenotazione.md) vuota |
| **Nuova multipla** | Inserisce insieme più camere per una famiglia o un gruppo: vedi [Prenotazione con più camere](prenotazione-piu-camere.md) |
| **Modifica** | Apre la prenotazione scelta; lo stesso fa il doppio clic |
| **Duplica** | Prepara una prenotazione nuova uguale a quella scelta, senza ospite, camera, caparra, pratica, transfer e note |
| **Elimina** | **Annulla** la prenotazione scelta: non la cancella, resta nel gruppo **Annullate** |
| **Check-in** | Apre un arrivo nuovo con i dati della prenotazione. Per una piazzola non si può ancora fare |
| **Stampa** | Chiede il periodo e stampa le prenotazioni attive; sono proposti i prossimi 30 giorni |
| **Excel** | Salva in un file l'elenco come lo vedi, con i filtri attivi |
| **Filtri** | Apre la finestra dei filtri: **Applica** li mette in uso, **Azzera** li svuota |

Con il tasto destro su una riga trovi anche:

| Comando | Effetto |
|---|---|
| **Apri la maschera** | Apre la scheda della prenotazione |
| **Apri la prenotazione multipla** | Apre l'insieme delle camere, se la prenotazione ne fa parte |
| **Registra la caparra** | Apre la scheda sulla parte **Prezzo e conto** |
| **Invia conferma** | Prepara l'email di conferma con il voucher |
| **Vedi nel tableau** | Apre il [Tableau](tableau.md) alla data di arrivo, con la prenotazione in evidenza. Vale per quelle attive con una camera assegnata |
| **Annulla la prenotazione** | Come **Elimina** |

**Check-in**, **Registra la caparra**, **Invia conferma** e **Annulla la prenotazione** ci sono solo per le prenotazioni confermate e le opzioni.

## Come si fa

### Trovare una prenotazione

1. Scrivi nella casella **Ospite, numero, camera o pratica**.
2. Se non compare, premi **Tutte**: la prenotazione può essere annullata o segnata come no show.
3. L'elenco mostra solo le righe che corrispondono; fai doppio clic su quella giusta per aprirla.

### Filtrare l'elenco

1. Premi il pulsante dei filtri nella fascia in alto.
2. Compila uno o più campi.
3. Premi **Applica**.
4. L'elenco si restringe e sopra compaiono le etichette dei filtri attivi.

### Annullare una prenotazione

1. Clicca la prenotazione.
2. Premi **Elimina**.
3. Conferma la domanda *Annullare la prenotazione?*
4. Compare il messaggio di conferma, la prenotazione passa fra le **Annullate** e la camera torna libera.

Se la prenotazione fa parte di una multipla, il programma chiede anche che cosa fare della sua caparra: vedi [Prenotazione con più camere](prenotazione-piu-camere.md).

### Fare il check-in

1. Clicca la prenotazione dell'ospite.
2. Premi **Check-in**.
3. Si apre la [scheda dell'arrivo](arrivo.md) con i dati già compilati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Seleziona prima una prenotazione* | Hai premuto un comando senza scegliere una riga | Clicca la prenotazione e riprova |
| *La prenotazione &lt;numero&gt;/&lt;anno&gt; non è attiva* | È già arrivata, annullata, scaduta o segnata come no show | Per un ospite arrivato lavora da [Arrivi](arrivi.md) |
| *Nessuna prenotazione di questo settore nel periodo.* | Hai premuto **Stampa** con un settore che in quelle date non ha niente | Cambia periodo o settore |
| *Annullare la prenotazione?* | Conferma prima dell'annullamento | Conferma, oppure torna indietro |
| *Prenotazione n. &lt;numero&gt;/&lt;anno&gt; annullata* | L'annullamento è riuscito | Niente |

## Note

!!! warning "L'annullamento non si può disfare"

    Una prenotazione annullata non torna attiva. Se l'ospite cambia idea, usa **Duplica** e completa la nuova con ospite e camera.

- Su uno schermo stretto spariscono le colonne **Multipla**, **Tratt.**, **Agenzia** e **Caparra**: i dati restano nella scheda che compare fermando il mouse sulla riga.
- Le note si vedono solo per le prenotazioni di quest'anno e dell'anno scorso.

## Vedi anche

- [Scheda della prenotazione](prenotazione.md)
- [Prenotare una piazzola](prenotazione-piazzola.md)
- [Assegna piazzole](assegna-piazzole.md)
- [Prenotazione con più camere](prenotazione-piu-camere.md)
- [Opzioni in scadenza](opzioni-in-scadenza.md)
- [Disponibilità](disponibilita.md)
- [Arrivi da prenotazione](arrivi-da-prenotazione.md)
