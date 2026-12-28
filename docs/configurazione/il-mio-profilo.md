---
title: Il mio profilo
description: "I tuoi dati, l'email, la password e la verifica in due passaggi."
percorso: Menu utente ▸ Il mio profilo
pagina: UtentiProfileView.vue
---

# Il mio profilo

Cambia il tuo nome, l'email e la password. Qui trovi anche come funziona la verifica in due passaggi.

!!! info "In sintesi"

    - **Dove si trova:** menu con il tuo utente, in alto ▸ **Il mio profilo**
    - **Quando si usa:** dopo il primo accesso con la password temporanea, o quando cambi email

---

## A cosa serve

Hai ricevuto la password temporanea: la sostituisci subito con una tua.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Il mio profilo](../assets/img/configurazione/il-mio-profilo.png)

In alto il tuo nome con nome utente ed email; sotto i riquadri **Informazioni Personali** e **Accesso**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Descrizione** | Il tuo nome; obbligatorio |
| **Nome utente (per l'accesso)** | Per entrare puoi usare questo nome oppure la tua email |
| **Indirizzo Email** | L'email attuale |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** | Salva le informazioni personali |
| **Cambia Email** ▸ **Aggiorna Email** / **Annulla** | Cambia l'indirizzo |
| **Cambia Password** ▸ **Salva la nuova password** / **Annulla** | Cambia la password |

## Come si fa

### Cambiare la password

1. In **Accesso** premi **Cambia Password**.
2. Scrivi la **Password attuale** e la nuova password, rispettando i requisiti mostrati.
3. Premi **Salva la nuova password**: compare *Da adesso entri con la nuova password. Ti abbiamo mandato un'email di avviso.*

### Cambiare il nome o l'email

1. Apri [Utenti](utenti.md) e fai doppio clic sul tuo nome.
2. Cambia **Nome** o **Email**, senza toccare le abilitazioni.
3. Premi **Salva**.

### Attivare la verifica in due passaggi

Se l'installazione la richiede, l'attivazione avviene al primo accesso in cui è richiesta, nella schermata **Attiva l'autenticazione a due fattori**.

1. Installa sul telefono un'app di autenticazione (Google Authenticator, Microsoft Authenticator, Authy...).
2. Nell'app aggiungi un account e inquadra il codice QR. Se non riesci, apri **Non riesci a inquadrare il codice?** e inserisci la chiave a mano.
3. Scrivi il codice a 6 cifre in **Codice dall'app**.
4. Premi **Attiva e accedi**.

Agli accessi successivi compare **Autenticazione a due fattori**: scrivi il codice dell'app e premi **Accedi**.

### Se perdi il telefono

Chiedi a un amministratore di premere **Azzera due fattori** nella tua scheda in [Utenti](utenti.md): al prossimo accesso ripeti l'attivazione.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il codice è obbligatorio* / *Il codice è di 6 cifre* | Codice assente o incompleto | Scrivi le 6 cifre |
| *Codice non valido* | Codice errato o scaduto | Usa quello mostrato ora dall'app |
| *Codice gia' utilizzato, attendi quello successivo* | Codice già usato | Aspetta il successivo |
| *Sessione di accesso scaduta, rientra* | Troppo tempo sulla schermata del codice | Rifai l'accesso |

## Note

!!! warning "Nome ed email per ora si cambiano da Utenti"

    In questa schermata **Salva** e **Aggiorna Email** non registrano ancora la modifica. Apri la tua scheda in [Utenti](utenti.md), cambia **Nome** o **Email** e premi **Salva**: sulla propria scheda può farlo chiunque.

La password temporanea va cambiata qui al primo accesso.

## Vedi anche

- [Utenti](utenti.md)
- [Accesso al programma](../introduzione/accesso.md)
