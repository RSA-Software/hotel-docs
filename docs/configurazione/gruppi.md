---
title: Gruppi
description: "I gruppi dell'anno (gite, squadre, matrimoni) da collegare a prenotazioni e arrivi."
percorso: Configurazione ▸ Struttura ▸ Gruppi
pagina: Gruppi.vue
---

# Gruppi

L'elenco dei gruppi dell'anno: un nome e due date, da collegare a prenotazioni, arrivi e documenti.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Struttura ▸ **Gruppi**
    - **Quando si usa:** quando arriva la richiesta di una comitiva

---

## A cosa serve

Un coro prenota dodici camere dal 26 al 30 dicembre. Crei il gruppo una volta e lo indichi in ogni prenotazione:
così le dodici camere restano legate fra loro.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Gruppi](../assets/img/configurazione/gruppi.png)

Una tabella con i gruppi dell'anno scelto. Si scrive direttamente nelle righe. Le righe con un errore sono in rosso.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Anno** | L'anno dei gruppi mostrati |
| *Cerca per codice o nome* | Filtra le righe |
| **Codice** | Lo assegna il programma al salvataggio. Prima è *nuovo* |
| **Descrizione** | Fino a 30 caratteri. Obbligatoria |
| **Arrivo**, **Partenza** | Facoltativi |
| **Usi** | In quante prenotazioni, arrivi, soggiorni e documenti compare |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva le righe modificate. Fra parentesi quante sono |
| **Nuovo gruppo** | Aggiunge una riga. Solo nell'esercizio aperto |
| **Elimina**, o il cestino della riga | Cancella il gruppo, se non è usato |
| **Annulla modifiche** | Rilegge i gruppi come sono salvati |
| **Stampa** | Stampa i gruppi dell'anno scelto |

## Come si fa

### Creare un gruppo

1. Premi **Nuovo gruppo**.
2. Scrivi la **Descrizione** e, se le conosci, le date di **Arrivo** e **Partenza**.
3. Premi **Salva**. Compare *Gruppo salvato* e la riga prende il suo codice.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca la descrizione* | Riga senza nome | Scrivilo |
| *La partenza non può venire prima dell'arrivo* | Date non in ordine | Correggile |
| *&lt;n&gt; gruppi non salvati: guarda le righe in rosso* | Alcune righe hanno un errore | Correggile e salva di nuovo |
| *Scegli prima il gruppo da eliminare* | Nessuna riga scelta | Clicca la riga |
| *Eliminare il gruppo &lt;codice&gt;?* | Hai premuto **Elimina** | Conferma o torna indietro |
| *Non si può eliminare il gruppo &lt;codice&gt;/&lt;anno&gt;: compare in &lt;elenco&gt;* | Il gruppo è usato | Lascialo in archivio |
| *Ci sono modifiche non salvate* | Stai cambiando anno o chiudendo la linguetta | **Lascia** per perderle |
| *Il gruppo è stato modificato da un'altra postazione: rileggilo prima di salvare* | Due persone sullo stesso gruppo | Premi **Annulla modifiche** e riscrivi |

## Note

- Lo stesso codice in un altro anno è un altro gruppo.
- I gruppi nuovi nascono sempre nell'esercizio aperto; quelli degli altri anni si possono solo modificare.

## Vedi anche

- [Scheda della prenotazione](../front-office/prenotazione.md)
- [Scheda dell'arrivo](../front-office/arrivo.md)
