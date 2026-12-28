---
title: Accesso al programma
description: Entrare in Facile Hotel, confermare l'accesso con il codice dal telefono, recuperare la password e capire quando scade la sessione.
---

# Accesso al programma

Facile Hotel si apre dal browser, all'indirizzo della tua azienda. Non c'è niente da installare: servono
l'indirizzo, il nome utente e la password che ti ha dato l'amministratore.

![Facile Hotel - la pagina di accesso](../assets/img/introduzione/accesso.png)

## Entrare

1. Apri nel browser l'indirizzo di Facile Hotel della tua azienda.
2. Scrivi il **Nome utente o email**.
3. Scrivi la **Password**. L'occhio a destra la mostra o la nasconde.
4. Premi **Accedi**.
5. Se il programma chiede un codice, segui [La verifica in due passaggi](#la-verifica-in-due-passaggi).
6. Si apre la [Home](../front-office/home.md).

Il pulsante **Accedi** compare quando il programma ha riconosciuto l'azienda dall'indirizzo: nell'attesa leggi
*Collegamento al servizio...*. Se non la riconosce lo dice, e con **Riprova** ripete la ricerca.

## La verifica in due passaggi

Se la tua azienda la usa, oltre alla password serve un codice di 6 cifre generato da un'app sul telefono. La accende
l'assistenza, per tutti gli utenti dell'azienda.

### La prima volta

1. Installa sul telefono un'app di autenticazione, per esempio Google Authenticator, Microsoft Authenticator o Authy.
2. Entra con nome utente e password: si apre **Attiva l'autenticazione a due fattori**.
3. Inquadra con l'app il codice QR sullo schermo.
4. Scrivi in **Codice dall'app** le 6 cifre che vedi sul telefono.
5. Premi **Attiva e accedi**: entri nel programma.

Se la fotocamera non legge il codice, clicca **Non riesci a inquadrare il codice?**: compare la chiave da
scrivere a mano nell'app, scegliendo il tipo basato sull'ora.

### Le volte dopo

1. Entra con nome utente e password: si apre **Autenticazione a due fattori**.
2. Scrivi in **Codice** le 6 cifre che l'app mostra in quel momento.
3. Premi **Accedi**: entri nel programma.

Se ricarichi la pagina mentre ti chiede il codice, torni alla richiesta di nome utente e password.

**Hai perso il telefono?** Chiedi a un amministratore di azzerare l'autenticazione a due fattori dalla tua
scheda in [Utenti](../configurazione/utenti.md): al prossimo accesso la attivi di nuovo.

## Password dimenticata

Funziona se il tuo utente ha un indirizzo email e l'accesso web.

1. Nella pagina di accesso clicca **Password Dimenticata?**.
2. Scrivi la tua **Email**.
3. Premi **Invia il link**: compare *Controlla la posta*.
4. Apri l'email e premi **Scegli una nuova password**.
5. Scrivi la **Nuova password** e ripetila in **Conferma la nuova password**.
6. Premi **Salva la nuova password**: compare *Password cambiata*.
7. Premi **Vai all'accesso** ed entra con la password nuova.

La password deve avere da 8 a 30 caratteri, almeno una lettera e almeno un numero.

Il link vale **un'ora** e si usa una volta sola. Se è scaduto, clicca **Il link e' scaduto? Chiedine un altro**.

Se l'email non arriva, guarda nella posta indesiderata. Per riservatezza il programma non dice se l'indirizzo
appartiene a un utente: se non arriva niente, chiedi all'amministratore una password temporanea.

Per cambiare una password che ricordi usa invece [Il mio profilo](../configurazione/il-mio-profilo.md).

## Quando scade la sessione

Mentre lavori la sessione si rinnova da sola. Se resti fermo a lungo, 5 minuti prima della fine compare
**Sessione in scadenza**:

- *La sessione scade alle &lt;ora&gt; per inattività. Riprendi a lavorare per prolungarla, altrimenti sarà necessario accedere di nuovo.*
- *La sessione scade alle &lt;ora&gt;. Salva il lavoro in corso: dopo sarà necessario accedere di nuovo.*

Quando la sessione è scaduta torni alla pagina di accesso con il messaggio *La sessione è scaduta. Accedi di
nuovo per continuare.* Dopo l'accesso si riapre la pagina in cui eri.

La durata la imposta l'assistenza: di norma sono tre ore senza usare il programma.

!!! warning "Salva prima di allontanarti"
    Alla scadenza della sessione le modifiche non ancora salvate si perdono.

## Uscire

1. Clicca la tua foto in alto a destra.
2. Clicca **Esci**: torni alla pagina di accesso.

Su un computer usato da più persone esci sempre: le operazioni restano registrate a nome dell'utente entrato.

## Messaggi

| Messaggio | Causa | Che cosa fare |
| --- | --- | --- |
| *Nome utente (o email) e password non corrispondono. Controlla di averli scritti bene, oppure usa "Password dimenticata".* | Nome utente o password sbagliati | Riscrivili, controllando maiuscole e minuscole |
| *L'accesso dal web non e' abilitato per questo utente: chiedi all'amministratore di spuntare "Abilita Accesso Web" nella sua scheda.* | L'utente esiste ma non può entrare dal web | L'amministratore spunta **Abilita Accesso Web** in [Utenti](../configurazione/utenti.md) |
| *E' stato raggiunto il massimo numero di utenti* | Sono già collegati tutti gli utenti previsti dalla licenza | Fai uscire chi non sta lavorando |
| *Per questo indirizzo non si trova un servizio attivo e non si può accedere. Controlla la connessione a internet e l'indirizzo nella barra del browser. Se il messaggio resta, chiama l'assistenza.* | L'indirizzo è scritto male, manca la rete o il servizio dell'azienda non è attivo | Controlla indirizzo e rete, poi premi **Riprova** |
| *Impossibile recuperare la licenza nel tempo previsto.* | Il servizio delle licenze non risponde | Controlla la rete e ricarica la pagina |
| *Il codice è obbligatorio* | Manca il codice dal telefono | Scrivi le 6 cifre |
| *Il codice è di 6 cifre* | Il codice è incompleto | Scrivi tutte e 6 le cifre |
| *Codice non valido* | Il codice è sbagliato o già cambiato | Usa quello che l'app mostra adesso e controlla che l'ora del telefono sia automatica |
| *Codice gia' utilizzato, attendi quello successivo* | Lo stesso codice è già servito per entrare | Aspetta che l'app ne mostri un altro |
| *Troppi tentativi. Riprova fra &lt;n&gt; minuti.* | Troppi codici sbagliati di seguito | Aspetta il tempo indicato |
| *Sessione di accesso scaduta, rientra* | È passato troppo tempo fra la password e il codice | Ricomincia da nome utente e password |
| *Scrivi il tuo indirizzo email.* | La casella **Email** è vuota | Scrivi l'indirizzo del tuo utente |
| *L'indirizzo email non sembra valido.* | L'indirizzo è scritto male | Correggilo |
| *Non riesco a collegarmi al server della tua azienda. Riprova tra qualche minuto.* | Il server dell'azienda non risponde | Riprova; se continua, avvisa l'assistenza |
| *Il recupero della password funziona solo dalla pagina di accesso pubblicata del programma.* | Hai aperto il programma da un indirizzo diverso da quello della tua azienda | Aprilo dal suo indirizzo |
| *Il link e' incompleto. Aprilo di nuovo dall'email, oppure chiedine un altro.* | L'indirizzo è stato copiato a metà | Clicca il pulsante dentro l'email |
