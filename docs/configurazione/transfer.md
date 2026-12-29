---
title: "Transfer: luoghi, mezzi e autisti"
description: "Da dove arrivano gli ospiti, quanto costa portarli, chi guida e con quale mezzo."
percorso: Transfer ▸ Configurazione
pagina: transfer/Configura.vue
---

# Transfer: luoghi, mezzi e autisti

Prepara quello che serve per organizzare i transfer. Per cominciare bastano un luogo e un prezzo.

!!! info "In sintesi"

    - **Dove si trova:** Transfer ▸ **Configurazione**
    - **Quando si usa:** la prima volta, a inizio stagione e quando cambia un prezzo o un vettore

---

## A cosa serve

Vai a prendere gli ospiti in aeroporto con la tua navetta e, quando è occupata, chiami un NCC. Scrivi quanto paga il cliente e quanto ti chiede l'NCC:
il programma calcola tutti e due.

## Prima di cominciare

- Serve la **Modifica** su *STRUTTURA DELL'HOTEL* in [Permessi](permessi.md).
- Serve una [voce di addebito](voci-di-addebito.md) per i transfer.

## La schermata

![Configurazione dei transfer](../assets/img/configurazione/transfer.png)

La prima volta tre domande: da dove arrivano gli ospiti, quanto costa portarli, chi guida. Dopo, tre schede: **Luoghi e prezzi**, **Mezzi**, **Autisti e
vettori**, ognuna con l'elenco a sinistra e i dati a destra.

## Campi e indicatori

### Luoghi e prezzi

| Elemento | Descrizione |
|---|---|
| **Nome** | Aeroporto, stazione, porto o altro |
| **Minuti di viaggio** | Servono a capire se un mezzo o un autista è già impegnato |
| **Dove ci si incontra** | Si legge nella conferma al cliente e sul foglio dell'autista |
| **Voce di addebito** | Con quale voce la corsa va sul conto o sul documento |
| **Prezzo €**, **Si paga** | A corsa o a persona |
| **Da persone**, **A persone** | Per quante persone vale quella riga |
| **Dal**, **Al** | Il periodo |
| **Compreso nel soggiorno: non si paga** | La corsa si organizza e il conto non cambia |
| **Supplementi e sconti** | Notte, festivi, bagagli in più e prezzo di andata e ritorno |

### Mezzi

| Elemento | Descrizione |
|---|---|
| **Posti, senza l'autista** | Il programma non fa salire più persone |
| **Seggiolini per bambini** | Quanti ne hai su quel mezzo |
| **Fuori servizio dal**, **al**, **Perché** | In quei giorni non si può assegnare |

### Autisti e vettori

| Elemento | Descrizione |
|---|---|
| **Nome**, **Telefono**, **Email** | Servono per mandare il foglio |
| Prezzi del vettore | Quanto chiede un taxi o un NCC per ogni luogo. Li vede solo chi ha *COSTI E MARGINI DEI TRANSFER* |
| **Non più in uso** | Sparisce dalle scelte, ma resta nelle corse già fatte |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Comincia** (++f2++) | Crea luoghi, prezzi e autista dalle tre domande |
| **Salva** (++f2++) | Registra la scheda aperta |
| **Togli questo prezzo** | Toglie la riga; vale quando salvi |

## Come si fa

### Cominciare

1. Tocca le icone dei luoghi da cui arrivano gli ospiti.
2. Per ognuno scrivi il nome, i minuti di viaggio e il prezzo a corsa. Il prezzo può restare vuoto.
3. Scegli chi guida.
4. Premi **Comincia**: il menu mostra **Corse del giorno**.

### Scrivere un supplemento notturno

1. Apri il luogo e la riga del prezzo.
2. Apri **Supplementi e sconti**.
3. Scrivi **In più di notte €** e le ore in **Notte dalle** e **alle**.
4. Premi **Salva**.

### Aggiungere un taxi o un NCC

1. In **Autisti e vettori** aggiungi un nome e scegli **Taxi o NCC esterno**.
2. Scrivi quanto chiede per ogni luogo.
3. Premi **Salva**. Nel [Riepilogo vettori](../front-office/transfer-vettori.md) trovi costi e margini.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Valgono due prezzi diversi &lt;caso&gt;: va corretto il listino* | Due righe valgono per lo stesso giorno e le stesse persone | Cambia il periodo o il numero di persone di una delle due |
| *Ha già delle corse (n. &lt;numero&gt;/&lt;anno&gt;) e non si può eliminare: mettilo non più in uso* | Quel luogo, mezzo o autista è già stato usato: fra parentesi c'è una delle sue corse | Spunta **Non più in uso** |
| *Il listino è stato modificato da un altro utente: riaprilo e riscrivi le tue modifiche* | Un collega ha salvato prima di te | Riapri e ripeti la modifica |
| *Non hai il permesso di cambiare i costi dei vettori* | Manca la **Modifica** su *COSTI E MARGINI DEI TRANSFER* | Chiedila a chi gestisce i permessi |

## Note

- Un prezzo che manca non vale mai zero: la corsa dice *non calcolabile* finché non c'è un prezzo.
- Cambiare il listino non cambia le corse già organizzate.
- Finché non crei un luogo, chi non configura la struttura non vede il menu **Transfer**.

## Vedi anche

- [Corse del giorno](../front-office/transfer-corse.md)
- [Riepilogo vettori](../front-office/transfer-vettori.md)
- [Permessi](permessi.md)
