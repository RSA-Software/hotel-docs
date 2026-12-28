---
title: Strutture e accessi
description: "I CIN della ditta e le credenziali per Alloggiati Web e per l'osservatorio turistico."
percorso: Configurazione ▸ Struttura ▸ Strutture e accessi
pagina: Strutture.vue
---

# Strutture e accessi

Le strutture ricettive della ditta, una per CIN, e per ognuna le utenze con cui si inviano schedine e dati
statistici.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Struttura ▸ **Strutture e accessi**
    - **Quando si usa:** prima del primo invio alla Questura o all'osservatorio; quando cambia una password; quando aggiungi un appartamento con un CIN suo

---

## A cosa serve

L'hotel ha il suo CIN. Se la stessa ditta affitta anche due appartamenti, ognuno con un CIN diverso, li aggiungi
qui: le schedine degli ospiti partono allora per la struttura giusta.

Un appartamento può avere la sua utenza Alloggiati Web, oppure usare l'utenza **Gestione appartamenti** della
struttura principale.

## Prima di cominciare

- CIN, indirizzo e comune della struttura principale sono quelli della ditta: vedi [Ditte](ditte.md).
- Utente, password e WSKEY si ottengono sul portale Alloggiati Web; per l'osservatorio *serve l'utenza rilasciata per i programmi gestionali*.
- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, la schermata si guarda soltanto.

## La schermata

![Strutture e accessi](../assets/img/configurazione/strutture-e-accessi.png)

- **A sinistra** una riga per struttura, con comune, numero di camere e lo stato dei tre accessi. La prima è sempre la **struttura principale**.
- **A destra** i dati della struttura o dell'accesso scelto. Clicca il nome per i dati, una casella di stato per l'accesso.

## Campi e indicatori

### Stato degli accessi

| Elemento | Descrizione |
|---|---|
| *Registrato* | L'utenza c'è |
| *Da configurare* | Manca l'utenza: gli invii non partono |
| *Manca l'ID appartamento* | Si invierebbe con Gestione appartamenti, ma nei dati della struttura manca l'**ID appartamento Alloggiati Web** |
| *Via appartamenti* | Nessuna utenza propria: le schedine partono con Gestione appartamenti |
| *Della principale* | Si usa l'utenza Gestione appartamenti della struttura principale |
| *Facoltativa*, *Non serve* | Non c'è niente da fare |

### Dati della struttura

| Elemento | Descrizione |
|---|---|
| **Descrizione** | Fino a 50 caratteri. Obbligatoria |
| **Attiva** | Togli la spunta se la struttura è chiusa |
| **CIN**, **CIR** | I codici identificativi, fino a 20 caratteri |
| **Indirizzo**, **Comune** | Dove si trova |
| **ID appartamento Alloggiati Web** | Un numero, fino a 6 cifre. Serve con Gestione appartamenti |
| **Codice osservatorio turistico** | Il codice dato dall'osservatorio |
| **Apertura**, **Chiusura** | Le date di apertura e chiusura |

### Accessi

| Elemento | Descrizione |
|---|---|
| **Utente**, **Password** | Le credenziali del portale |
| **WSKEY** | La chiave per i programmi, *si genera sul portale della Polizia*. Non c'è per l'osservatorio |
| **Zona** | Solo osservatorio: la regione, che compila l'**Indirizzo** del servizio |
| **Codice struttura** | Solo osservatorio e solo per la struttura principale |

Password e WSKEY registrate non si vedono mai: al loro posto c'è *Registrata: scrivi solo per cambiarla*.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva i dati e gli accessi della struttura aperta |
| **Nuova struttura** | Aggiunge una struttura |
| **Elimina** | Cancella la struttura. Diventa **Annulla** mentre ne crei una |
| **Elimina questo accesso** | Toglie le credenziali del portale aperto |

## Come si fa

### Registrare l'accesso ad Alloggiati Web

1. Nella riga della struttura clicca la casella **Alloggiati Web**.
2. Scrivi **Utente**, **Password** e **WSKEY**.
3. Premi **Salva**. La casella diventa *Registrato*.

### Aggiungere un appartamento con il suo CIN

1. Premi **Nuova struttura**.
2. Compila **Descrizione**, **CIN** e gli altri dati. Se non ha un'utenza propria scrivi l'**ID appartamento Alloggiati Web**.
3. Premi **Salva**. Compare *Struttura inserita: ora si possono indicare gli accessi ai portali*.
4. Indica i suoi accessi, se ne ha.
5. In [Camere e tipologie](camere-e-tipologie.md) apri le sue camere e scegli la **Struttura (CIN)**. Nella riga della struttura aumenta il numero di camere.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca la descrizione della struttura* | Campo vuoto | Compilalo |
| *&lt;campo&gt;: al massimo &lt;n&gt; caratteri* | Testo troppo lungo | Accorcialo |
| *L'ID appartamento di Alloggiati Web è un numero* | Ci sono lettere | Scrivi solo cifre |
| *La data di chiusura non può essere precedente alla data di apertura* | Date non in ordine | Correggile |
| *Manca l'utente* / *Manca la password* | Credenziali incomplete | Completale |
| *Scegli la zona dell'osservatorio turistico* | Manca la **Zona** | Sceglila |
| *L'indirizzo del servizio deve iniziare con https://* | Indirizzo scritto a mano non valido | Correggilo o scegli di nuovo la **Zona** |
| *L'accesso è stato modificato da un'altra postazione: rileggilo prima di salvare* | Due persone sullo stesso accesso | Cambia struttura, torna e riscrivi |
| *Ci sono modifiche non salvate* / *Le modifiche a questa struttura andranno perse.* | Stai passando a un'altra struttura o chiudendo la linguetta | **Lascia** per perderle |
| *La struttura principale è la ditta: non si elimina.* | **Elimina** sulla prima riga | Niente |
| *Eliminare &lt;struttura&gt;?* / *Si cancellano anche i suoi accessi ai portali.* | Hai premuto **Elimina** | Conferma o torna indietro |
| *Eliminare questo accesso?* | *Da qui non si potrà più inviare con questa utenza* | Conferma o torna indietro |
| *Non si può eliminare &lt;codice&gt;: compare in &lt;n&gt; &lt;documenti&gt;* | La struttura ha camere, schedine, chiusure o invii | Togli la spunta **Attiva** |

## Note

- Le zone segnate *(solo file)* non hanno l'invio diretto: il programma prepara il file da caricare sul portale. Per
  queste utente e password non sono obbligatori.
- Per una struttura nuova il programma propone la zona della principale.

## Vedi anche

- [Ditte](ditte.md)
- [Camere e tipologie](camere-e-tipologie.md)
- [Questura e ISTAT](../adempimenti/questura-e-istat.md)
- [Invii ai portali](../adempimenti/invii-ai-portali.md)
