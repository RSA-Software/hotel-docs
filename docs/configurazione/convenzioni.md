---
title: Convenzioni
description: "Quale parte di ogni voce del conto paga l'agenzia e quale il cliente."
percorso: Configurazione ▸ Agenzie ▸ Convenzioni
pagina: Tabelle.vue
---

# Convenzioni

Gli accordi con le agenzie su chi paga che cosa: per ogni voce del conto, la percentuale a carico dell'agenzia.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Agenzie ▸ **Convenzioni**
    - **Quando si usa:** quando firmi un contratto con un'agenzia che paga una parte del soggiorno

---

## A cosa serve

Un tour operator paga il soggiorno e metà del garage, ma non il bar. Crei la convenzione con *Garage* al 50% e *Bar*
allo 0% e la scegli nella prenotazione o nell'arrivo: il conto si divide da solo fra agenzia e cliente. Nella scheda
dell'[agenzia](agenzie.md) la colleghi: così entra da sola nelle sue prenotazioni.

## Prima di cominciare

- Le voci del conto si creano in [Voci di addebito](voci-di-addebito.md).
- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, la schermata si guarda soltanto.

## La schermata

![Convenzioni](../assets/img/configurazione/convenzioni.png)

A sinistra l'elenco, con la ricerca per codice o nome; a destra la scheda, con *La parte di ogni voce che paga
l'agenzia*.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Fino a 4 caratteri. Si scrive solo alla creazione |
| **Descrizione** | Fino a 30 caratteri |
| **Voce di addebito** | La voce del conto. Al massimo 12 righe |
| **% a carico dell'agenzia** | 100 = paga tutto l'agenzia, 0 = paga tutto il cliente |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva tutte le voci modificate |
| **Nuova convenzione** | Apre una scheda vuota |
| **Duplica** | *Una nuova voce uguale a quella scelta*, senza codice |
| **Elimina** | Cancella la convenzione, se non è usata |
| **Annulla modifiche** | Rilegge le voci come sono salvate |
| **Stampa** | Stampa l'archivio |
| **Aggiungi una voce** | Aggiunge una riga |

## Come si fa

### Creare una convenzione e darla a un'agenzia

1. Premi **Nuova convenzione** e scrivi **Codice** e **Descrizione**.
2. Premi **Aggiungi una voce**, scegli la voce e scrivi la **% a carico dell'agenzia**.
3. Ripeti per tutte le voci che il cliente paga, in tutto o in parte.
4. Premi **Salva**.
5. Apri l'[agenzia](agenzie.md), sezione **Condizioni e convenzione**, scegli la **Convenzione** e salva. Riaprendo la scheda vedi le percentuali di agenzia e cliente.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il codice* / *Manca la descrizione* | Campo vuoto | Compilalo |
| *La voce di addebito &lt;codice&gt; indicata per la riga &lt;n&gt; non esiste* | Voce non in archivio | Sceglila di nuovo |
| *Non si può eliminare &lt;codice&gt;: compare in &lt;n&gt; &lt;documenti&gt;* | Usata da arrivi, soggiorni o prenotazioni | Lasciala in archivio |

## Note

- La convenzione dell'agenzia entra da sola nella prenotazione e nell'arrivo nuovo quando scegli l'agenzia.

!!! warning "Le voci che non scrivi le paga l'agenzia"

    *Le voci che non sono in elenco le paga tutte l'agenzia.* Se il bar lo paga il cliente, aggiungilo con `0`.

!!! note "In piazzola è diverso"

    Auto, cane, corrente e le altre voci del listino piazzole le paga il **cliente**, anche se non sono in elenco. Per farle pagare all'agenzia scrivi il loro addebito nella convenzione, con la percentuale. Vedi [Prenotare una piazzola](../front-office/prenotazione-piazzola.md).

## Vedi anche

- [Agenzie](agenzie.md)
- [Scheda della prenotazione](../front-office/prenotazione.md)
- [Voci di addebito](voci-di-addebito.md)
