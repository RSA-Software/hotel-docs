---
title: Voci di addebito
description: "Le righe del conto: pernottamento, ristorante, bar, garage, con reparto e aliquota IVA."
percorso: Configurazione ▸ Listini ▸ Voci di addebito
pagina: Tabelle.vue
---

# Voci di addebito

Le righe che compongono il conto del cliente, ciascuna con il suo reparto e la sua aliquota IVA.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Voci di addebito**
    - **Quando si usa:** alla prima configurazione, prima di trattamenti, supplementi e sconti

---

## A cosa serve

Tutto quello che finisce su un conto passa da una voce: il pernottamento, la mezza pensione, il minibar, il garage,
l'imposta di soggiorno. La voce dice come si chiama la riga, a quale reparto va e con quale IVA.

## Prima di cominciare

- Il reparto si crea in [Tabelle](tabelle.md).
- L'aliquota si crea in [Aliquote IVA](aliquote-iva.md).
- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, la schermata si guarda soltanto.

## La schermata

![Voci di addebito](../assets/img/configurazione/voci-di-addebito.png)

A sinistra l'elenco, con la ricerca per codice o nome; a destra la scheda della voce scelta.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Fino a 4 caratteri. Si scrive solo alla creazione |
| **Descrizione** | Fino a 30 caratteri |
| **Descrizione sul conto del cliente** | Il testo che legge il cliente. Vuota = *Come la descrizione* |
| **Tipo** | **Soggiorno** o **Extra** |
| **Importo** | Il prezzo proposto, in euro |
| **Reparto** | Obbligatorio |
| **Aliquota IVA** | Obbligatoria |
| **Sul conto scrivi sempre questa descrizione, non quella del reparto** | Spuntala se il cliente deve leggere la voce e non il reparto |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva tutte le voci modificate |
| **Nuova voce di addebito** | Apre una scheda vuota |
| **Duplica** | *Una nuova voce uguale a quella scelta*, senza codice |
| **Elimina** | Cancella la voce, se non è usata |
| **Annulla modifiche** | Rilegge le voci come sono salvate |
| **Stampa** | Stampa l'archivio |

## Come si fa

### Creare la voce per il garage

1. Premi **Nuova voce di addebito**.
2. Scrivi **Codice** (`GAR`) e **Descrizione** (`GARAGE`).
3. In **Tipo** scegli **Extra** e scrivi l'**Importo**.
4. Scegli **Reparto** e **Aliquota IVA**.
5. Premi **Salva**. Compare *Voce salvata* e la voce si può addebitare ai clienti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indica il reparto della voce* | Manca il reparto | Sceglilo |
| *Indica l'aliquota IVA della voce* | Manca l'aliquota | Sceglila |
| *Il reparto &lt;codice&gt; non esiste* / *L'aliquota IVA &lt;codice&gt; non esiste* | Codice non in archivio | Sceglilo di nuovo |
| *Manca il codice* / *Manca la descrizione* | Campo vuoto | Compilalo |
| *Non si può eliminare &lt;codice&gt;: compare in &lt;n&gt; &lt;documenti&gt;* | Usata da trattamenti, sconti, convenzioni, supplementi, addebiti dei clienti, tipologie di camera, risorse prenotabili o luoghi dei transfer | Lasciala in archivio |

## Note

Nessuna nota.

## Vedi anche

- [Listino piazzole](listino-piazzole.md)
- [Trattamenti](trattamenti.md)
- [Supplementi](supplementi.md)
- [Aliquote IVA](aliquote-iva.md)
- [Conto e partenza](../front-office/conto-e-partenza.md)
