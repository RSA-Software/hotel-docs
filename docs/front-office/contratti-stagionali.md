---
title: Contratti stagionali
description: "I contratti di chi tiene la piazzola per mesi: elenco, stato, piazzola occupata e contratti ancora senza rate."
percorso: Prenotazioni ▸ Contratti stagionali
pagina: Contratti.vue
---

# Contratti stagionali

L'elenco di chi tiene la piazzola per una stagione, per un anno o per qualche mese a un prezzo fisso, compreso chi lascia solo il mezzo.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ **Contratti stagionali**, solo se hai un campeggio
    - **Quando si usa:** quando un cliente prende la piazzola per la stagione, e poi per vedere chi ha un contratto e su quale piazzola

---

## A cosa serve

Un cliente vuole la piazzola 12 da aprile a settembre, a 2.400 € in quattro rate. Con un contratto la piazzola resta occupata per tutto il periodo e
non si può dare a nessun altro. Il programma ricorda le scadenze, e per ogni rata emetti la fattura o lo scontrino.

## Prima di cominciare

- Le piazzole devono esistere: [Camere e tipologie](../configurazione/camere-e-tipologie.md).
- Il titolare deve essere già in archivio: [Ospiti](../configurazione/ospiti.md).
- Per avere il prezzo proposto, scrivilo nella scheda **Stagionali** del listino: [Tessere e stagionali](../configurazione/listino-piazzole-tessere-stagionali.md).
  Senza listino il prezzo si scrive a mano.
- I contratti funzionano solo con gli archivi su PostgreSQL.

## La schermata

![Contratti stagionali](../assets/img/front-office/contratti-stagionali.png)

In alto i comandi, la ricerca e i due filtri; al centro l'elenco, dal contratto più recente; in basso quanti sono e il totale.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Anno**, **Stato** | I filtri. Con *tutti* non si esclude niente |
| **Contratto** | Numero e anno |
| **Titolare**, **Piazzola** | Chi ha firmato e dove sta. Se ha cambiato piazzola, i periodi si leggono nella [scheda](contratto.md) |
| **Dal**, **Al** | Il periodo. **Al** è il giorno in cui la piazzola si libera; dopo una disdetta è il giorno della disdetta |
| **Stato** | **Bozza**, **Attivo**, **Disdetto** o **Concluso**. *senza rate* segnala un contratto attivo di cui non hai ancora fatto il piano delle rate |
| **Tipo** | **Stagionale**, **Annuale**, **Mensile**, **Rimessaggio** o *Rimess. mese*, che sta per **Rimessaggio al mese** |
| **Totale** | Il prezzo di tutto il contratto, voci comprese |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge l'elenco |
| **Nuovo** | Apre un [contratto](contratto.md) vuoto |
| **Modifica**, o doppio clic sulla riga | Apre il contratto scelto |
| **Rinnova** | Apre il [Rinnovo dei contratti](rinnovo-contratti.md) |
| **Rate** | Apre le [Rate dei contratti](rate-contratti.md) |

## Come si fa

### Dal primo accordo alla prima rata

1. Premi **Nuovo** e compila il [contratto](contratto.md): titolare, piazzola, tipo, date e prezzo.
2. Salva: il contratto è una **Bozza** e non occupa ancora la piazzola.
3. Fai il [piano delle rate](contratto-rate.md).
4. Premi **Attiva**: ora la piazzola è occupata.
5. Quando una rata scade, emetti il documento. Le scadenze le trovi in [Rate dei contratti](rate-contratti.md).

### Trovare i contratti senza rate

1. Scegli **Attivo** in **Stato**.
2. Cerca le righe con *senza rate*: in basso leggi quante sono.
3. Apri il contratto e premi **Fai il piano**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun contratto con questi filtri.* | I filtri o la ricerca escludono tutto | Metti *tutti* in **Anno** e **Stato** |
| *Elenco non aggiornato: &lt;motivo&gt;* | La rilettura non è riuscita: vedi le righe di prima | Controlla la rete e premi **Aggiorna** |
| *I contratti delle piazzole ci sono solo con PostgreSQL* | I tuoi archivi sono ancora quelli di HotWin (c-tree) | Chiedi all'assistenza |

## Note

- Il contratto dice **chi ha la piazzola**, non chi c'è. Il titolare non compare fra gli arrivi, le partenze e gli ospiti in casa, non conta fra i coperti e
  non finisce nelle schedine e nelle presenze ISTAT.
- Un contratto attivo si vede nel [Tableau](tableau.md) e nella [Situazione del giorno](situazione-del-giorno.md), e toglie la piazzola dalla [Disponibilità](disponibilita.md).
- La stampa del contratto non è ancora disponibile.
- HotWin conosce le piazzole a contratto ma non crea e non cambia i contratti: vedi [Passare da HotWin](../introduzione/passare-da-hotwin.md).

## Vedi anche

- [Contratto](contratto.md)
- [Rate di un contratto](contratto-rate.md)
- [Rate dei contratti](rate-contratti.md)
- [Rinnovo dei contratti](rinnovo-contratti.md)
- [Tessere e stagionali](../configurazione/listino-piazzole-tessere-stagionali.md)
