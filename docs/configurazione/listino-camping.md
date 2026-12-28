---
title: Listino camping
description: "I prezzi per notte del campeggio: persone, attrezzatura e mezzi, in sette fasce di date."
percorso: Configurazione ▸ Listini ▸ Listino camping
pagina: ListinoCamping.vue
---

# Listino camping

Il listino del campeggio: quanto costano ogni notte le persone, le tende, i camper e i mezzi.

Se hai delle piazzole, nel menu la voce si chiama **Listino camping di HotWin**: accanto c'è il
[Listino piazzole](listino-piazzole.md), con fasce, categorie, regole e offerte. Il conto degli arrivi in piazzola si calcola
ancora da qui.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Listino camping**
    - **Quando si usa:** prima dell'apertura della stagione

---

!!! note "Quando si vede"

    La voce compare solo se ci sono ancora arrivi del vecchio camping di HotWin da chiudere: senza check-out, oppure
    partiti da meno di 30 giorni. Per i prezzi nuovi c’è il [Listino piazzole](listino-piazzole.md).

## A cosa serve

Il campeggio ha un listino solo, diviso in al massimo sette fasce di date. Per ogni fascia scrivi fino a che
giorno vale e il prezzo di ogni voce. Se la prima fascia arriva al 15 giugno e la seconda al 31 luglio, una
notte del 20 giugno paga i prezzi della seconda.

Quali voci finiscono nel conto lo decide il [trattamento camping](trattamenti-camping.md) dell'arrivo.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Listino camping](../assets/img/configurazione/listino-camping.png)

Una tabella con le fasce in colonna e le voci in riga, divise in **Persone**, **Attrezzatura** e **Mezzi**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Fino al** | L'ultimo giorno in cui valgono i prezzi della fascia. Vuoto se la fascia non si usa |
| **Persone** | **Adulto**, **Bambino**, **Infant**, **Ospite diurno** |
| **Attrezzatura** | **Sacco a pelo**, **Tenda 2 posti**, **Tenda**, **Roulotte**, **Camper**, **Piazzola base**, **Energia** |
| **Mezzi** | **Auto**, **Moto**, **Carrello**, **Bus** |
| **Veicoli anche per gli arrivi del villaggio** | Calcola i veicoli anche per gli arrivi del villaggio |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva tutte le fasce insieme |
| **Date all'anno dopo** | Sposta avanti di un anno le date di tutte le fasce, lasciando i prezzi |
| **Annulla modifiche** | Rilegge il listino com'è salvato |

## Come si fa

### Preparare il listino dell'anno nuovo

1. Premi **Date all'anno dopo**. Le date avanzano di un anno, i prezzi restano.
2. Correggi le date e i prezzi che cambiano.
3. Premi **Salva**. Compare *Listino camping salvato*.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Fascia &lt;n&gt;: indica fino a che giorno valgono i prezzi.* | Ci sono prezzi ma manca la data | Scrivi la data in **Fino al** |
| *Fascia &lt;n&gt;: la data deve venire dopo quella della fascia precedente.* | Date non in ordine | Correggi la data |
| *Il listino non ha ancora fasce* | **Date all'anno dopo** su un listino vuoto | Scrivi prima le date |
| *Niente da salvare* | Non hai cambiato nulla | Niente |
| *Annullare le modifiche?* / *Si rilegge il listino come è salvato.* | Hai premuto **Annulla modifiche** | Conferma per perdere le modifiche |
| *Il listino è stato modificato da un'altra postazione: rileggilo prima di salvare* | Due persone sullo stesso listino | Premi **Annulla modifiche** e riscrivi |

## Note

- Dopo l'ultima data non c'è prezzo: l'ultima fascia deve arrivare almeno alla chiusura.
- Il listino è uno solo: con **Date all'anno dopo** e **Salva** le date dell'anno vecchio non ci sono più.
  Fallo quando il campeggio non ha più soggiorni dell'anno prima da calcolare.

## Vedi anche

- [Listino piazzole](listino-piazzole.md)
- [Trattamenti camping](trattamenti-camping.md)
- [Arrivi camping](../front-office/arrivi-camping.md)
