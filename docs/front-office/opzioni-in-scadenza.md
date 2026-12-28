---
title: Opzioni in scadenza
description: "Le prenotazioni in attesa di conferma, ordinate per scadenza: confermarle, prorogarle o annullarle."
percorso: Prenotazioni ▸ Opzioni in scadenza
pagina: OpzioniScadenza.vue
---

# Opzioni in scadenza

Raccoglie le prenotazioni ancora da confermare, dalla scadenza più vicina, e permette di confermarle, prorogarle o annullarle.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ Opzioni in scadenza
    - **Quando si usa:** ogni giorno, per non tenere ferme camere che nessuno ha confermato

---

## A cosa serve

Un'opzione tiene occupata la camera fino a una data. Se il cliente non risponde, la camera resta bloccata finché qualcuno non decide.

Per esempio: la famiglia Rossi ha un'opzione che scade domani. La trovi in cima all'elenco, chiami il numero che vedi nella scheda a destra e, secondo la risposta, premi **Conferma l'opzione**, **Proroga** o **Annulla**.

Alla scadenza il programma non annulla niente da solo: l'opzione risulta scaduta, ma continua a tenere la camera.

## Prima di cominciare

- Le opzioni si registrano nella [Scheda della prenotazione](prenotazione.md), con **Waiting** a **Sì** e la data in **Opzione fino al**.

## La schermata

![Opzioni in scadenza](../assets/img/front-office/opzioni-in-scadenza.png)

- **Fascia in alto:** comandi e ricerca per ospite, numero o pratica.
- **Filtri:** periodo di scadenza, opzioni già scadute, opzioni senza scadenza, agenzia e trattamento. **Azzera** li riporta come all'apertura.
- **Elenco:** una riga per opzione.
- **Scheda a destra:** i dati dell'opzione scelta, le proroghe e i pulsanti.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Periodo** | Le scadenze da mostrare. All'apertura i prossimi 7 giorni; sono pronti **Prossimi 7 giorni** e **Prossimi 30 giorni** |
| **Comprese le già scadute** | Mostra anche le opzioni con la data passata. È già attivo |
| **Anche senza scadenza** | Aggiunge le opzioni senza data |
| **Agenzia**, **Trattamento** | Mostrano solo il valore scelto, oppure lo escludono |
| **Scadenza** | La data e l'urgenza: *scaduta da…*, *scade oggi*, *scade domani*, *tra…*, *senza scadenza* |
| **Ospite** | Il nome, con agenzia e numero della prenotazione |
| **Arrivo**, **Notti**, **Totale** | I dati del soggiorno |
| **Contatti** | Telefono ed email dell'ospite |
| **Camera** | Il numero, oppure la tipologia con *(da assegnare)* |
| **Proroga a** | **+1 giorno**, **+3 giorni**, **+7 giorni** o una data. I giorni si contano dalla scadenza, o da oggi se è già passata |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Conferma**, **Conferma l'opzione** | La prenotazione diventa confermata |
| **Proroga**, **Proroga al &lt;data&gt;** | Sposta la scadenza al giorno indicato sul pulsante |
| **Annulla per scadenza**, **Annulla** | Chiude la prenotazione come scaduta e libera la camera |
| **Apri**, **Apri la prenotazione** | Apre la [scheda della prenotazione](prenotazione.md); lo stesso fa il doppio clic |
| **Stampa** | Stampa le opzioni dell'elenco |

## Come si fa

### Confermare un'opzione

1. Clicca l'opzione nell'elenco.
2. Premi **Conferma l'opzione**.
3. Compare *Opzione di &lt;ospite&gt; confermata* e la riga sparisce dall'elenco.

### Prorogare un'opzione

1. Clicca l'opzione.
2. In **Proroga a** scegli i giorni, oppure **data…** per indicare la nuova scadenza.
3. Premi **Proroga al &lt;data&gt;**.
4. L'opzione riporta la nuova scadenza. Se cade fuori dal periodo scelto non la vedi più nell'elenco.

### Annullare un'opzione scaduta

1. Clicca l'opzione.
2. Premi **Annulla**.
3. Alla domanda premi **Annulla la prenotazione**.
4. Compare *Prenotazione di &lt;ospite&gt; annullata per scadenza* e la camera torna libera.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna opzione da confermare con questi filtri.* | Nel periodo scelto non ce ne sono | Allarga il periodo o premi **Azzera** |
| *Nessuna opzione da stampare con questi filtri.* | L'elenco è vuoto | Allarga il periodo o premi **Azzera** |
| *Scegli un'opzione.* | Hai premuto un comando senza una riga scelta | Clicca l'opzione |
| *La nuova scadenza non può essere già passata.* | La data della proroga è prima di oggi | Scegli una data da oggi in poi |
| *Vuoi annullare per scadenza la prenotazione n. &lt;numero&gt;/&lt;anno&gt; di &lt;ospite&gt;? Camera, tipologia e allotment tornano liberi.* | Conferma prima dell'annullamento | Premi **Annulla la prenotazione**, oppure torna indietro |

## Note

!!! warning "Un'opzione annullata non torna attiva"

    Se il cliente conferma in ritardo devi registrare una prenotazione nuova.

- La conferma non cancella la data in **Opzione fino al**, ma da quel momento la prenotazione non è più un'opzione: l'email che invii dopo è una conferma.
- La **Stampa** contiene le opzioni che vedi nell'elenco, con tutti i filtri e la ricerca.
- Una [prenotazione con più camere](prenotazione-piu-camere.md) inserita con una scadenza non compare qui finché non metti **Waiting** a **Sì** nella scheda delle sue camere.

## Vedi anche

- [Prenotazioni](prenotazioni.md)
- [Scheda della prenotazione](prenotazione.md)
- [Disponibilità](disponibilita.md)
