---
title: Trattamenti
description: "Solo pernottamento, colazione, mezza pensione: i pasti compresi e come si divide il prezzo nel conto."
percorso: Configurazione ▸ Listini ▸ Trattamenti
pagina: Tabelle.vue
---

# Trattamenti

Le formule che vendi (camera e colazione, mezza pensione, pensione completa…), con i pasti compresi e le voci
in cui si divide il prezzo sul conto.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Trattamenti**
    - **Quando si usa:** alla prima configurazione, o quando aggiungi una formula

---

## A cosa serve

Il trattamento si sceglie in ogni prenotazione e in ogni arrivo. Dice due cose al programma: quali pasti preparare,
e come scrivere il prezzo sul conto. Una mezza pensione da 80 € può comparire come *Pernottamento* 70% e
*Ristorante* 30%, ciascuna con la sua aliquota IVA.

Quanto costa ogni trattamento si scrive invece nel listino: vedi [Listini nuovi](listini-nuovi.md).

## Prima di cominciare

- Le voci del conto si creano in [Voci di addebito](voci-di-addebito.md).
- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, la schermata si guarda soltanto.

## La schermata

![Trattamenti](../assets/img/configurazione/trattamenti.png)

A sinistra l'elenco, con la ricerca per codice o nome; a destra la scheda della voce scelta. In testa alla scheda
leggi dove il trattamento è usato (*compare in…*) oppure *non è ancora usato*.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Fino a 4 caratteri. Si scrive solo alla creazione |
| **Descrizione** | Fino a 30 caratteri |
| **Pasti compresi** | **Colazione**, **Pranzo**, **Cena**: servono a contare i coperti in [Situazione ristorante](../front-office/situazione-ristorante.md) |
| **Voce di addebito** | Una riga del conto. Al massimo 10 |
| **Si calcola per** | **Persona** o **Alloggio** |
| **Giorni** | *Ogni quanti giorni; 0 = le notti del soggiorno* |
| **% del prezzo** | La parte del prezzo che va su questa voce |
| **Quota fissa** | Un importo in euro. *Se c'è, sostituisce la percentuale* |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva tutte le voci modificate. Fra parentesi quante sono |
| **Nuovo trattamento** | Apre una scheda vuota |
| **Duplica** | *Una nuova voce uguale a quella scelta*, senza codice |
| **Elimina** | Cancella il trattamento, se non è usato |
| **Annulla modifiche** | Rilegge le voci come sono salvate |
| **Stampa** | Stampa l'archivio in ordine di codice |
| **Aggiungi una voce** | Aggiunge una riga alla divisione del prezzo |

## Come si fa

### Creare la mezza pensione

1. Premi **Nuovo trattamento**.
2. Scrivi **Codice** (`HB`) e **Descrizione** (`MEZZA PENSIONE`).
3. In **Pasti compresi** spunta **Colazione** e **Cena**.
4. Premi **Aggiungi una voce**, scegli la voce del pernottamento e scrivi `70` in **% del prezzo**.
5. Aggiungi la voce del ristorante con `30`. Sotto leggi *Le percentuali fanno 100% del prezzo*.
6. Premi **Salva**. Compare *Voce salvata* e il trattamento è nell'elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il codice* / *Manca la descrizione* | Campo vuoto | Compilalo |
| *Il codice &lt;codice&gt; c'è già* | Codice già usato | Scegline un altro |
| *Le percentuali fanno &lt;n&gt;% del prezzo: al massimo 100.* | Troppa percentuale | Riducila: oltre 100 non si salva |
| *Le incidenze delle voci fanno &lt;n&gt;%: non possono superare il 100%* | Come sopra, al salvataggio | Come sopra |
| *&lt;n&gt; voci non salvate: guarda le righe in rosso* | Alcune voci hanno un errore | Correggi quelle in rosso e salva di nuovo |
| *Eliminare &lt;codice&gt;?* | Hai premuto **Elimina** | Conferma o torna indietro |
| *Non si può eliminare &lt;codice&gt;: compare in &lt;n&gt; &lt;documenti&gt;* | È già stato usato | Lascialo in archivio |
| *Annullare le modifiche?* / *Si rileggono le voci come sono salvate.* | Hai premuto **Annulla modifiche** | Conferma per perderle |
| *La voce è stata modificata da un'altra postazione: rileggila prima di salvare* | Due persone sulla stessa voce | Premi **Annulla modifiche** e riscrivi |

## Note

- Con i [listini nuovi](listini-nuovi.md) si mettono prima sul conto le **quote fisse**; quello che resta del prezzo si
  divide secondo le percentuali. Senza righe, tutto il prezzo va su una voce sola.
- Un trattamento usato in un listino non si può eliminare: va prima tolto dal listino.

## Vedi anche

- [Listino piazzole](listino-piazzole.md)
- [Listini nuovi](listini-nuovi.md)
- [Voci di addebito](voci-di-addebito.md)
- [Situazione ristorante](../front-office/situazione-ristorante.md)
