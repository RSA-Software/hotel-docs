---
title: Chiusura e riapertura conti
description: "Chiude i saldi dell'anno e riapre i conti patrimoniali in quello nuovo, con i relativi annullamenti."
percorso: Configurazione ▸ Utility ▸ Chiusura e riapertura conti
pagina: ChiusuraEsercizio.vue
---

# Chiusura e riapertura conti

Scrive i movimenti di chiusura di fine esercizio e di riapertura, e permette di annullarli. La schermata si intitola **Chiusura Esercizio**.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Utility ▸ Chiusura e riapertura conti
    - **Quando si usa:** a fine esercizio, dopo aver registrato tutti i movimenti

---

## A cosa serve

A fine anno chiudi i conti al 31/12 su bilancio e utile o perdite, poi riapri i conti patrimoniali, i clienti e i fornitori dal 1° gennaio.

## Prima di cominciare

- Fai una copia degli archivi.
- I conti e una causale contabile adatti (registro 1, senza cliente o fornitore, IVA, rivalsa e conti proposti): vedi [Piano dei conti](../adempimenti/piano-dei-conti.md) e [Causali contabili](../adempimenti/causali-contabili.md).

## La schermata

![Chiusura e riapertura conti](../assets/img/configurazione/chiusura-conti.png)

A sinistra **Quale procedura**: **Chiusura Conti**, **Annullamento Chiusura Conti**, **Riapertura Conti**, **Annullamento Riapertura Conti**. A destra i dati della procedura scelta, in basso la spiegazione, in alto il pulsante **Esegui**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Conto Utile**, **Conto Perdite**, **Conto Bilancio di Chiusura**, **Conto Profitti e Perdite** | Chiusura: tutti richiesti; restano memorizzati per la volta dopo |
| **Codice Causale Chiusura** / **Codice Causale Apertura** | La causale dei movimenti |
| **Anno Chiusura** / **Anno Apertura Conti** | Modificabile solo se l'esercizio è su più anni |
| **Data Registr. Movimenti** | Deve essere dell'anno indicato |
| **Conto Rimanenze Iniziali**, **Conto Rimanenze Finali** | Riapertura, facoltativi ma insieme: il saldo delle finali passa alle iniziali |
| **Conto Bilancio di Apertura** | Riapertura: richiesto |

I conti si indicano per mastro, conto e sottoconto; doppio clic o barra spaziatrice su un codice aprono la ricerca.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Esegui** | Esegue la procedura scelta, dopo conferma |
| Lente | Cerca il conto |

## Come si fa

### Chiudere i conti

1. Scegli **Chiusura Conti**.
2. Indica i quattro conti, la causale, l'anno e la data.
3. Premi **Esegui** e conferma con **Esegui**.
4. Compare *Chiusura conti &lt;anno&gt; eseguita: &lt;n&gt; movimenti.*

### Riaprire i conti

1. Scegli **Riapertura Conti**.
2. Indica il bilancio di apertura, la causale e, se vuoi, le rimanenze.
3. Premi **Esegui** e conferma.
4. Compare *Riapertura conti &lt;anno&gt; eseguita: &lt;n&gt; movimenti.*

### Annullare

1. Scegli **Annullamento Chiusura Conti** o **Annullamento Riapertura Conti**.
2. Premi **Esegui** e conferma.
3. Alla domanda *Vuoi veramente annullare i movimenti di &lt;Chiusura Conti o Riapertura Conti&gt; per l'anno &lt;anno&gt;?* premi **Sì**: compare l'elenco di ciò che è stato annullato.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il &lt;nome del conto&gt;.* | Conto mancante o incompleto | Completalo |
| *Indicare la causale di chiusura.* / *Indicare la causale di apertura.* | Causale mancante | Sceglila |
| *La causale di chiusura dev'essere del registro 1, senza cliente/fornitore, IVA, rivalsa e conti proposti.* (analoga per l'apertura) | Causale non adatta | Scegline un'altra |
| *La data di registrazione deve essere del &lt;anno&gt;.* | Data di un altro anno | Correggi la data |
| *Indicare il Conto Rimanenze Iniziali completo, o lasciare vuoti tutti e due i conti delle rimanenze.* (analoga per le finali) | Un solo conto delle rimanenze | Indicali entrambi o nessuno |
| *Non ci sono movimenti contabili per l'anno selezionato!* | Anno senza movimenti | Controlla l'anno |
| *Chiusura Conti eseguita! E' necessario annullare la chiusura per continuare.* (analoga per l'apertura) | Procedura già fatta | Annulla prima |

## Note

!!! warning

    Le procedure scrivono o cancellano movimenti contabili con i saldi relativi: fai sempre una copia degli archivi.

Il riquadro indica se la procedura risulta già eseguita. La chiusura porta i sottoconti patrimoniali e i clienti e fornitori sul bilancio di chiusura, gli altri sui profitti e perdite.

## Vedi anche

- [Ricalcolo saldi contabili](ricalcolo-saldi.md)
- [Prima nota](../adempimenti/prima-nota.md)
