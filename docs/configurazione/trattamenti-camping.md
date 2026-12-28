---
title: Trattamenti camping
description: "Quali voci del listino camping entrano nel conto di chi arriva in campeggio."
percorso: Configurazione ▸ Listini ▸ Trattamenti camping
pagina: Tabelle.vue
---

# Trattamenti camping

Per ogni formula del campeggio, le voci del listino che si pagano.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Trattamenti camping**
    - **Quando si usa:** alla prima configurazione del campeggio

---

!!! note "Quando si vede"

    La voce compare solo se ci sono ancora arrivi del vecchio camping di HotWin da chiudere: senza check-out, oppure
    partiti da meno di 30 giorni. Per i prezzi nuovi c’è il [Listino piazzole](listino-piazzole.md).

## A cosa serve

I prezzi stanno nel [Listino camping](listino-camping.md); il trattamento dice quali applicare. Un trattamento
*Tenda e auto* mette nel conto le persone, la tenda e l'auto; uno *Solo persone* mette solo le persone, anche se
l'arrivo ha un veicolo.

## Prima di cominciare

- I prezzi si scrivono in [Listino camping](listino-camping.md).
- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, la schermata si guarda soltanto.

## La schermata

![Trattamenti camping](../assets/img/configurazione/trattamenti-camping.png)

A sinistra l'elenco: sotto ogni nome le voci comprese, o *nessuna voce nel conto*. A destra la scheda con le spunte.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Fino a 4 caratteri. Si scrive solo alla creazione |
| **Descrizione** | Fino a 30 caratteri |
| **Persone** | **Persona** (il prezzo dipende poi da adulto, bambino o infant), **Ospite diurno** |
| **Attrezzatura** | **Sacco a pelo**, **Tenda 2 posti**, **Tenda**, **Roulotte**, **Camper**, **Piazzola base**, **Energia** |
| **Mezzi** | **Auto**, **Moto**, **Carrello**, **Bus** |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva tutte le voci modificate |
| **Nuovo trattamento** | Apre una scheda vuota |
| **Duplica** | *Una nuova voce uguale a quella scelta*, senza codice |
| **Elimina** | Cancella il trattamento, se non è usato |
| **Annulla modifiche** | Rilegge le voci come sono salvate |
| **Stampa** | Stampa l'archivio |

## Come si fa

### Creare un trattamento

1. Premi **Nuovo trattamento**.
2. Scrivi **Codice** e **Descrizione**.
3. Spunta le voci da mettere nel conto.
4. Premi **Salva**. Nell'elenco, sotto il nome, compaiono le voci scelte.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il codice* / *Manca la descrizione* | Campo vuoto | Compilalo |
| *Il codice &lt;codice&gt; c'è già* | Codice già usato | Scegline un altro |
| *Non si può eliminare &lt;codice&gt;: compare in &lt;n&gt; &lt;documenti&gt;* | Usato da arrivi camping o soggiorni | Lascialo in archivio |

## Note

Se nessun trattamento degli ospiti ha la spunta **Persona**, le persone non si pagano.

## Vedi anche

- [Listino camping](listino-camping.md)
- [Arrivi camping](../front-office/arrivi-camping.md)
