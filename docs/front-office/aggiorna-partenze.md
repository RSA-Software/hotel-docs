---
title: Aggiorna partenze
description: "Sposta in avanti la partenza degli arrivi camping senza una data di partenza certa."
percorso: Camping ▸ Aggiorna partenze
pagina: AggiornaPartenze.vue
---

# Aggiorna partenze

Sposta in avanti la partenza degli arrivi camping con la partenza mobile, cioè di chi non sa ancora quando andrà via.

!!! info "In sintesi"

    - **Dove si trova:** Camping ▸ **Aggiorna partenze**
    - **Quando si usa:** quando la chiusura del giorno non viene fatta ma le partenze mobili vanno spostate

---

!!! note "Quando si vede"

    La voce compare solo se ci sono ancora arrivi del vecchio camping di HotWin da chiudere: senza check-out, oppure
    partiti da meno di 30 giorni. Sposta solo quegli arrivi: quelli registrati con [Arrivo in piazzola](arrivo-piazzola.md) hanno una partenza fissa.

## A cosa serve

Un ospite del campeggio resta «finché c'è il sole»: il suo arrivo ha attiva **La partenza segue le chiusure**. Ogni
giorno la partenza deve spostarsi in avanti, altrimenti la piazzola risulterebbe libera. La chiusura del giorno lo fa da
sola; questa pagina esegue lo stesso spostamento senza chiudere il giorno.

## Prima di cominciare

- Gli arrivi da spostare devono avere attiva **La partenza segue le chiusure**: [Arrivi camping](arrivi-camping.md).

## La schermata

![Aggiorna partenze](../assets/img/front-office/aggiorna-partenze.png)

In alto il giorno e il comando **Aggiorna**; sotto, la spiegazione di cosa verrà spostato e, dopo l'aggiornamento, l'elenco degli arrivi spostati.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Giorno | il giorno di partenza da cui cominciare |
| **Arrivo**, **Piazzola** | l'arrivo spostato |
| **Partenza prima**, **Partenza ora** | la data vecchia e quella nuova |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | sposta le partenze mobili, dopo la conferma |

## Come si fa

### Spostare le partenze mobili

1. Scegli il giorno.
2. Premi **Aggiorna**.
3. Alla domanda *Aggiornare le partenze?* premi **Aggiorna**.
4. Compare *Partenze aggiornate: &lt;n&gt; arrivi* con l'elenco delle date vecchie e nuove.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun arrivo con la partenza mobile da spostare.* | nessuna partenza mobile nel giorno scelto e in quello dopo | nessuna azione |
| *Spostare la partenza dell'arrivo camping n. &lt;n&gt;/&lt;anno&gt; al &lt;data&gt; non è possibile (&lt;motivo&gt;). Se è partito registra la partenza, altrimenti togli «La partenza segue le chiusure» dall'arrivo; poi riprova* | la piazzola è già impegnata nelle notti in più | se è andato via fai il check-out dal [conto](conto-e-partenza.md); se resta togli **La partenza segue le chiusure** nell'[arrivo](arrivi-camping.md), o cambia piazzola con [Sostituzione piazzola](sostituzione-piazzola.md). Poi premi di nuovo **Aggiorna** |
| *Gli arrivi elencati sotto sono già stati spostati; risolvi il problema e rifai l'aggiornamento per gli altri.* | l'aggiornamento si è fermato su un arrivo | risolvi e ripeti |

## Note

- Chi ha già fatto il check-out non si sposta, anche se **La partenza segue le chiusure** è rimasta attiva.
- Chi parte nel giorno scelto slitta di due giorni, chi parte il giorno dopo di uno: tutti finiscono alla stessa data.
- Veicoli ed energia con la fine mobile seguono la nuova partenza.
- Se ripeti l'operazione sullo stesso giorno, gli arrivi già spostati non si muovono più.

## Vedi anche

- [Arrivi camping](arrivi-camping.md)
- [Questura e ISTAT](../adempimenti/questura-e-istat.md)
