---
title: Assegna piazzole
description: "Gli arrivi dei prossimi giorni senza numero, con la piazzola proposta per ognuno e, se non ce n'è una libera, chi spostare."
percorso: Prenotazioni ▸ Assegna piazzole
pagina: AssegnaPiazzole.vue
---

# Assegna piazzole

Dà il numero alle prenotazioni in piazzola che non l'hanno ancora: il programma propone, tu confermi o cambi.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ **Assegna piazzole**. Anche da **Piazzole da assegnare** nella [Home](home.md) e dal piede della [Situazione del giorno](situazione-del-giorno.md)
    - **Quando si usa:** la sera prima o qualche giorno prima degli arrivi, quando sai chi viene davvero

---

## A cosa serve

Domani arrivano dodici mezzi e nessuno ha un numero. Apri la schermata: dieci righe sono pronte, ognuna con la piazzola più piccola che va bene, così le grandi restano per chi ne ha bisogno. Premi ++f2++ e sono assegnate. Restano due righe rosse: per una basta spostare un altro cliente, per l'altra serve una telefonata.

La voce del menu c'è solo se hai un campeggio.

## Prima di cominciare

- Le [prenotazioni in piazzola](prenotazione-piazzola.md), con mezzo, lunghezza e ampere: senza questi dati il programma non può sapere se la piazzola va bene.
- Le misure, gli ampere e i mezzi ammessi delle piazzole in [Camere e tipologie](../configurazione/camere-e-tipologie.md). Un dato che manca non esclude nessuno.

## La schermata

![Assegna piazzole](../assets/img/front-office/assegna-piazzole.png)

- **In alto:** il periodo degli arrivi e quanti sono, pronti e da guardare. All'apertura sono i prossimi 7 giorni.
- **Pronte da confermare:** le righe con una proposta.
- **Senza una piazzola adatta:** quelle da risolvere, con il motivo.
- **Assegnate adesso** e **Non riuscite:** dopo una conferma, l'esito di ogni riga. Restano finché non premi **Nascondi**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Date | Arrivo, partenza e notti |
| Ospite | Cliccando il nome si apre la prenotazione. Sotto: persone, mezzo, lunghezza, ampere, targa e categoria richiesta |
| **Opzione** | La prenotazione non è ancora confermata |
| Lucchetto | *Prenotazione bloccata: dopo, il numero non cambia* |
| *Piazzola &lt;numero&gt; · proposta* | La **più piccola** fra quelle adatte e libere per tutto il soggiorno. Quelle senza misure vengono per ultime |
| Elenco delle piazzole | *Libere e adatte*, poi *Libere, ma non adatte* con il motivo. *Non adesso* lascia la riga da parte |
| Sotto la piazzola | Misure, lunghezza massima del mezzo, ampere e zona. Se il campeggio ha più strutture, anche il nome della struttura |
| Bordo della riga | Verde se è pronta, giallo se c'è qualcosa da controllare, rosso se manca la piazzola |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Conferma** | Assegna quella riga |
| **Conferma tutte** (++f2++) | Assegna tutte le righe con una piazzola scelta. Il numero fra parentesi dice quante sono |
| **Sposta e assegna** | Sposta i clienti indicati e assegna la piazzola che si libera, tutto insieme |
| **Rileggi** | Rilegge gli arrivi e rifà le proposte |
| **Tableau** | Apre il [Tableau](tableau.md) |

## Come si fa

### Assegnare le piazzole

1. Scegli il periodo: **Oggi**, **Prossimi 3 giorni**, **7**, **14** o **30**, oppure le tue date.
2. Scorri le righe pronte. Se una proposta non ti piace, scegli un'altra piazzola dall'elenco, oppure *Non adesso*.
3. Premi **Conferma tutte**, o **Conferma** su una riga sola.
4. Leggi l'esito in **Assegnate adesso**.

Le proposte tengono conto l'una dell'altra. Dopo una conferma l'elenco si rilegge e le altre proposte possono cambiare numero: è normale.

### Quando non c'è una piazzola

Guarda che cosa c'è scritto sotto la riga.

| Che cosa leggi | Che cosa fare |
|---|---|
| *Piazzola &lt;numero&gt; si libera spostando:* con uno o più nomi | Controlla chi si sposta e dove, poi premi **Sposta e assegna**. Cliccando un nome apri la sua prenotazione |
| *Nessuna piazzola libera è adatta*, con le ragioni: *4 libere: 3 sono troppo corte per 9,5 m, 2 non hanno 16 ampere* | Se per te va bene, scegline una dalle *non adatte*: un ampere in meno a volte si può accettare, due metri no |
| *Neanche spostando altre prenotazioni si libera una piazzola adatta: …* | Vedi i passi qui sotto |

Quando nemmeno spostando si risolve:

