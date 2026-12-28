---
title: Arrivi da prenotazione
description: "Le prenotazioni in arrivo nel giorno, con lo stato della camera, e il check-in con un solo comando."
percorso: Arrivi ▸ Arrivi da prenotazione
pagina: ArriviDaPrenotazione.vue
---

# Arrivi da prenotazione

La lista di lavoro del ricevimento: chi deve arrivare oggi, se la sua camera è pronta e quanto resta da incassare.

!!! info "In sintesi"

    - **Dove si trova:** Arrivi ▸ **Arrivi da prenotazione**
    - **Quando si usa:** ogni giorno, dalla mattina fino all'ultimo check-in

---

## A cosa serve

Alle 14 si presenta la signora Bianchi. La cerchi per cognome, vedi che la camera 210 è **pronta** e che non ha versato
la caparra, premi **Check-in** e la scheda si apre già compilata. Appena confermato, il suo nome passa da
**Da accogliere** a **Già arrivati**.

La mattina la stessa pagina dice quante camere mancano ancora da preparare.

## Prima di cominciare

- Le [prenotazioni](prenotazioni.md) del giorno devono essere registrate, meglio se con la camera già assegnata.

## La schermata

![Arrivi da prenotazione](../assets/img/front-office/arrivi-da-prenotazione.png)

- **Barra in alto**: il giorno, la ricerca e i comandi. Le frecce cambiano giorno, la data apre il calendario; se sei su
  un altro giorno, clicca sulla scritta accanto alla data per tornare a oggi.
- **Riquadri**: i numeri del giorno.
- **Da accogliere**: le prenotazioni attive e le opzioni in arrivo.
- **Già arrivati**: i check-in del giorno nati da una prenotazione.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Prenotazioni** | quante restano da accogliere, sul totale degli arrivi del giorno |
| **Persone attese** | le persone ancora da accogliere, con quelle già arrivate |
| **Alloggi da preparare** | le camere in arrivo che non sono pronte |
| **Da incassare** | il totale delle prenotazioni meno le caparre |
| *pronta*, *da pulire*, *fuori servizio*, *da assegnare* | lo stato della camera; *da assegnare* se la prenotazione non ha ancora una camera |
| *arrivato &lt;ora&gt;* | l'ora del check-in, per chi è già arrivato |
| *opzione* | la prenotazione non è ancora confermata |
| *caparra* / *senza caparra* | se l'ospite ha versato un acconto |

Ogni riga riporta anche numero della prenotazione, persone (infant compresi), notti, data di partenza, importo, agenzia e la prima riga della nota.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Check-in** (++f2++) | apre la [Scheda dell'arrivo](arrivo.md) compilata con i dati della prenotazione scelta. Vale anche per una piazzola: vedi [Arrivo in piazzola](arrivo-piazzola.md) |
| **Prenotazione** | apre la prenotazione scelta; per chi è già arrivato apre l'arrivo |
| **Stampa** | stampa le prenotazioni in arrivo del giorno |
| **Arrivo** (sulla riga) | apre l'arrivo di chi ha già fatto il check-in |
| *Cerca ospite, pratica o camera* | filtra le righe; trova anche l'agenzia e il numero della prenotazione |

## Come si fa

### Accogliere un ospite prenotato

1. Scrivi il cognome nella ricerca.
2. Controlla che la camera sia *pronta*.
3. Premi **Check-in** sulla riga.
4. Completa le schedine e premi **Conferma check-in**.
5. Torna alla pagina: l'ospite è fra i **Già arrivati**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna prenotazione da accogliere.* | non ci sono arrivi, o sono già stati tutti accolti | controlla il giorno e la ricerca |
| *Nessun check-in da prenotazione.* | nessuna prenotazione è ancora diventata un arrivo | nessuna azione |
| *Scegli una prenotazione da accogliere.* | hai premuto **Check-in** senza scegliere una riga | clicca sulla riga e riprova |
| *Scegli una prenotazione.* | hai premuto **Prenotazione** senza scegliere una riga | clicca sulla riga e riprova |

## Note

- Chi arriva senza prenotazione non compare qui: usa [Arrivi](arrivi.md).

## Vedi anche

- [Scheda dell'arrivo](arrivo.md)
- [Prenotazioni](prenotazioni.md)
- [Situazione del giorno](situazione-del-giorno.md)
