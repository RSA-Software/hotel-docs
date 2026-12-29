---
title: Corse del giorno
description: "I transfer di un giorno: chi va preso o accompagnato, chi guida, con che mezzo, e chi deve ancora pagare."
percorso: Transfer ▸ Corse del giorno
pagina: transfer/Corse.vue
---

# Corse del giorno

Tutte le corse da e per aeroporti, stazioni e porti, in ordine di orario. Qui scegli chi guida, prepari il foglio per l'autista, mandi la conferma al
cliente e fai pagare chi non dorme in hotel.

!!! info "In sintesi"

    - **Dove si trova:** Transfer ▸ **Corse del giorno**
    - **Quando si usa:** ogni mattina per organizzare la giornata, e quando un esterno chiede una corsa

---

## A cosa serve

Domani arrivano tre famiglie in aeroporto e due ripartono. Vedi gli orari uno sotto l'altro, dai le prime due alla tua navetta e la terza al taxi, e
mandi a ognuno il suo foglio.

## Prima di cominciare

- Serve almeno un luogo con il suo prezzo: vedi [Transfer: luoghi, mezzi e autisti](../configurazione/transfer.md).
- Serve il permesso *TRANSFER* in [Permessi](../configurazione/permessi.md).

## La schermata

![Corse del giorno](../assets/img/front-office/transfer-corse.png)

In alto il giorno, sotto le quattro viste con il numero di corse e, se servono, i filtri per autista e per luogo. Poi l'elenco. Un clic su una riga
apre la corsa di lato.

## Campi e indicatori

### L'elenco

| Elemento | Descrizione |
|---|---|
| **Da fare** | Le corse ancora da fare |
| **Da assegnare** | Quelle senza nessuno che guida |
| **Fatte**, **Annullate** | Le altre |
| **Chi guida?**, **Mezzo?** | Si scelgono dalla riga, senza aprire la corsa. Un taxi o un NCC viene con il suo mezzo |
| **Da incassare** | Quanto devono ancora pagare gli esterni di quella corsa. Gli ospiti hanno il conto della camera |
| *Si possono unire* | Due corse vicine, per lo stesso luogo e nello stesso verso, che stanno in un viaggio solo |

### La corsa

| Elemento | Descrizione |
|---|---|
| **Chi viaggia** | Solo in una corsa nuova: cognome o camera di un ospite, oppure il nome di un esterno |
| **Da dove arriva**, **Dove va** | Il luogo |
| **Giorno**, **Si prende alle**, **Si parte alle** | Quando si incontra il cliente. Scrivi l'ora come vuoi: *9*, *9.30* o *9:30* |
| **Persone** | Quante persone viaggiano |
| **Telefono, per chi guida** | Solo per gli esterni: è scritto sul foglio dell'autista |
| **Volo n.**, **Orario del viaggio** | Il volo, il treno o la nave. L'etichetta cambia con il luogo |
| **Bagagli**, **Seggiolini** | Servono all'autista. I seggiolini non possono essere più di quelli del mezzo |
| **Note per chi guida** | Si leggono sul foglio dell'autista |
| **Note interne** | Restano nel programma: chi guida non le vede |
| **Prezzo a mano €** | Sostituisce il prezzo del listino |
| **Conto dell'ospite** | *Va sul conto*, oppure *È già sul conto: non aggiungerlo* se qualcuno l'ha già addebitato a mano |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova corsa** | Aggiunge una corsa, anche per chi non dorme in hotel |
| **Conferma**, **Salva le modifiche** (++f2++) | Registra |
| **Fatta**, **Non fatta** | Segna la corsa come fatta, o la rimette fra quelle da fare |
| **Unisci** | Mette i clienti delle due corse su una sola. Ognuno tiene il suo prezzo; se i voli sono diversi vanno nelle **Note per chi guida**, con il nome |
| **Foglio** | Il foglio delle corse: si stampa o si manda a chi guida |
| **L'ho avvisato** | Toglie il promemoria quando il vettore sa della modifica |
| **Manda la conferma al cliente** | Prepara il testo in italiano o in inglese |
| **Fai pagare** | Solo per gli esterni: apre scontrino o fattura |
| **Apri il PDF**, **Annulla**, **Elimina** | Nel riquadro del documento di un esterno |
| **Non si è presentato**, **Annulla la corsa** | Chiede se la corsa va pagata lo stesso |
| **Riprendi** | Rimette in vita una corsa annullata. Se l'ospite non aveva l'addebito, chiede se l'importo è già sul conto |

