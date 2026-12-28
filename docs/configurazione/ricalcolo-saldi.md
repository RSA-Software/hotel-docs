---
title: Ricalcolo saldi contabili
description: "Rifà saldi dei conti e progressivi IVA dell'anno dai movimenti di prima nota."
percorso: Configurazione ▸ Utility ▸ Ricalcolo saldi contabili
pagina: Ricalcolo.vue
---

# Ricalcolo saldi contabili

Azzera e ricostruisce i saldi dei conti e i progressivi IVA dell'anno partendo dai movimenti di prima nota.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Utility ▸ Ricalcolo saldi contabili
    - **Quando si usa:** quando i saldi non tornano

---

## A cosa serve

La scheda di un conto mostra un saldo che non corrisponde ai movimenti: il ricalcolo lo rifà.

## Prima di cominciare

- Fai una copia degli archivi.
- Lascia collegato un solo terminale fino alla fine.

## La schermata

![Ricalcolo saldi contabili](../assets/img/configurazione/ricalcolo-saldi.png)

A sinistra il riepilogo; al centro i tre passi (**Azzera i saldi dei conti**, **Azzera i progressivi IVA**, **Ri-registra i movimenti di prima nota**) o, se ci sono errori, l'elenco **Movimenti da correggere**; il pulsante **Ricalcola i saldi del &lt;anno&gt;**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Esercizio** | L'anno che viene ricalcolato |
| **Saldi azzerati**, **Codici IVA azzerati**, **Movimenti dell’anno**, **Ricalcolati**, **In errore** | Risultato del ricalcolo |
| **Movimento**, **Data**, **Errore** | I movimenti non ricalcolati |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Ricalcola i saldi del &lt;anno&gt;** | Avvia il ricalcolo, che può durare qualche minuto |
| **Vedi in Elaborazioni** | Mostra l'avanzamento |

## Come si fa

### Ricalcolare

1. Premi **Ricalcola i saldi del &lt;anno&gt;**.
2. Leggi l'avviso e premi **Ricalcola**.
3. Attendi: il lavoro prosegue anche se lasci la schermata. Alla fine compare *Ricalcolo finito senza errori* oppure *Ricalcolo da ripetere dopo le correzioni*.
4. Se ci sono movimenti in errore, correggili in [Prima nota](../adempimenti/prima-nota.md) e ripeti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Tutti i saldi contabili dell’anno vengono azzerati e rifatti. Serve una copia degli archivi e un solo terminale collegato fino alla fine.* | Conferma | **Ricalcola** per procedere |
| *Ricalcolo finito senza errori* | Tutto a posto | — |
| *Ricalcolo da ripetere dopo le correzioni* | Movimenti non registrati | Correggili e ripeti |
| *Ricalcolo in corso…* | Un ricalcolo è già attivo | Attendi |

## Note

!!! warning

    I saldi vengono azzerati e rifatti: senza una copia degli archivi non si torna indietro.

Il ventilato non viene azzerato: lo scrive la [ventilazione corrispettivi](../adempimenti/ventilazione-corrispettivi.md). I totali IVA dell'anno precedente restano invariati.

## Vedi anche

- [Scheda conto](../adempimenti/scheda-conto.md)
- [Chiusura e riapertura conti](chiusura-conti.md)
