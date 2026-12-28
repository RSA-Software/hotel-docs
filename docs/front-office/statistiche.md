---
title: Statistiche
description: "Produzione, occupazione, presenze, previsione degli incassi e riepilogo delle agenzie."
percorso: Statistiche
pagina: Statistiche.vue
---

# Statistiche

I numeri dell'albergo in sette rapporti: quanto si è prodotto, quanto si è occupato, quanto resta da incassare e come vanno le agenzie.

!!! info "In sintesi"

    - **Dove si trova:** **Statistiche** nel menu
    - **Quando si usa:** ogni giorno per la produzione, a fine mese per i riepiloghi

---

## A cosa serve

A fine giornata apri **Produzione del giorno** e vedi quanto hanno reso camere, ristorante e bar. A inizio mese apri
**Riepilogo produzione**, che propone già il mese appena finito, e lo mandi in Excel all'amministrazione. Prima di
sollecitare un'agenzia, **Riepilogo agenzie** ti dice quanto deve ancora pagare.

## Prima di cominciare

- La produzione viene dagli addebiti dei conti: [Conto e partenza](conto-e-partenza.md).
- Il riepilogo presenze viene dalle chiusure del giorno: [Questura e ISTAT](../adempimenti/questura-e-istat.md).
- Il riepilogo agenzie viene dalla [Prima nota](../adempimenti/prima-nota.md); ogni agenzia deve avere un codice cliente o fornitore: [Agenzie](../configurazione/agenzie.md).

## La schermata

![Statistiche](../assets/img/front-office/statistiche.png)

La schermata si intitola **Produzione e statistiche**. A sinistra scegli il rapporto; a destra trovi i filtri, il grafico
con il numero principale e la tabella con i totali in fondo.

### Produzione del giorno

Gli addebiti di un giorno, all'apertura quello di oggi, con le barre per reparto. Puoi raggruppare la tabella per **Addebito**, **Reparto** o **Camera**.

### Riepilogo produzione

Gli addebiti di un periodo, all'apertura il mese scorso, con una colonna per giorno. La tabella ha anche la media **Al giorno**.

### Totali produzione

La produzione mese per mese e reparto per reparto, dal 1° gennaio a oggi. I reparti oltre i più grandi sono riuniti in **ALTRI**.

### Statistica occupazione

Le notti vendute sulle disponibili, per tipologia di camera (**camera**) o per provenienza (**mercato**: diretti e agenzie).
Conta gli arrivi nelle camere dell'hotel in servizio; con **Con le prenotazioni** anche le notti prenotate e non ancora
registrate. All'apertura propone dal 1° gennaio alla fine del mese scorso.

### Riepilogo presenze

Arrivi e presenze per nazionalità, dalle chiusure del giorno; all'apertura il mese scorso. Se nel periodo qualche giorno
non è chiuso leggi *&lt;n&gt; giornate chiuse su &lt;n&gt;*. Oltre le otto nazioni principali, le altre sono riunite in **Altri paesi**.

### Previsione incassi

Quanto resta da incassare, settimana per settimana, dalle prenotazioni attive e dalle opzioni con arrivo nel periodo;
all'apertura da oggi alla fine del mese.

### Riepilogo agenzie