## Come si fa

### Aggiungere il transfer di un ospite

1. Apri la scheda della [prenotazione](prenotazione.md) o dell'[arrivo](arrivo.md), pagina *Generale*.
2. Nel riquadro **Transfer** premi **Arrivo** o **Partenza**: nome, giorno e persone ci sono già.
3. Scegli il luogo e scrivi l'ora.
4. Leggi il prezzo e premi **Conferma**.

Al check-in la corsa passa all'arrivo e l'importo entra nel conto della camera.

### Aggiungere la corsa di un esterno

1. Premi **Nuova corsa** e scegli **Arrivo** o **Partenza**.
2. In **Chi viaggia** scrivi il nome.
3. Scegli il luogo, scrivi l'ora e il telefono per chi guida.
4. Leggi il prezzo e premi **Conferma**.

![Una corsa nuova](../assets/img/front-office/transfer-corse-nuova.png)

### Quando l'importo c'è già in prenotazione

Se nella prenotazione era scritto un importo e la corsa non c'era, il riquadro **Transfer** lo segnala. Organizzando la corsa il prezzo resta quello, e
il programma ti fa scegliere:

- **È già sul conto**, se qualcuno l'ha già addebitato: la corsa si organizza e il conto non cambia;
- **Mettilo sul conto**, se non l'ha fatto nessuno.

Un importo scritto in prenotazione non va mai sul conto da solo.

### Far pagare un esterno

1. Apri la corsa e, se viaggiano in più, scegli il cliente.
2. Premi **Fai pagare**.
3. Lascia **Scontrino**, oppure scegli **Fattura** e indica l'**Intestatario**.
4. Se non paga in contanti scegli il **Pagamento**.
5. Premi **Stampa lo scontrino** o **Emetti la fattura** e conferma.

Ognuno paga il suo, anche se viaggiano insieme. Le fatture emesse da qui si inviano da [Fatture elettroniche attive](../adempimenti/fatture-attive.md).

### Dare il foglio a chi guida

1. Premi **Foglio** e scegli l'autista.
2. Premi **Stampa**, oppure manda il testo dalla chat o dalla posta: il programma lo prepara, lo invii tu.
3. Se è un taxi o un NCC, premi **Sì, mandato**. Se poi la corsa cambia, il programma ti ricorda di avvisarlo.

Sul foglio non ci sono prezzi né costi.

### Quando il soggiorno cambia

