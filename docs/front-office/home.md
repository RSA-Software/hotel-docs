---
title: Home
description: "Il banco del ricevimento: preferiti, arrivi, partenze, ospiti in casa e cose da fare oggi."
percorso: Home
pagina: Dashboard.vue
---

# Home

La pagina che si apre all'ingresso nel programma. Riunisce i movimenti di oggi, le cose da fare e le funzioni che usi più spesso.

!!! info "In sintesi"

    - **Dove si trova:** prima voce del menu, **Home**
    - **Quando si usa:** all'inizio del turno e ogni volta che serve il quadro della giornata

---

## A cosa serve

Alle otto apri il programma e vedi subito quanti arrivi devi registrare, quanti conti chiudere e quali camere pulire prima degli arrivi. La camera 104 parte oggi: nella scheda **Partenze** premi **Conto** sulla sua riga e arrivi direttamente al conto, senza cercarlo nel menu.

## Prima di cominciare

*Nessun prerequisito.* I numeri vengono dalle prenotazioni e dagli arrivi già registrati.

## La schermata

![Home](../assets/img/front-office/home.png)

- **Testata**: data, saluto con il tuo nome, ditta, esercizio aperto e versione del programma.
- **I miei preferiti**: le tessere delle funzioni che hai scelto. Su **Arrivi** e **Prenotazioni** compare anche il numero degli arrivi da registrare oggi e delle opzioni in scadenza.
- **Tutti**, **Hotel**, **Villaggio**, **Campeggio**: il settore, se ne hai più d'uno. Vedi [Hotel, villaggio e campeggio insieme](settori.md).
- **Pulsanti grandi**: le quattro operazioni più frequenti del banco.
- **Movimenti di oggi**: tre schede, **Arrivi**, **Partenze** e **In casa**, ognuna con il suo numero.
- **Da fare**: gli adempimenti e le attività della giornata.

I dati si rileggono ogni volta che torni sulla Home.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Esercizio** | L'anno di lavoro aperto |
| **Arrivi** | Chi arriva oggi: camera (— se non è ancora assegnata), ospite, persone, notti, trattamento e agenzia. Chi è già registrato porta la scritta *Arrivato* |
| **Partenze** | Chi parte oggi, compreso chi è già andato via. Chi ha già fatto il check-out porta la scritta *Partito* |
| **In casa** | Gli ospiti presenti che non partono oggi, con il giorno di partenza |
| **Schedine P.S. da inviare** | Richiamo all'*Invio ad Alloggiati Web*. Non indica quante schedine mancano |
| **Opzioni in scadenza** | Le opzioni da confermare entro domani; sotto, quante sono già scadute |
| **Piazzole da assegnare** | Solo se hai un campeggio: gli arrivi dei prossimi 7 giorni senza numero |
| **Rate dei contratti** | Solo se hai un campeggio: quante rate dei contratti stagionali sono scadute senza un documento |
| **Camere da pulire** | Le camere da pulire, escluse quelle fuori servizio. Le piazzole non si contano |
| **Chiusura del giorno** | Richiamo al *Registro di P.S. e ISTAT* |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi** | Apre la ricerca per aggiungere un preferito; il pulsante diventa **Chiudi** |
| **X** sulla tessera | *Togli dai preferiti* |
| **Nuova prenotazione** | Apre una [prenotazione](prenotazione.md) vuota |
| **Check-in** (pulsante grande) | Apre [Arrivi da prenotazione](arrivi-da-prenotazione.md); sotto, il numero degli arrivi da registrare |
| **Check-out** | Apre [Conto e partenza](conto-e-partenza.md); sotto, il numero dei conti da chiudere |
| **Camera libera** | Apre la [Disponibilità](disponibilita.md) |
| **Check-in** (riga di **Arrivi**) | Apre l'[arrivo](arrivo.md) con i dati della prenotazione. Vale anche per una piazzola |
| **Conto** (riga di **Partenze**) | Apre il conto dell'ospite |
| **Addebito** (riga di **In casa**) | Apre il conto dell'ospite, dove inserisci l'addebito |
| Voci di **Da fare** | **Schedine P.S. da inviare** e **Chiusura del giorno** aprono [Questura e ISTAT](../adempimenti/questura-e-istat.md); **Opzioni in scadenza** apre le [Prenotazioni](prenotazioni.md); **Piazzole da assegnare** apre [Assegna piazzole](assegna-piazzole.md); **Rate dei contratti** apre [Rate dei contratti](rate-contratti.md); **Camere da pulire** apre [Camere e tipologie](../configurazione/camere-e-tipologie.md) |

## Come si fa

### Aggiungere una funzione ai preferiti

1. Premi **Aggiungi**.
2. Scrivi una parte del nome della funzione, per esempio *listini*. Compaiono al massimo otto risultati.
3. Clicca la funzione, oppure premi ++enter++ per aggiungere la prima dell'elenco.
4. Premi **Chiudi**, oppure ++esc++: la nuova tessera è fra i preferiti.

### Cambiare l'ordine dei preferiti

1. Trascina una tessera nella nuova posizione. Da tastiera, seleziona la tessera e premi ++alt+left++ o ++alt+right++.
2. Le tessere restano nell'ordine scelto.

### Registrare l'arrivo di una prenotazione di oggi

1. Apri [Arrivi da prenotazione](arrivi-da-prenotazione.md), oppure clicca con il tasto destro la prenotazione sul [Tableau](tableau.md) e scegli **Check-in**.
2. L'arrivo si apre con i dati della prenotazione già compilati.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun arrivo previsto oggi.* | Nessuna prenotazione e nessun arrivo con la data di oggi | Nulla |
| *Nessuna partenza oggi.* | Nessun ospite in casa parte oggi | Nulla |
| *Nessun ospite in casa.* | Non ci sono ospiti presenti oltre a quelli in partenza | Nulla |
| *Nessuna funzione trovata.* | Il testo cercato non corrisponde a nessuna voce del menu | Prova con un'altra parola |
| *Nessun preferito* | Non hai ancora scelto preferiti | Premi **Aggiungi** |
| *&lt;n&gt; rate scadute* / *Nessuna rata scaduta* | La situazione delle rate dei contratti | Clicca la riga per vedere quali sono |
| *Non disponibile* | Le rate dei contratti non si sono lette | Controlla la rete e riapri la Home |

## Note

- I preferiti restano nel browser in uso, distinti per ditta e per utente: su un altro computer vanno scelti di nuovo.
- Le opzioni in scadenza si contano qualunque sia la data di arrivo, comprese quelle già scadute.
- Chi ha un [contratto stagionale](contratti-stagionali.md) non compare fra arrivi, partenze e ospiti in casa: il contratto riserva la piazzola, non dice chi c'è.

## Vedi anche

- [Una giornata in hotel](../introduzione/una-giornata.md)
- [Situazione del giorno](situazione-del-giorno.md)
- [Tableau](tableau.md)
- [Conto e partenza](conto-e-partenza.md)
- [Rate dei contratti](rate-contratti.md)