A sinistra le agenzie con movimenti nel periodo, con volume d'affari e sospeso; a destra i numeri e i movimenti di quella scelta.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Periodo | si sceglie fra quelli pronti (*Questo mese*, *Mese scorso*, *Da inizio anno*…) o con due date e **Applica** |
| **Agenzia**, **Reparto**, **Addebito** | limitano la produzione a una sola voce |
| **Con le prenotazioni** | nell'occupazione, conta anche le notti prenotate |
| **Nazione** | nelle presenze, mostra una sola nazionalità o la esclude |
| **Ospite**, **Agenzia**, **Trattamento** | nella previsione, limitano le prenotazioni; si sceglie fra quelli presenti nel periodo |
| **Anche le chiuse** | nella previsione, comprende le prenotazioni già diventate arrivi; chi ha cambiato camera conta una volta sola |
| **Ricalcola i conti prima** | aggiorna i conti degli arrivi del periodo prima di sommare gli addebiti |
| **Q.tà**, **Importo** | quantità e importo degli addebiti |
| **Notti disp.**, **Vendute**, **Occup. %** | notti disponibili, vendute e percentuale di occupazione |
| **Prezzo medio** | ricavo diviso per le notti vendute |
| **RevPAR** | ricavo diviso per le notti disponibili |
| **Perm. media** | presenze divise per gli arrivi |
| **Totale**, **Caparra**, **Da incassare** | per ogni prenotazione: importo, acconto e differenza |
| **Volume d'affari** | fatture emesse all'agenzia meno le note di credito |
| **Incassato**, **Commissioni** | incassi e commissioni registrati nel periodo |
| **Sospeso** | quanto l'agenzia deve ancora versare; in rosso se c'è un residuo |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Calcola** (++f2++) | rilegge il rapporto e rifà il ricalcolo dei conti anche se era già stato fatto |
| **Stampa** | apre la stampa del rapporto |
| **Excel**, **PDF** | esportano la tabella; nel riepilogo agenzie, i movimenti dell'agenzia scelta |
| **Azzera** | rimette i filtri come all'apertura |
| **Raggruppa per** | cambia il raggruppamento della tabella |
| **Ordina per** (Riepilogo agenzie) | **Nome**, **Volume d'affari ↓** o **Sospeso ↓** |
| **Apri la scheda** (Riepilogo agenzie) | apre la scheda dell'agenzia |

## Come si fa

### Vedere la produzione di un mese

1. Clicca su **Riepilogo produzione**.
2. Clicca sul periodo e scegli il mese.
3. Se serve, scegli **Agenzia**, **Reparto** o **Addebito**.
4. Attendi il *Ricalcolo dei conti*: intanto vedi i dati com'erano prima.
5. A fine ricalcolo il grafico e la tabella si aggiornano da soli.

### Controllare il sospeso di un'agenzia

1. Clicca su **Riepilogo agenzie**.
2. Scegli il periodo e l'ordine **Sospeso ↓**.
3. Clicca sull'agenzia.
4. A destra vedi **Volume d'affari**, **Incassato**, **Commissioni**, **Sospeso** e l'elenco dei movimenti.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *nessun addebito nel giorno* | il giorno scelto non ha produzione | controlla la data e i filtri |
| *Ricalcolo dei conti: &lt;n&gt; avvisi* | alcuni conti non si sono ricalcolati bene | apri gli arrivi indicati e controllane il conto |
| *Il periodo non può superare un anno* | il periodo della produzione è troppo lungo | scegli al massimo un anno |
| *Nessuna giornata chiusa nel periodo: arrivi e presenze si contano dalla chiusura del giorno.* | nel periodo non ci sono chiusure | fai la chiusura da [Questura e ISTAT](../adempimenti/questura-e-istat.md) o cambia periodo |
| *La data iniziale è dopo quella finale* | le date sono invertite | correggi il periodo |
| *Nessuna agenzia con movimenti nel periodo.* | in prima nota non c'è nulla per le agenzie | cambia periodo |
| *Nessun movimento di prima nota nel periodo.* | l'agenzia scelta non ha movimenti | cambia periodo |

## Note

- Una prenotazione ricopiata nel nuovo esercizio conta una volta sola, nell'occupazione e nella previsione degli incassi: i numeri possono essere più bassi di prima.
- Se la lettura non riesce il rapporto resta vuoto e un messaggio dice il motivo: premi **Calcola** per riprovare.
- Il **Riepilogo presenze** conta solo i giorni chiusi: per un mese completo chiudi prima tutti i giorni.
- Il ricalcolo dei conti di più giorni prosegue in sottofondo: puoi annullarlo o mandarlo fra le Elaborazioni e continuare a lavorare. Ne gira uno per volta.
- Cambiando solo agenzia, reparto o addebito il ricalcolo dello stesso periodo non si ripete.
- Il ricalcolo riguarda gli arrivi in camera, non quelli in piazzola, che però sono compresi nella produzione.

## Vedi anche

- [Conto e partenza](conto-e-partenza.md)
- [Questura e ISTAT](../adempimenti/questura-e-istat.md)
- [Agenzie](../configurazione/agenzie.md)
- [Stampe](stampe.md)
