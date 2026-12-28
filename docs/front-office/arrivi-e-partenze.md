---
title: Arrivi e partenze
description: "Gli elenchi di arrivi previsti, partenze, sistemazioni e ospiti in casa, da filtrare, stampare ed esportare."
percorso: Ricevimento ▸ Arrivi e partenze
pagina: ArriviPartenze.vue
---

# Arrivi e partenze

Quattro elenchi per sapere chi arriva, chi parte e chi è in casa in un giorno o in un periodo, con filtri, stampa ed esportazione.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Arrivi e partenze**
    - **Quando si usa:** per preparare la giornata o la settimana e dare gli elenchi ai reparti

---

## A cosa serve

Venerdì prepari il fine settimana. In **Arrivi previsti** scegli **Prossimi 7 giorni** e accendi **Solo senza camera**: restano le prenotazioni a cui assegnare una camera. Poi togli il filtro e stampi l'elenco nel formato **Inservienti** per la governante.

## Prima di cominciare

- Gli elenchi si basano su [prenotazioni](prenotazioni.md) e [arrivi](arrivi.md) già inseriti.

## La schermata

![Arrivi e partenze](../assets/img/front-office/arrivi-e-partenze.png)

A sinistra scegli l'elenco; a destra ci sono i filtri e le righe, con i totali in fondo.

- **Arrivi previsti**: le prenotazioni in arrivo.
- **Partenze previste**: le partenze secondo le prenotazioni, con e senza agenzia.
- **Sistemazioni in partenza**: le partenze secondo gli arrivi registrati, camera per camera. Riguarda solo l'hotel, non il camping.
- **Ospiti in casa**: chi è presente nella notte, una riga per ospite. Comprende chi arriva e parte nello stesso giorno.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Tutti**, **Hotel**, **Villaggio**, **Campeggio** | Il settore, se ne hai più d'uno: vedi [Hotel, villaggio e campeggio insieme](settori.md). Vale anche per stampe, Excel e PDF |
| Periodo | **Oggi**, **Domani**, **Prossimi 7 giorni**, **Questo mese**, oppure **Dal** e **Al** con **Applica** |
| **Agenzia**, **Gruppo**, **Tramite**, **Tipo mezzo**, **Trattamento**, **Tipologia**, **Inserviente** | Filtri degli arrivi previsti; negli altri elenchi compaiono solo quelli utili |
| **Escludi quella scelta** | Mostra tutte le righe tranne quelle della voce scelta |
| **Solo attive** | Solo le prenotazioni ancora da arrivare; è acceso all'apertura |
| **Solo senza camera** | Solo le prenotazioni con la camera *da assegnare* |
| **Escludi in attesa** | Nelle partenze previste toglie le opzioni; è acceso all'apertura |
| Ordine | **Alfabetico**, per data o per **Camera**, secondo l'elenco |
| **Stato** | Per le prenotazioni: *Confermata*, *Opzione*, *Arrivata*, *Scaduta*, *No show*, *Annullata*. Per le sistemazioni: *In casa*, *Partito* |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Stampa l'elenco scelto con gli stessi filtri |
| **Excel** | Scarica l'elenco in un foglio di calcolo |
| **PDF** | *L'elenco così come si vede* |
| **Azzera** | Toglie i filtri |
| Doppio clic su una riga | Apre la prenotazione o l'arrivo |

## Come si fa

### Trovare gli arrivi senza camera

Per le piazzole è più comodo [Assegna piazzole](assegna-piazzole.md).

1. Clicca **Arrivi previsti**.
2. Scegli il periodo.
3. Accendi **Solo senza camera**.
4. Fai doppio clic su una riga: si apre la prenotazione, dove assegni la camera.

### Stampare gli arrivi per un reparto

1. In **Arrivi previsti** imposta periodo e filtri.
2. Premi **Stampa**.
3. Scegli il **Formato**: **Inservienti**, **Ristorante**, **Generale**, **Spiaggia**, **Front-office**, **Contabilità** o **Tavoli ristorante**.
4. Premi **Stampa**: si apre il PDF.

### Esportare l'elenco che vedi

1. Imposta filtri e ordine.
2. Premi **Excel** o **PDF**: il file contiene le righe mostrate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Niente da stampare con questi filtri.* | L'elenco è vuoto | Cambia i filtri o svuota la ricerca |
| *Manca il modello di stampa* | Sul server manca il modello del PDF | Usa **PDF** e avvisa l'assistenza |
| *Il servizio non risponde* | Durante una stampa il collegamento al servizio si è interrotto | Controlla la rete e riprova |

## Note

- La stampa delle **Partenze previste** comprende anche i clienti diretti: per loro la colonna *Age.* resta vuota. Prima, su PostgreSQL, uscivano solo le prenotazioni con un'agenzia: ora l'elenco può essere molto più lungo.
- Una prenotazione ricopiata nel nuovo esercizio si conta una volta sola, a video e in stampa: vedi [Situazione del giorno](situazione-del-giorno.md).
- Il testo scritto in *Cerca ospite o camera* vale per l'elenco a video, per **Stampa**, per **Excel** e per **PDF**.
- **Sistemazioni in partenza** e **Ospiti in casa** elencano solo gli arrivi in camera: con il settore **Campeggio** sono vuoti.
- Su uno schermo stretto si vedono le sei colonne principali. Excel e PDF le hanno tutte.
- La stampa degli **Ospiti in casa** ha un ordine suo, che può essere diverso da quello scelto a video. Per averlo uguale usa **PDF**.
- Se il collegamento si interrompe, l'elenco può risultare vuoto senza nessun avviso: se non ti aspettavi un elenco vuoto, controlla la rete.
- Se scrivi **Dal** e **Al** invertiti, il programma li riordina.

## Vedi anche

- [Situazione del giorno](situazione-del-giorno.md)
- [Prenotazioni](prenotazioni.md)
- [Arrivi](arrivi.md)
- [Stampe](stampe.md)