| Che cosa fai | Che cosa succede ai transfer |
|---|---|
| Check-in | Passano all'arrivo e gli importi entrano nel conto |
| Cambio di camera | Seguono l'ospite, con gli importi |
| Prenotazione annullata, scaduta o non arrivata | Le sue corse ancora da fare si annullano senza addebito; se le aveva un vettore, il programma ti ricorda di avvisarlo |
| Arrivo eliminato | Tornano alla prenotazione dell'hotel e gli importi escono dal conto |

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il prezzo &lt;caso&gt;* | Il listino non copre quel luogo, quel giorno o quelle persone | Scrivi il **Prezzo a mano €**, o completa i [prezzi](../configurazione/transfer.md) |
| *Scegli se il transfer è già sul conto* | In prenotazione c'era già un importo | Premi **È già sul conto** o **Mettilo sul conto** |
| *In prenotazione ci sono già &lt;importo&gt; per questo transfer: se sono già sul conto scegli «È già sul conto»* | Aggiungi la corsa senza passare dalla prenotazione | Controlla il conto, poi scegli in **Altro**, **Conto dell'ospite** |
| *Scegli l’ospite dall’elenco, oppure di’ che è un esterno* | In hotel c'è qualcuno con quel nome | Sceglilo, o premi **Nessuno di questi: è un esterno** |
| *&lt;Mezzo&gt;: &lt;numero&gt; posti, ne servono &lt;numero&gt;* | Le persone non ci stanno | Cambia mezzo o dividi la corsa |
| *&lt;Nome&gt; ha già una corsa alle &lt;ora&gt; del &lt;data&gt; (&lt;luogo&gt;)* | Il mezzo o l'autista sono in viaggio, contando andata e ritorno | Cambia, oppure conferma se sai che ce la fa |
| *La corsa è alle &lt;ora&gt; del &lt;data&gt;, prima dell'orario del viaggio (&lt;ora&gt;): se si passa la mezzanotte, il giorno giusto è il &lt;data&gt;* | Il volo atterra la sera e la corsa è dopo mezzanotte. Con le partenze il messaggio dice *dopo* | Correggi **Giorno**, oppure conferma |
| *Il transfer di &lt;nome&gt; era già sul conto, &lt;importo&gt;: se non lo deve pagare, toglilo da lì* | Hai annullato una corsa che avevi già addebitato a mano | Togli la riga dal conto, se non va pagata |
| *I viaggi dei clienti sono diversi: li trovi nelle note per chi guida* | Hai unito due corse con voli diversi | Niente: l'autista li legge sul foglio |
| *Una delle due corse è ancora da confermare: confermala, poi uniscile* | Le due corse sono in stati diversi | Conferma la prima, poi unisci |
| *&lt;Mezzo&gt; è fuori servizio il &lt;data&gt;* | È segnato come non utilizzabile | Scegli un altro mezzo |
| *Il &lt;data&gt; è fuori dal soggiorno di &lt;nome&gt;, che va dal &lt;data&gt; al &lt;data&gt;* | L'ospite non è in hotel quel giorno | Correggi il giorno, o conferma |
| *L'addebito viene dal transfer n. &lt;numero&gt;/&lt;anno&gt;: si cambia da lì* | Vuoi cambiare la riga dal conto | Apri la corsa dal pulsante accanto alla riga |
| *&lt;Nome&gt; ha già la &lt;ricevuta o fattura&gt; n. &lt;numero&gt; del &lt;data&gt;: per cambiarlo elimina prima la &lt;ricevuta o fattura&gt;* | Un esterno ha già pagato e cambi chi viaggia, il giorno, il luogo o il prezzo | Elimina il documento, poi correggi. Autista, mezzo e ora si cambiano sempre |
| *&lt;Nome&gt; ha già la &lt;ricevuta o fattura&gt; n. &lt;numero&gt;: questo transfer resta da pagare a parte* | L'ospite aveva già saldato il conto | Fagli un altro documento dal conto |
| *&lt;Nome&gt; ha già questa corsa: avvisalo* | Il vettore ha il foglio di prima | Mandagli il foglio nuovo |
| *&lt;Nome&gt;: la corsa del &lt;data&gt; alle &lt;ora&gt; ha lo sconto di andata e ritorno, controlla il prezzo* | Annulli uno dei due viaggi | Apri l'altra corsa e correggi il prezzo, se non gli spetta più |
| *La corsa è ancora da confermare* | La corsa è solo una richiesta | Aprila e salvala, poi fai pagare |
| *Si uniscono solo corse dello stesso giorno, per lo stesso luogo e nello stesso verso* | Le due corse non vanno insieme | Lasciale separate |
| *I seggiolini non possono essere più delle persone* | Hai scritto un numero troppo alto | Correggi **Seggiolini** o **Persone** |
| *&lt;Nome&gt; ha un transfer prenotato (&lt;corsa&gt;): annullalo prima* | Elimini un soggiorno o una prenotazione che ha ancora una corsa | Annulla la corsa, poi elimina |
| *Quello che hai scritto non è ancora salvato.* | Stai chiudendo una corsa, o la linguetta che la contiene, senza averla salvata | Premi **Lascia** per rinunciare, altrimenti torna e salva |
| *La corsa è stata modificata da un altro utente: riaprila e riscrivi le tue modifiche* | Un collega ha salvato prima di te | Chiudi, riapri e ripeti la modifica |

## Note

- Chi aveva già un prezzo lo tiene, anche se il volo ritarda o il listino cambia. Il prezzo si rifà se cambiano persone, bagagli o luogo.
- Se si annulla l'ultimo cliente, si annulla anche la corsa: mezzo e autista tornano liberi. Se riprendi il cliente, riprende anche la corsa.
- Il programma prepara i messaggi, ma non ne manda nessuno da solo.

## Vedi anche

- [Transfer: luoghi, mezzi e autisti](../configurazione/transfer.md)
- [Riepilogo vettori](transfer-vettori.md)
- [Scheda dell'arrivo](arrivo.md)