1. Clicca il nome e, nella prenotazione, prova un'altra **Categoria**: sotto leggi subito quante ne ha libere. Il prezzo della piazzola cambia, quindi avvisa il cliente.
2. Se il cliente può, prova altre date.
3. Controlla se una piazzola giusta è occupata da una prenotazione **Bloccata**: quelle il programma non le propone mai da spostare. Se il cliente è d'accordo, togli il blocco e premi **Rileggi**.
4. Guarda se una piazzola è **fuori servizio** e può tornare in uso.
5. Se il cliente accetta di cambiare posto a metà soggiorno, usa [Cambiare alloggio da una data](cambiare-alloggio.md).

Si spostano solo prenotazioni non bloccate e non ancora arrivate, e sempre nella stessa struttura.

### Lavorare in due

Due postazioni possono assegnare insieme. Se un collega ha già assegnato una riga alla stessa piazzola, la trovi fra le assegnate con scritto *da un'altra postazione*. Se le ha dato un numero diverso leggi *intanto un altro le ha dato la piazzola &lt;numero&gt;*: vale il suo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun arrivo in piazzola senza numero in questo periodo.* | Sono tutti a posto | Niente, o allarga il periodo |
| *&lt;n&gt; arrivi di prima del &lt;data&gt; sono ancora senza numero: allarga il periodo per vederli.* | Chi doveva arrivare nei giorni scorsi non ha ancora un numero | Cambia il periodo in alto |
| *Nessuna piazzola della categoria è libera per tutto il periodo* | La categoria è piena, o il posto c'è ma non sempre nella stessa piazzola | Vedi [Quando non c'è una piazzola](#quando-non-ce-una-piazzola) |
| *La categoria non ha piazzole* | In archivio non ce n'è nessuna di quella categoria | Creale in [Camere e tipologie](../configurazione/camere-e-tipologie.md), o cambia categoria |
| *Non ammette &lt;mezzo&gt;* / *Il mezzo è lungo &lt;n&gt; m, la piazzola ne tiene &lt;n&gt;* / *Ha &lt;n&gt; ampere, ne servono &lt;n&gt;* / *Tiene &lt;n&gt; persone, sono &lt;n&gt;* | Perché una piazzola non è adatta | Scegline un'altra, o accettala |
| *Stessa piazzola di &lt;ospite&gt;, negli stessi giorni: cambiane una* | Hai scelto lo stesso numero per due arrivi | Cambiane uno: finché resta così non partono |
| *Piazzola &lt;numero&gt; non è più libera: è tornata la proposta* | L'ha presa un altro | Conferma la proposta o scegline un'altra |
| *Più persone del massimo* | Una o più righe superano i posti della piazzola | **Assegna lo stesso**, o torna indietro e cambia piazzola |
| *Nessuna riga ha una piazzola da confermare.* | Hai premuto ++f2++ senza righe pronte | Scegli almeno una piazzola |
| *&lt;Ospite&gt;: non assegnata, il motivo è sotto il nome.* / *&lt;n&gt; righe non sono state assegnate: il motivo è sotto ogni nome.* | Il servizio ha rifiutato | Leggi il motivo e riprova |
| *&lt;Ospite&gt;: non riuscita, il motivo è in cima all'elenco.* | La prenotazione non è più in elenco | Leggi il riquadro **Non riuscite** |
| *&lt;Ospite&gt;: già assegnata a Piazzola &lt;numero&gt; da un'altra postazione.* | Un collega ha confermato prima di te, la stessa piazzola | Niente: è a posto |
| *intanto un altro le ha dato la piazzola &lt;numero&gt;* | Un collega le ha dato un altro numero | Se la vuoi altrove apri la prenotazione |
| *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; ha già la piazzola &lt;numero&gt;: rileggi l'elenco* | L'elenco che vedi è vecchio | Premi **Rileggi** |
| *La piazzola &lt;numero&gt; è fuori servizio* | L'hanno chiusa nel frattempo | Scegline un'altra |
| *… Apri la prenotazione e scegli lì la piazzola e il prezzo* | Per quella riga i totali possibili sono due, e qui non si possono scegliere | Clicca il nome e scegli nella [prenotazione](prenotazione-piazzola-modifiche.md) |

## Note

- Assegnare il numero non cambia il prezzo.
- Il numero si dà anche dalla [prenotazione](prenotazione-piazzola.md), oppure nel [Tableau](tableau.md) trascinando la barra dalla riga *Senza numero* alla piazzola.
- Per togliere un numero già dato apri la prenotazione e scegli *da assegnare*.

## Vedi anche

- [Prenotare una piazzola](prenotazione-piazzola.md)
- [Tableau](tableau.md)
- [Sostituzione piazzola](sostituzione-piazzola.md)
- [Camere e tipologie](../configurazione/camere-e-tipologie.md)
