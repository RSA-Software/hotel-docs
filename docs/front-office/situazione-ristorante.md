---
title: Situazione ristorante
description: "I coperti del giorno per colazione, pranzo e cena, con l'elenco delle sistemazioni."
percorso: Ricevimento ▸ Situazione ristorante
pagina: Ristorante.vue
---

# Situazione ristorante

Quanti coperti preparare per colazione, pranzo e cena in un giorno a scelta, e per quali camere.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Situazione ristorante**
    - **Quando si usa:** ogni giorno, per dare i numeri alla cucina e alla sala

---

## A cosa serve

La cucina chiede quanti saranno domani sera. Vai al giorno dopo e leggi il totale della **Cena**: la barra distingue chi è già in casa, chi è previsto da prenotazione e i passanti. Poi stampi le sistemazioni e la sala sa quali camere aspettare, compresi gli arrivi del giorno.

## Prima di cominciare

- I trattamenti devono indicare quali pasti comprendono: vedi [Trattamenti](../configurazione/trattamenti.md).
- I pasti da aggiungere (passanti) e quelli da togliere (escursionisti) si inseriscono in [Passanti ed escursionisti](passanti-ed-escursionisti.md).

## La schermata

![Situazione ristorante](../assets/img/front-office/situazione-ristorante.png)

- **Fascia in alto**: il giorno e i comandi.
- **Coperti**: un riquadro per pasto, con il totale e una barra colorata per provenienza. Cliccandolo, l'elenco mostra solo quel pasto.
- **Movimento del giorno**: arrivi, partenze e presenti.
- **Sistemazioni**: l'elenco di camere e gruppi che mangiano; si apre sulla **Cena**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Ospiti presenti** | Gli ospiti già registrati |
| **Previsti da prenotazione** | Le prenotazioni non ancora arrivate, escluse le opzioni |
| **Passanti** | I pasti che si aggiungono a quelli degli ospiti |
| **Escursionisti** | I pasti che si tolgono dal totale |
| *+ &lt;numero&gt; infant* | Quanti infant ci sono fra i coperti: sono già compresi nel totale del pasto |
| **Partenze di mattina**, **Partenze nel pomeriggio** | Chi parte prima o dopo il pranzo |
| **Presenti a fine giornata** | Gli ospiti che dormono in albergo |
| **Senza colazione, pranzo e cena** | Gli ospiti con un trattamento senza pasti |
| **Tutti**, **Colazione**, **Pranzo**, **Cena** | Filtrano le sistemazioni |
| **Note** | *Arriva oggi*, *Parte in mattinata*, *Parte nel pomeriggio*, *Passanti*, *Escursionisti*, *Da prenotazione* |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa situazione** (++f7++) | Stampa i numeri del giorno |
| **Stampa sistemazioni** | Chiede il **Pasto** (**Colazione** oppure **Pranzo e cena**) e stampa l'elenco |
| **Excel** | Scarica l'elenco delle sistemazioni |

## Come si fa

### Dare i numeri alla cucina

1. Scegli il giorno con le frecce o dal calendario.
2. Leggi i totali in **Coperti**.
3. Premi **Stampa situazione**: si apre il PDF con pasti, arrivi e partenze.

### Preparare l'elenco per la sala

1. Premi **Stampa sistemazioni**.
2. Scegli il **Pasto**.
3. Conferma: si apre il PDF con le camere e le persone.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il servizio non risponde* | Durante una stampa il collegamento al servizio si è interrotto | Controlla la rete e riprova |
| *Manca il modello di stampa* | Sul server manca il modello del PDF | Avvisa l'assistenza indicando il nome del modello |

## Note

- Le prenotazioni ricopiate dal vecchio esercizio si contano una volta sola: se a cavallo d'anno i coperti previsti sono meno di prima, prima erano doppi.
- Il totale di ogni pasto è: ospiti presenti, più previsti, più passanti, **meno** escursionisti.
- Il totale in fondo alle **Sistemazioni** somma invece tutte le righe, escursionisti compresi: per la cucina vale il numero in **Coperti**.
- Nel giorno di arrivo e in quello di partenza contano solo i pasti previsti dal pasto di inizio del soggiorno. Normalmente chi arriva salta la colazione, chi parte la mattina salta pranzo e cena.
- Chi parte con un trattamento che comprende altri pasti ma non il pranzo non è contato fra le partenze.
- Se la lettura del giorno non riesce compare l'errore e i numeri si svuotano: controlla la rete e cambia di nuovo giorno.
- I dati si rileggono quando cambi giorno. Dopo aver inserito passanti o arrivi, passa a un altro giorno e torna indietro.
- I [contratti stagionali](contratti-stagionali.md) non contano fra i coperti. Un addebito fatto dal ristorante va comunque sul conto del contratto, nella piazzola dove il titolare sta quel giorno; con il rimessaggio non si può.

## Vedi anche

- [Passanti ed escursionisti](passanti-ed-escursionisti.md)
- [Trattamenti](../configurazione/trattamenti.md)
- [Arrivi e partenze](arrivi-e-partenze.md)
