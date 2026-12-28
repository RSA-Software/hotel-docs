---
title: Utenti
description: "Chi può entrare nel programma, con quali abilitazioni e con quale password."
percorso: Configurazione ▸ Utenti ▸ Utenti
pagina: UtentiView.vue
---

# Utenti

Crea gli utenti, assegna i gruppi, le abilitazioni e la password.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Utenti ▸ Utenti
    - **Quando si usa:** all'arrivo di un nuovo collaboratore, quando cambia mansione o ha perso l'accesso

---

## A cosa serve

Arriva il nuovo portiere di notte: crei l'utente con la sua email, gli assegni il gruppo del ricevimento e riceve la password temporanea.

## Prima di cominciare

- I [gruppi utenti](gruppi-utenti.md) con i relativi [permessi](permessi.md).
- Per cambiare i dati degli altri devi essere amministratore o avere i permessi giusti: vedi [Chi può modificare chi](#chi-puo-modificare-chi).

## La schermata

![Utenti](../assets/img/configurazione/utenti.png)

**Elenco.** Colonne **Codice**, **Nome utente**, **Descrizione**, **Email**, **Accesso web**, **Ruolo** (**Amministratore** o **Operatore**).

**Scheda.** Sezioni **Utente e gruppi**, **Abilitazioni**, **Email, firma e depositi** (un solo salvataggio) e, per gli utenti salvati, **Accesso e password**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Utente** (codice), **Nome**, **Nome Utente (per l'accesso)** | Il nome utente è obbligatorio; una volta salvato non si cambia da qui |
| **Email** | Obbligatoria: riceve la password temporanea |
| **Logo**, **Registro**, **Mostra Record** | Logo (0 = predefinito), registro, record da mostrare (**ATTIVI**, **CANCELLATI**, **TUTTI**) |
| **Deposito**, **Sezione**, **Operatore**, **Agente** | Limiti e collegamenti |
| **Gruppi Utente** | Le caselle assegnano i gruppi; ogni clic si salva subito. Disponibili dopo il primo salvataggio |
| **Accesso** | **Abilita Accesso Web**, **Abilita Amministrazione Web**, **Privilegi Amministratore**, **Solo App FacileSmart (niente FacileNext e API)**, **Può fissare i messaggi nella chat Tutti** |
| **Cassa e POS** | **Disabilita Rapporti e Azzeramenti Cassa**, **Disabilita Stampe (POS)**, **Disabilita Stampa Preconti**, **Abilita Movimentazione Cassa dopo Chiusure** |
| **Documenti e dati** | **Disabilita Consultazione Prezzi Acquisto**, **Abilita Sblocco Documenti**, **Abilita Blocco Cancellazioni Dati**, **Può inviare PEC** |
| **Fatture elettroniche**, **Widget della Dashboard** | Download degli stati e delle fatture passive; riquadri della dashboard |
| **Impostazioni per Invio Email** | Server SMTP, porta, password (scrivila solo per cambiarla), SSL, TLS, firma in formato .rtf |
| **Depositi abilitati** | I depositi su cui l'utente lavora |
| **Firma Digitale e RENTRI** | Per ora non serve compilarlo: quello che scrivi non viene salvato |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna**, **Nuovo**, **Modifica** | Nell'elenco |
| **Salva** ++f2++ | Salva la scheda |
| **Ricarica** | Scarta le modifiche e rilegge l'utente |
| **Firma Email** | Allega un file .rtf da usare come firma |
| **Salva password** | Cambia la tua password (solo sulla tua scheda) |
| **Invia password temporanea** | Manda una password temporanea a un altro utente |
| **Azzera due fattori** | Fa rifare l'attivazione del secondo fattore |

## Come si fa

### Creare un utente

1. Premi **Nuovo**.
2. Scrivi **Nome**, **Nome Utente (per l'accesso)** ed **Email**.
3. Premi **Salva**: l'accesso web si abilita e compare *La password temporanea e' stata inviata a &lt;email&gt;. Al primo accesso l'utente la cambia da Profilo.*
4. Apri di nuovo **Gruppi Utente** e spunta i gruppi.

### Chi può modificare chi

| Chi sei | Che cosa puoi cambiare |
|---|---|
| **Amministratore** (l'utente *ADMIN* o chi ha **Abilita Amministrazione Web**) | Tutto, di tutti |
| **Chiunque, sulla propria scheda** | Nome, email, password, server email e firma, logo, registro, **Mostra Record**, widget. Le abilitazioni, i limiti (deposito, sezione, agente, operatore) e i gruppi no |
| **Chi ha la Modifica su *GESTIONE UTENTI*** | I dati e la password degli altri, ma solo di chi **non** può più di lui |

«Non può più di te» vuol dire che hai anche tu tutti i suoi permessi e i suoi sblocchi: movimentazione cassa dopo le chiusure, sblocco documenti, invio PEC, messaggi fissati in chat, scarico delle fatture elettroniche. **Abilita Blocco Cancellazioni Dati** è un divieto e conta al contrario: se tu ce l'hai, modifichi solo chi ce l'ha.

I dati di un amministratore, compreso chi ha **Privilegi Amministratore**, li cambia solo un amministratore.

**Esempio.** Laura cura gli utenti e non è amministratrice. Ha la **Modifica** su *GESTIONE UTENTI*, ma non lo sblocco dei documenti. Può cambiare l'email del portiere e mandargli una password nuova; non può farlo con il contabile, che ha **Abilita Sblocco Documenti**, né con *ADMIN*.

!!! warning "Dopo l'aggiornamento"

    Chi gestiva gli utenti senza essere amministratore non può più farlo, finché un amministratore non dà al suo gruppo la **Modifica** su *GESTIONE UTENTI* in [Permessi](permessi.md).

    Conviene anche cambiare la password di *ADMIN*.

Chi crea un utente può mandargli la password temporanea nei dieci minuti successivi, anche senza quel permesso, purché il nuovo utente non sia amministratore.

### Cambiare la tua password

1. Apri la tua scheda, **Accesso e password**.
2. Scrivi **Password attuale**, **Nuova password** e **Conferma**. La nuova password deve avere da 8 a 30 caratteri, almeno una lettera e un numero.
3. Premi **Salva password**: compare *Password cambiata. Ti abbiamo mandato un'email di avviso.*

### Ridare l'accesso a chi l'ha perso

1. Apri la scheda dell'utente, **Accesso e password**.
2. Premi **Invia password temporanea** e conferma con **Invia**: compare *Password temporanea inviata a &lt;email&gt;.*

Se l'email non parte, il messaggio di errore riporta la password: comunicala tu all'utente.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scrivi il nome utente nel tab Generale: e' il nome con cui si entra nel programma.* | Nome utente mancante | Scrivilo in **Utente e gruppi** |
| *Scrivi l'email dell'utente: gli arriva li' la password temporanea per il primo accesso.* | Email mancante | Scrivila |
| *Si può allegare solo un file .rtf.* | Firma in un altro formato | Salva la firma come .rtf |
| *Non hai il permesso di cambiare i gruppi e i permessi degli utenti. Chiedilo a chi amministra il programma.* | Ti manca il permesso *GRUPPI UTENTE E PERMESSI* | Rivolgiti a un amministratore: vedi [Permessi](permessi.md) |
| *Non puoi dare un permesso che non hai. Chiedilo a chi amministra il programma.* | Il gruppo ha permessi che tu non hai | Rivolgiti a un amministratore |
| *Solo un amministratore può dare o togliere a un utente l'amministrazione del programma.* | Hai cambiato **Abilita Amministrazione Web** o **Privilegi Amministratore** senza essere amministratore | Rimetti la spunta com'era, o chiedi a un amministratore |
| *Non puoi modificare i dati di &lt;nome&gt;. Chiedilo a chi amministra il programma.* | Ti manca il permesso, l'utente può più di te, o hai cambiato una tua abilitazione. Non è stato salvato niente | Chiedi a un amministratore. Sulla tua scheda premi **Ricarica** e cambia solo i tuoi dati |
| *L'email "&lt;email&gt;" e' il nome utente di un altro: scrivine un'altra.* | Un altro utente entra con quell'indirizzo come nome utente | Scrivi un'altra email |
| *Togliere la firma delle email di &lt;nome&gt;?* | Conferma | **Togli** o **Annulla** |
| *L'ID credenziali RENTRI deve essere di 9 caratteri.* | Hai scritto un **ID Credenziali** di lunghezza diversa | Lascialo vuoto: il campo non viene salvato |
| *Le due password non sono uguali.* / *La nuova password non rispetta ancora tutti i requisiti.* / *Scrivi la password attuale.* | Cambio password incompleto | Completa i campi |
| *Manca l'email: scrivila nel tab Generale e salva.* | Invio password senza email | Aggiungi l'email |
| *Prima abilita l'accesso web nel tab Generale e salva.* | Accesso web spento | Spunta **Abilita Accesso Web** (in **Abilitazioni**) e salva |
| *&lt;nome&gt; dovrà inquadrare un nuovo codice QR al prossimo accesso. Continuare?* | Conferma di **Azzera due fattori** | **Azzera** o **Annulla** |
| *Il secondo fattore non e' attivo su questa installazione* / *Solo un amministratore puo' azzerare il secondo fattore* | Azzeramento non consentito | Chiedi a un amministratore |

## Note

La sezione **Autenticazione a due fattori** compare solo se l'installazione la prevede. Non c'è un pulsante per eliminare un utente in questa schermata.

## Vedi anche

- [Gruppi utenti](gruppi-utenti.md)
- [Permessi](permessi.md)
- [Il mio profilo](il-mio-profilo.md)
- [Accesso al programma](../introduzione/accesso.md)
