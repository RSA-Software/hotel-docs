---
title: Planning risorse
description: "Ombrelloni giorno per giorno, campi e sale ora per ora: prenotare, spostare e allungare trascinando."
percorso: Risorse ▸ Planning
pagina: risorse/Planning.vue
---

# Planning risorse

Le risorse in riga e il tempo in colonna: tre settimane per ciò che si prenota a giornata, un giorno per ciò che si prenota a ore.

!!! info "In sintesi"

    - **Dove si trova:** Risorse ▸ **Planning**
    - **Quando si usa:** per i campi e le sale, e per vedere quali giorni sono liberi

---

## A cosa serve

Qualcuno chiede il campo da padel dalle 18 alle 19:30. Scegli **Campi da padel**, vai al giorno, trascini sulle ore libere, scrivi il nome e premi
**Prenota**. Se poi chiama per spostarsi, trascini la barra.

## Prima di cominciare

- Serve almeno una categoria con le sue risorse: vedi [Risorse prenotabili](../configurazione/risorse.md).
- I permessi sono gli stessi della [Mappa risorse](risorse-mappa.md).

## La schermata

![Planning risorse, a giornata](../assets/img/front-office/risorse-planning.png)

- **In alto**: frecce, **Oggi**, periodo in vista (cliccalo per andare a una data), stampa e ricerca.
- **Sotto**: le categorie e la legenda.
- **Griglia**: una riga per risorsa, con l'area o la fila, e una barra per prenotazione.

Per campi, sale e tutto ciò che si prenota a ore vedi un giorno solo, con le ore:

![Planning risorse, a ore](../assets/img/front-office/risorse-planning-ore.png)

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **O** – **Ospite**, **E** – **Esterno**, **C** – **Compreso** | Di chi è la prenotazione, come sulla [Mappa](risorse-mappa.md) |
| **X** – **Fuori servizio** | La risorsa non si può usare in quei giorni |

Fermando il mouse su una barra leggi il nome per intero e i dettagli.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| Frecce | Una settimana indietro o avanti; un giorno, se si prenota a ore |
| **Oggi** | Torna a oggi |
| Stampante | Il [foglio del giorno](risorse-mappa.md) della categoria che vedi. Stampa oggi se è fra i giorni in vista, altrimenti il primo: fermando il mouse sul pulsante leggi quale |
| *Trova un ospite o una camera* | Accende le sue barre; con ++enter++ apre la prenotazione |

## Come si fa

### Prenotare trascinando

1. Scegli la categoria.
2. Trascina sui giorni liberi della riga, o sulle ore. A ore basta anche un tocco: prende la durata minima.
3. Scrivi **Per chi**, leggi il **Totale** e premi **Prenota**.

### Spostare o allungare

1. Trascina la barra su un'altra riga, un altro giorno o un'altra ora. Per cambiare la durata trascina il bordo.
2. Si apre la prenotazione con il prezzo nuovo e quello di prima: ancora non è cambiato niente.
3. Premi **Salva le modifiche** per confermare, oppure chiudi per lasciare tutto com'era.

### Prenotare una sala oltre la mezzanotte

1. La categoria dev'essere aperta dalle 00:00 alle 24:00.
2. Vai alla sera e trascina sulle ore, per esempio dalle 22:00.
3. In **Alle** scegli l'ora del giorno dopo, per esempio le 02:00.
4. Leggi il totale e premi **Prenota**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non c’è ancora niente da prenotare. Il primo passo è la configurazione.* | Non ci sono risorse in uso | Premi **Vai alla configurazione** |
| *&lt;Risorsa&gt; si prenota per almeno &lt;numero&gt; minuti* | La durata è sotto la minima | Allunga la prenotazione |
| *&lt;Risorsa&gt; si prenota per al massimo &lt;numero&gt; minuti* | La durata è sopra la massima | Accorciala |
| *&lt;Risorsa&gt;: servono &lt;numero&gt; minuti liberi fra una prenotazione e l'altra, e il &lt;data&gt; c'è &lt;nome&gt;* | La categoria vuole una pausa fra due clienti | Scegli un orario più lontano |

Gli altri rifiuti sono in [Prenotazioni risorse](risorse-prenotazioni.md).

## Note

- Una prenotazione non può avere un buco nel mezzo: per il 10-12 e il 14 fanne due.
- Una sala prenotata dalle 22:00 alle 02:00 compare anche nel giorno dopo, dalle 00:00.

## Vedi anche

- [Mappa risorse](risorse-mappa.md)
- [Prenotazioni risorse](risorse-prenotazioni.md)
