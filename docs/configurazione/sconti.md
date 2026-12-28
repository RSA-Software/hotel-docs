---
title: Sconti
description: "Gli sconti in percentuale che scegli a mano in una prenotazione o in un arrivo."
percorso: Configurazione ▸ Listini ▸ Sconti
pagina: Tabelle.vue
---

# Sconti

Gli sconti da dare a mano a un cliente: su quali voci del conto, quanto e in quali date.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Sconti**
    - **Quando si usa:** alla prima configurazione, o quando nasce una nuova agevolazione

---

## A cosa serve

*Clienti abituali*: 10% sul pernottamento, niente sul ristorante. Crei lo sconto qui e lo scegli nella
prenotazione o nell'arrivo del cliente.

Gli sconti che valgono **per tutti** secondo una regola (sette notti, prenota prima) si scrivono invece nei
[Listini nuovi](listini-nuovi.md).

## Prima di cominciare

- Le voci da scontare si creano in [Voci di addebito](voci-di-addebito.md).
- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, la schermata si guarda soltanto.

## La schermata

![Sconti](../assets/img/configurazione/sconti.png)

A sinistra l'elenco, con la ricerca per codice o nome; a destra la scheda, con *Le voci scontate e il periodo dello
sconto*.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Fino a 4 caratteri. Si scrive solo alla creazione |
| **Descrizione** | Fino a 30 caratteri |
| **Voce di addebito** | La voce scontata. Al massimo 10 righe |
| **Sconto %** | Quanto si toglie a quella voce |
| **Dal**, **Al** | Il periodo dello sconto. *Senza date lo sconto vale sempre.* |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva tutte le voci modificate |
| **Nuovo sconto** | Apre una scheda vuota |
| **Duplica** | *Una nuova voce uguale a quella scelta*, senza codice |
| **Elimina** | Cancella lo sconto, se non è usato |
| **Annulla modifiche** | Rilegge le voci come sono salvate |
| **Stampa** | Stampa l'archivio |
| **Aggiungi una voce** | Aggiunge una riga |

## Come si fa

### Creare uno sconto

1. Premi **Nuovo sconto**.
2. Scrivi **Codice** e **Descrizione**.
3. Premi **Aggiungi una voce**, scegli la voce del conto e scrivi lo **Sconto %**.
4. Se lo sconto vale solo in un periodo, scrivi **Dal** e **Al**.
5. Premi **Salva**. Lo sconto si può scegliere nelle prenotazioni e negli arrivi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nella riga &lt;n&gt; manca l'inizio del periodo* | C'è solo **Al** | Scrivi **Dal** |
| *Nella riga &lt;n&gt; la fine del periodo deve venire dopo l'inizio* | Date non in ordine | Correggile |
| *La voce di addebito &lt;codice&gt; indicata per la riga &lt;n&gt; non esiste* | Voce non in archivio | Sceglila di nuovo |
| *Manca il codice* / *Manca la descrizione* | Campo vuoto | Compilalo |
| *Non si può eliminare &lt;codice&gt;: compare in &lt;n&gt; &lt;documenti&gt;* | Usato da prenotazioni, arrivi o soggiorni | Lascialo in archivio |

## Note

- Lo sconto riduce **solo** le voci elencate: se aggiungi solo il pernottamento, la parte del ristorante resta intera.
- Non tocca le notti a cui hai scritto il prezzo a mano.

## Vedi anche

- [Voci di addebito](voci-di-addebito.md)
- [Supplementi](supplementi.md)
- [Listini nuovi](listini-nuovi.md)
