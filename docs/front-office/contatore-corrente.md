---
title: Contatore della corrente
description: "Le letture del contatore in piazzola e la corrente a consumo, nel soggiorno e nel contratto stagionale."
percorso: Arrivi ▸ Arrivi ▸ scheda ▸ Contatore
pagina: Letture.vue
---

# Contatore della corrente

Scrivi le letture del contatore: il programma calcola i kWh consumati e quanto si paga.

!!! info "In sintesi"

    - **Dove si trova:** nella scheda di un [arrivo in piazzola](arrivo-piazzola.md) e in quella di un [contratto](contratto.md), alla pagina **Contatore**; oppure dal [conto](conto-e-partenza.md)
    - **Quando si usa:** all'arrivo e alla partenza, e ogni volta che leggi il contatore di uno stagionale

---

## A cosa serve

Un camper arriva e il contatore segna 1.250. Alla partenza segna 1.264,5: sono 14,5 kWh. Se il listino ne comprende 2 al giorno, il conto prende solo quelli in più.

## Prima di cominciare

- La **corrente a consumo** deve essere fra le voci **In più** del soggiorno, con il suo prezzo: [Listino piazzole](../configurazione/listino-piazzole.md).
- Per un contratto il prezzo lo confermi quando addebiti.

## La schermata

![Le letture del contatore e il consumo da pagare](../assets/img/front-office/contatore-corrente.png)

L'elenco delle letture, dalla prima all'ultima. Sotto, il **Consumo**, i kWh compresi, quelli da pagare e l'importo.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Giorno**, **Ora** | Quando hai letto il contatore |
| **Tipo** | **Arrivo**, **Intermedia** o **Partenza**. Il programma propone quello giusto |
| **Lettura (kWh)** | Il numero del contatore, anche con i decimali |
| **Contatore sostituito** | Il contatore è stato cambiato durante il soggiorno: *il vecchio era a …* dice l'ultima lettura di prima |
| Lucchetto | La lettura non si cambia più: passa sopra con il mouse per sapere perché |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova lettura** | Aggiunge una lettura. In basso leggi l'ultima di quella piazzola |
| **Correggi**, **Elimina** | Sulla riga di una lettura |
| **Addebita la corrente** | Solo nei contratti: mette i kWh da pagare nel conto del contratto |

## Come si fa

### Scrivere una lettura

1. Premi **Nuova lettura**.
2. Controlla **Giorno**, **Ora** e **Tipo**.
3. Scrivi la **Lettura (kWh)** e conferma.

### Far pagare la corrente di un soggiorno

1. Scrivi la lettura d'**Arrivo** e quella di **Partenza**.
2. Apri il [conto](conto-e-partenza.md): la corrente è già fra i **Consumi**, con la data della partenza.

### Il contatore è stato sostituito

1. Premi **Nuova lettura** e scrivi il numero del contatore nuovo.
2. Se è più basso di quello di prima leggi *La lettura è più bassa di quella prima*: premi **È stato sostituito**.
3. Scrivi **Ultima del vecchio contatore** e **Prima del nuovo**, poi conferma.
4. Torna la lettura che stavi scrivendo: confermala.

### Addebitare la corrente di un contratto

1. Apri il [contratto](contratto.md), pagina **Contatore**.
2. Premi **Addebita la corrente**.
3. Controlla i kWh, il **Prezzo a kWh** e l'**Addebito**, poi conferma.

La corrente va nel conto del contratto e **non cambia le rate**: si fattura dal conto. La volta dopo si riparte dall'ultima lettura addebitata.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il contatore ha misurato &lt;n&gt; kWh, ma la corrente a consumo non è fra le voci del soggiorno: non viene addebitata* | Manca la voce | Aggiungila alle voci **In più** dell'arrivo, se va pagata |
| *Manca la lettura d'arrivo del contatore: la corrente non si può calcolare* | C'è solo una lettura successiva | Aggiungi quella d'arrivo |
| *Manca la lettura finale del contatore …: la corrente non è ancora nel conto* | Non c'è ancora la lettura di partenza | Scrivila prima di fare il conto |
| *Il conto è manuale: la corrente misurata, &lt;n&gt; kWh per &lt;importo&gt;, non si aggiunge al totale. Se non è compresa nel prezzo concordato, aggiungila come addebito* | L'arrivo ha il **Conto manuale** | Se va pagata, premi **Addebito** nel conto |
| *La lettura &lt;n&gt; del &lt;data&gt; è più alta della successiva, &lt;n&gt; del &lt;data&gt;, …* | Il numero non è in ordine con gli altri | Controlla numero e data |
| *C'è già una lettura … del &lt;data&gt;: cambia quella* | Stessa piazzola, stesso momento | Correggi quella che c'è |
| *Questo soggiorno ha già la lettura d'arrivo …: cambia quella* | Le letture di arrivo e di partenza sono una sola per piazzola | Correggi quella che c'è, o scegli **Intermedia** |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è di un nominativo del contratto n. &lt;n&gt;/&lt;anno&gt;: la lettura si scrive sul contratto* | È una presenza di uno stagionale | Apri il contratto |
| *Dal &lt;data&gt; al &lt;data&gt; il contatore ha misurato &lt;n&gt; kWh, tutti compresi: non c'è niente da addebitare* | Il consumo sta nei kWh compresi | Nulla |
| *La corrente fino al &lt;data&gt; ora è di &lt;importo&gt;, non di &lt;importo&gt;: ricarica le letture* | Un collega ha cambiato una lettura | Riapri la pagina e ripeti |
| *La lettura è stata modificata da &lt;utente&gt; dopo che l'hai aperta: ricaricala* | Come sopra | Come sopra |
| *Gli ospiti sono passati in un altro alloggio e il conto è là: la corrente misurata qui è di &lt;n&gt; kWh per &lt;importo&gt;. …* | Hai scritto la lettura dopo il trasferimento | Aggiungila come addebito nel conto nuovo |
| *La lettura è registrata. Salva o ricarica l’arrivo per vedere il totale con la corrente.* | Nella scheda ci sono modifiche in sospeso | Premi **Salva** |

## Note

- I kWh compresi si contano su tutte le notti del soggiorno. In un contratto si contano sui giorni fra le due letture.
- Se l'ospite cambia piazzola le letture lo seguono, e la corrente nel conto è una riga sola.
- Chi passa in una camera chiude la corrente con l'ultima lettura della piazzola.

## Vedi anche

- [Arrivo in piazzola](arrivo-piazzola.md)
- [Contratto](contratto.md)
- [Conto e partenza](conto-e-partenza.md)
- [Listino piazzole](../configurazione/listino-piazzole.md)
