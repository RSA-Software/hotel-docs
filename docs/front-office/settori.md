---
title: "Hotel, villaggio e campeggio insieme"
description: "Un comando solo per vedere tutta la struttura o un settore: dove si trova, che cosa conta e perché i liberi tengono conto anche di chi è senza camera."
---

# Hotel, villaggio e campeggio insieme

Chi ha camere, bungalow e piazzole sceglie in un punto solo che cosa guardare: **Tutti**, **Hotel**, **Villaggio** o **Campeggio**.

## Il comando dei settori

![Il Tableau con tutti i settori](../assets/img/front-office/settori.png)

- Compaiono solo i settori che hai. **Con un settore solo il comando non c'è.**
- La scelta vale in tutte le schermate: se nel Tableau premi **Campeggio**, anche la Disponibilità mostra le piazzole.
- Si ricorda per utente, su quel computer: la ritrovi al prossimo accesso.

!!! tip "Manca una camera, o i numeri sembrano pochi?"

    Guarda per prima cosa quale settore è scelto. Premi **Tutti**.

| Schermata | Che cosa cambia |
|---|---|
| [Tableau](tableau.md) | Con **Tutti** ogni settore è un gruppo che si apre e si chiude con la freccia, con i suoi liberi giorno per giorno |
| [Disponibilità](disponibilita.md) | Con **Tutti** i risultati sono divisi per settore |
| [Situazione del giorno](situazione-del-giorno.md) | Colonne, contatori e **Libere da vendere** |
| [Arrivi e partenze](arrivi-e-partenze.md) | Gli elenchi, le stampe, Excel e PDF |
| [Prenotazioni](prenotazioni.md) | L'elenco e la stampa. Filtrando una multipla si vedono comunque tutti i suoi alloggi |
| [Home](home.md) | I movimenti di oggi e le camere da pulire. **Piazzole da assegnare** conta sempre il campeggio |

[Questura e ISTAT](../adempimenti/questura-e-istat.md) ha un settore suo, che non segue questa scelta. **Sistemazioni in partenza** e **Ospiti in casa**, in Arrivi e partenze, elencano solo gli arrivi in camera: con **Campeggio** restano vuoti.

## Chi non ha ancora il numero

Una prenotazione può avere la categoria e non ancora la camera o la piazzola. Nel Tableau sta nella riga *Senza numero*, in fondo alla sua categoria. Trascinala su un alloggio per darglielo. Si vede anche nella [Situazione del giorno](situazione-del-giorno.md), con **Assegna**. Per le piazzole c'è anche [Assegna piazzole](assegna-piazzole.md).

![Le prenotazioni senza numero](../assets/img/front-office/settori-senza-numero.png)

## Come si contano i liberi

**Liberi = alloggi vuoti quella notte − prenotazioni della stessa categoria senza numero.**

La regola è la stessa nel Tableau, nella Disponibilità e in **Libere da vendere**.

**Esempio.** Hai 10 doppie. La notte del 14 agosto 6 sono occupate e altre 2 prenotazioni aspettano la camera. Restano da vendere 10 − 6 − 2 = **2** doppie, non 4: due delle vuote sono già promesse.

- Fermando il mouse sul numero nel Tableau leggi quante prenotazioni sono state tolte: *2 camere libere la notte del 14 · già tolte 2 prenotazioni senza camera*.
- Uno zero sottolineato in giallo vuol dire che le prenotazioni senza numero sono **più** dei posti. Il suggerimento dice di quante: qualcuno va sistemato altrove.
- Un alloggio fuori servizio o chiuso per un allotment non è libero.

## Quanti arrivano, partono e restano

Home, Tableau e Situazione del giorno usano la stessa regola:

| Numero | Chi conta |
|---|---|
| **Partono**, **Partenze** | Chi parte oggi, **compreso** chi ha già fatto il check-out |
| **In casa** | Chi è arrivato e resta anche stanotte. Chi parte oggi no |
| **Da pulire** | Camere e alloggi del villaggio. Le piazzole non si puliscono |

Un ospite in un alloggio segnato fuori servizio si conta lo stesso.

## Spostare qualcuno da un settore all'altro

Trascinando una barra del Tableau da una camera a una piazzola, o viceversa, cambiano listino e dati: per questo **non si registra niente subito**. Una domanda chiede che cosa spostare:

| Scelta | Che cosa si apre |
|---|---|
| *Tutto il soggiorno: si apre la prenotazione* | La scheda, con alloggio e date già scritti. Controlla il prezzo e salva |
| *Solo da una notte in poi: si divide in due prenotazioni* | [Cambia alloggio da una data](cambiare-alloggio.md), già compilato |

Fra hotel e villaggio si passa sempre dalla scheda.

## Vedi anche

- [Prenotare una piazzola](prenotazione-piazzola.md)
- [Assegna piazzole](assegna-piazzole.md)
- [Tableau](tableau.md)
- [Camere e tipologie](../configurazione/camere-e-tipologie.md)
