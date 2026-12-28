---
title: Scheda dell'arrivo
description: "Check-in e modifica di un arrivo: camera, persone, schedine P.S., prezzo, conto e addebiti."
percorso: Arrivi ▸ Arrivi ▸ Nuovo
pagina: ArriviEdit.vue
---

# Scheda dell'arrivo

La scheda con cui fai il check-in e con cui segui l'arrivo fino alla partenza: soggiorno, ospiti, schedine per la Questura, prezzo e conto.

!!! info "In sintesi"

    - **Dove si trova:** Arrivi ▸ **Arrivi**, con **Nuovo** o con un doppio clic su un arrivo
    - **Quando si usa:** al check-in e ogni volta che un soggiorno in corso va corretto

---

## A cosa serve

La famiglia Rossi arriva per tre notti nella camera 104. Dalla sua prenotazione apri il check-in: date, camera,
trattamento e persone sono già scritti. Aggiungi i nomi dei familiari, inserisci documento e data di nascita e premi
**Conferma check-in**. La camera risulta occupata, la prenotazione si chiude e la schedina è pronta per la Questura.

Nei giorni dopo, dalla stessa scheda, allunghi il soggiorno, completi una schedina o controlli come si arriva al prezzo.

## Prima di cominciare

- La camera deve esistere: [Camere e tipologie](../configurazione/camere-e-tipologie.md). Per una piazzola vedi [Arrivo in piazzola](arrivo-piazzola.md).
- Servono almeno un trattamento e un listino: [Trattamenti](../configurazione/trattamenti.md), [Listini](../configurazione/listini-nuovi.md).
- Per le schedine servono comuni e stati: [Comuni](../configurazione/comuni.md), [Nazionalità](../configurazione/nazionalita.md).

## La schermata

![Scheda dell'arrivo](../assets/img/front-office/arrivo.png)

In alto ci sono il titolo (**Nuovo arrivo** oppure **Arrivo &lt;numero&gt;/&lt;anno&gt;**), lo stato e i comandi. A destra un riquadro
riassume ospite e soggiorno, mostra i totali e contiene l'elenco delle pagine e le stampe.

### Generale

Contiene il soggiorno, i dati dell'arrivo, la camera con il trattamento, l'intestatario e il numero delle persone.

### Ospiti e schedine

A sinistra l'elenco degli occupanti, ciascuno con lo stato **Completa** o **Incompleta** e l'indicazione di cosa manca;
a destra la schedina P.S. della persona scelta. Il numero accanto al nome della pagina dice quante schedine sono incomplete.

### Prezzo e supplementi

Contiene listino, sconti, agenzia, gruppo, caparra e supplementi. Il riquadro *Come si arriva al prezzo* mostra il
prezzo notte per notte quando l'arrivo segue un listino nuovo.

### Conto e documenti

Il conto diviso per ospite, gli importi manuali e i documenti già emessi.

### Addebiti e telefono

Le voci addebitate al soggiorno e le telefonate fatte dalla camera.

### Note

Le note dell'arrivo. Se l'arrivo nasce da una prenotazione e non scrivi niente, prende le note della prenotazione.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Check-in da confermare**, **In casa**, **Partito** | stato dell'arrivo |
| **Quota cliente**, **Quota agenzia**, **Totale**, **Caparra**, **Saldo** | i totali del conto, nel riquadro a destra |
| **Arrivo**, **Notti**, **Partenza** | cambiando le notti si sposta la partenza, cambiando la partenza si ricalcolano le notti |
| **Inizio con** | il primo pasto del soggiorno: Niente, Colazione, Pranzo, Cena |
| **Check-in il**, **Alle**, **Check-out il**, **Alle** | giorno e ora di entrata e di uscita |
| **Parte tramite** | il mezzo di trasporto; serve per le statistiche ISTAT |
| **Camera**, **Tipologia**, **Trattamento**, **Disposizione** | se la tipologia è diversa da quella della camera, il salvataggio avvisa ma non si ferma |
| **Ospite** | la persona a cui è intestato l'arrivo |
| **Telefono**, **Email** | i recapiti dell'ospite, in sola lettura |
| **Adulti**, **Ragazzi**, **Bambini**, **Infant** | le persone della camera; ne serve almeno una |
| **Tipo di alloggiato** | Ospite singolo, Capofamiglia, Familiare, Capogruppo, Membro gruppo |
| **Documento**, **Numero** | obbligatori per l'intestatario; per i familiari il documento non serve |
| **Escludi dall'invio** | la schedina non entra nel file per Alloggiati Web né nella chiusura del giorno |
| **Listino**, **Stagionalità**, **Calcola come tipologia** | da dove viene il prezzo |
| **Sconto**, **% sconto**, **Sconto in valore** | gli sconti sul soggiorno |
| **Agenzia**, **Convenzione**, **Gruppo** | chi paga e a quali condizioni |
| **Caparra**, **Ricevuta della caparra** | l'acconto già versato |
| **1° supplemento** … **8° supplemento** | i supplementi applicati |
| **Conto manuale** | con la spunta valgono le quote scritte a mano; senza, vengono dal conto per ospite |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Conferma check-in** (++f2++) | registra il nuovo arrivo |
| **Salva** (++f2++) | salva le modifiche a un arrivo già registrato |
| **Elenco** | torna all'elenco degli arrivi |
| **Prenotazione** | apre la prenotazione da cui nasce l'arrivo |
| **Addebito** | apre gli addebiti e l'inserimento in [Conto e partenza](conto-e-partenza.md) |
| **Altri** (++f7++) | apre il menu con gli altri comandi |
| **Altri ▸ Altri clienti in camera** | va alla pagina *Ospiti e schedine* |
| **Altri ▸ Ricalcola il prezzo** | mostra il prezzo col listino di oggi e, se confermi, lo applica |
| **Altri ▸ Veicoli** | registra le auto degli ospiti |
| **Altri ▸ Movimento di cassa** | registra un incasso o un'uscita |
| **Altri ▸ Storico modifiche** | mostra chi ha cambiato l'arrivo, quando, e com'era prima |
| **Altri ▸ Elimina l'arrivo** | elimina l'arrivo con i suoi ospiti, dopo conferma: vedi le Note |
| **Aggiungi** (Ospiti e schedine) | aggiunge un occupante |
| **Ricevuta fiscale**, **Fattura**, **Ricevuta CNP** | aprono [Conto e partenza](conto-e-partenza.md) sulla camera |
| **Aggiungi addebito**, **Stampa addebiti**, **Riepilogo** | inserimento e stampe delle voci addebitate |
| **Schedine P.S.**, **Addebiti**, **Riepilogo addebiti** | le stampe, nel riquadro a destra |

## Come si fa

### Fare il check-in di una prenotazione

1. Apri [Arrivi da prenotazione](arrivi-da-prenotazione.md) e premi **Check-in** sulla riga dell'ospite.
2. Nella pagina *Generale* controlla camera, date e persone.
3. Apri *Ospiti e schedine* e completa la schedina dell'intestatario.
4. Premi **Aggiungi** per ogni altra persona e compila i suoi dati.
5. Premi **Conferma check-in**.
6. Compare *Check-in registrato: arrivo n. &lt;numero&gt;/&lt;anno&gt;* e lo stato diventa **In casa**.

### Fare il check-in senza prenotazione

1. Da [Arrivi](arrivi.md) premi **Nuovo**.
2. Indica arrivo e partenza, camera, trattamento e persone.
3. Scegli l'**Ospite**. Se è la prima volta che viene, scrivi cognome e nome nella pagina *Ospiti e schedine*: viene aggiunto all'archivio.
4. Completa le schedine.
5. Premi **Conferma check-in**: la camera risulta occupata.

Se le persone sono più dei nomi scritti, il programma lo dice prima di registrare. **Completa i dati** prepara un posto per ognuna e
apre la prima da compilare; con **Conferma** l'arrivo si registra subito e i nomi li scrivi dopo.

Nel campo **Camera** puoi scrivere *2*, oppure la sigla o il nome: *b 2*, *b2*, *bungalow 2*. Se una camera e un alloggio del villaggio
hanno lo stesso numero, *2* da solo prende la camera dell'hotel. Se quello che scrivi indica due alloggi, per esempio *PA2* quando
ci sono *Palazzina 2* e la piazzola *A2*, l'elenco resta aperto con tutti e due e scegli tu; se esci senza scegliere il campo
resta vuoto e un avviso ti dice come scrivere.

### Completare una schedina

1. Apri la pagina *Ospiti e schedine*.
2. Clicca sull'occupante segnato **Incompleta**: sotto il nome leggi cosa manca.
3. Compila il dato. Scelto il comune, la provincia si compila da sola.
4. Premi **Salva**.
5. Compare *Schedina P.S. salvata* e l'occupante risulta **Completa**.

Se non hai ancora tutti i dati, premi lo stesso **Salva** e poi **Conferma**: quello che hai scritto resta, per tutti gli occupanti, e la
schedina si registra quando la completi. Serve almeno il cognome.

L'invio automatico alla Questura aspetta che la famiglia sia completa: finché a uno manca il nome o un dato, non parte nessuno. Le schedine
che aspettano si vedono in [Invii ai portali](../adempimenti/invii-ai-portali.md) e in [Questura e ISTAT](../adempimenti/questura-e-istat.md).

!!! warning "Se la mandi a mano prima"

    Parte chi è completo. Chi aggiungi dopo va inserito a mano sul portale della Questura.

Puoi completare una schedina anche dopo la chiusura del giorno. Si può inviare, ma quell'ospite resta fuori dal registro P.S. e dai
conteggi ISTAT finché non elimini la chiusura e la rifai. Finché è fuori dal registro puoi ancora correggerla.

### Correggere il nome di un ospite, o cambiare persona

Sotto il cognome leggi il numero dell'ospite in archivio: quello che cambi nella schedina cambia la sua anagrafica. Se cambi il nome,
al **Salva** il programma chiede:

- **Correggi l'anagrafica**: è la stessa persona, scritta male;
- **È un'altra persona**: l'ospite in archivio resta com'è. Il nome che hai scritto diventa un ospite nuovo: completa i suoi dati e premi
  ancora **Salva**. Se era il primo della camera, l'arrivo passa a lui.

Per scrivere chi arriva insieme all'ospite scelto usa **Aggiungi**: il primo posto è già dell'ospite.

### Cambiare il prezzo di una notte

1. Apri *Prezzo e supplementi*.
2. Nel riquadro *Come si arriva al prezzo* clicca sull'importo della notte.
3. Scrivi il nuovo prezzo e premi ++enter++. La notte porta la scritta *scritto a mano*; con la freccia accanto rimetti il prezzo del listino.
4. Premi **Salva**: il nuovo totale compare nel riquadro a destra.

### Ricalcolare il prezzo col listino di oggi

1. Salva le eventuali modifiche.
2. Premi **Ricalcola il prezzo**.
3. Confronta il totale attuale con quello nuovo, notte per notte. Le notti scritte a mano restano come sono.
4. Premi **Usa &lt;importo&gt;**: compare *Prezzo ricalcolato*.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegli l'ospite che arriva.* | manca l'intestatario | scegli l'ospite, o scrivi il primo occupante |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | il testo scritto non corrisponde a niente in archivio. Non è stato salvato niente | scegli con ++f4++, o svuota il campo |
| *Questa camera non ha ancora un nome: scegli l'ospite che arriva.* | la prenotazione di gruppo non ha il nome di chi occupa la camera | scegli l'ospite |
| *Manca &lt;cosa&gt; di &lt;nome&gt;* | una schedina è incompleta | premi **Completa i dati**; con **Conferma** si salva tutto quello che hai scritto, ma la sua schedina non si può inviare. Se manca la data di nascita di un bambino, il messaggio dice che l'imposta di soggiorno è contata per intero |
| *&lt;nome&gt; è diventato &lt;nome&gt;* | hai cambiato il nome di un ospite che è in archivio | vedi *Correggere il nome di un ospite, o cambiare persona* |
| *&lt;nome&gt; è un ospite nuovo: completa i suoi dati e premi di nuovo Salva. &lt;nome&gt; resta com'è in archivio.* | hai risposto **È un'altra persona** | completa i dati e premi **Salva** |
| *In archivio il nome è un altro* | intanto l'ospite è stato cambiato in archivio, o la schedina aveva un nome diverso | **Correggi l'anagrafica** se è la stessa persona; altrimenti **Indietro** |
| *Una persona è ancora senza nome* / *&lt;n&gt; persone sono ancora senza nome* | hai scritto meno nomi delle persone dell'arrivo | premi **Completa i dati**; con **Conferma** l'arrivo si registra lo stesso e i nomi li scrivi dopo |
| *Scrivi il cognome: senza, gli altri dati non si possono salvare.* | un occupante ha dei dati ma non il cognome | scrivi il cognome |
| *Gli occupanti sono &lt;n&gt; ma le persone dell'arrivo &lt;n&gt;: &lt;nomi&gt; non verrebbe registrato. Correggi adulti, ragazzi, bambini o infant.* | hai scritto più occupanti delle persone indicate | correggi il numero delle persone |
| *Dati degli ospiti salvati. Schedina P.S. da completare: &lt;motivo&gt;* | quello che hai scritto è salvato, ma alla schedina manca un dato | completa il dato indicato e premi **Salva** |
| *Schedina P.S. da completare: &lt;motivo&gt;* | l'arrivo è registrato, i dati degli ospiti no: un dato è sbagliato o il servizio non ha risposto. Quello che hai scritto resta a video | segui il messaggio e premi di nuovo **Salva** |
| *&lt;nome&gt; non è ancora nella schedina di &lt;nome&gt;: l'invio automatico la aspetta intera. Se la mandi a mano prima, sul portale della Questura va aggiunto a mano chi manca* | a un familiare manca un dato | completalo e premi **Salva** |
| *&lt;nome&gt; è già sul portale della Questura: toglilo a mano. &lt;nome&gt; va inviato* | hai messo un'altra persona al posto di un ospite già inviato | togli la prima dal portale; per la seconda vedi [Invii ai portali](../adempimenti/invii-ai-portali.md) |
| *&lt;nome&gt; era già sul portale della Questura: guarda se c'è ancora, poi negli invii del &lt;data&gt; premi «Sul portale c'è» o «Sul portale non c'è»* | hai rimesso un ospite già inviato, dopo averlo sostituito o spostato | la schedina aspetta la tua risposta: vedi [Invii ai portali](../adempimenti/invii-ai-portali.md) |
| *La schedina di &lt;nome&gt; è già sul portale della Questura con l'arrivo del &lt;data&gt;: correggi la data a mano sul portale* | hai cambiato la data d'arrivo dopo l'invio | correggila sul portale: da qui la schedina non riparte |
| *&lt;nome&gt; è già nel registro P.S. di un giorno chiuso: per cambiare la persona elimina prima quella chiusura* | hai messo un'altra persona al posto di un ospite già registrato | elimina la chiusura da [Questura e ISTAT](../adempimenti/questura-e-istat.md), cambia la persona e rifalla |
| *Finché manca, non parte nemmeno la schedina di chi è con &lt;nome&gt;: in Questura il capofamiglia va per primo* | manca un dato al capofamiglia | completa prima lui |
| *«Escludi dall'invio» non si è potuto salvare: segnalo di nuovo quando completi la schedina.* | la schedina non c'è ancora | completa la schedina e rimetti la spunta |
| *Questo arrivo intanto è cambiato in archivio. Quello che hai scritto è ancora qui: per vedere i dati nuovi chiudi la scheda e riaprila.* | un'altra postazione ha salvato l'arrivo mentre avevi modifiche in sospeso | annota le tue modifiche, riapri la scheda e ripetile |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt; in camera &lt;numero&gt;: l'ospite n. &lt;n&gt; non ha ancora un nome e l'imposta di soggiorno gli è contata per intero. Scrivi nome e data di nascita nella sua schedina, dalla scheda dell'arrivo* | manca il nome di una persona: senza la data di nascita il programma non sa se è un bambino | completa la sua schedina, prima di chiudere il giorno |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt; in camera &lt;numero&gt;: &lt;nome&gt; non ha la data di nascita e l'imposta di soggiorno gli è contata per intero, anche se è un bambino. Scrivila nella sua schedina, dalla scheda dell'arrivo* | è registrato come ragazzo, bambino o infant, ma senza la data il programma non sa se è esente | scrivi la data, prima di fare il documento e di chiudere il giorno |
| *Forzare l'inserimento in camera?* | la tipologia è al completo per almeno una notte | **Sì, procedi** registra in overbooking; altrimenti cambia camera |
| *La camera &lt;numero&gt; è occupata la notte del &lt;data&gt; (&lt;movimento&gt;)* | un altro arrivo o una prenotazione occupa la camera | cambia camera o date |
| *Nessun alloggio ha il numero &lt;numero&gt;.* | il numero scritto in **Camera** non esiste | controllalo, o scegli dall'elenco |
| *«PA2» può essere Palazzina 2 o Piazzola A2: scrivi «PA 2» o «P A2».* | Quello che hai scritto indica più di un alloggio | Scrivilo con lo spazio, come dice il messaggio |
| *L'arrivo non ha schedine registrate* | hai chiesto la stampa **Schedine P.S.** prima di registrarle | completa le schedine, premi **Salva** e ristampa |
| *Non riesco a leggere le camere: il numero &lt;numero&gt; non vale. Riprova.* | il servizio non ha risposto e il campo è rimasto vuoto | controlla la rete e riscrivi il numero |
| *La camera &lt;numero&gt; non è più in uso: scegline un'altra* | la camera è stata tolta dall'uso | scegli un'altra camera |
| *La piazzola &lt;numero&gt; è del campeggio: registra l'arrivo da Arrivi, con «Nuovo in piazzola»* | hai scelto una piazzola | vedi [Arrivo in piazzola](arrivo-piazzola.md) |
| *Il &lt;data&gt; è già chiuso (ultima chiusura giornaliera del &lt;data&gt;): l'arrivo non si può registrare* | la data di arrivo è in un giorno chiuso | controlla la data; se il giorno chiuso è l'ultimo, puoi eliminare la chiusura da [Questura e ISTAT](../adempimenti/questura-e-istat.md) |
| *Il &lt;data&gt; è già chiuso (ultima chiusura giornaliera del &lt;data&gt;): la schedina non si può più modificare* | la schedina è di un giorno chiuso | come sopra |
| *Il &lt;data&gt; è già chiuso: registro P.S. e conteggi ISTAT restano com'erano. Per comprendere &lt;nomi&gt; elimina le chiusure da quel giorno in poi e rifalle* | hai completato la schedina dopo la chiusura del giorno di arrivo | la schedina si può inviare; per il registro elimina la chiusura da [Questura e ISTAT](../adempimenti/questura-e-istat.md) e rifalla |
| *La schedina di &lt;nomi&gt; è nel registro di un giorno chiuso e resta com'era* | hai completato una persona, le altre erano già nel registro | per cambiare anche loro elimina prima la chiusura |
| *L'ospite dell'arrivo è già nel registro P.S. di un giorno chiuso: per cambiare la persona elimina prima quella chiusura* | hai messo un'altra persona al posto dell'ospite | come sopra |
| *La prenotazione n. &lt;n&gt;/&lt;anno&gt; è &lt;stato&gt;: non si può fare il check-in.* | la prenotazione non è più attiva | controlla la [prenotazione](prenotazioni.md) |
| *La prenotazione n. &lt;n&gt;/&lt;anno&gt; è già diventata l'arrivo n. &lt;n&gt;/&lt;anno&gt;* | il check-in è già stato fatto | apri l'arrivo indicato |
| *Manca il prezzo di una notte* / *Manca il prezzo di &lt;n&gt; notti* | il listino non copre tutto il soggiorno | scrivi il prezzo della camera per quelle notti e premi **Continua** |
| *Scrivi il prezzo di ogni notte: a zero non si può registrare.* | un prezzo è rimasto vuoto | scrivi un importo maggiore di zero |
| *Il check-in non può essere prima dell'arrivo del &lt;data&gt;* | date non coerenti | correggi il giorno del check-in |
| *Il check-out non può essere dopo la partenza del &lt;data&gt;* | date non coerenti | correggi il check-out o la partenza |
| *L'ospite &lt;codice&gt; (&lt;nome&gt;) è già in questo arrivo* | la stessa persona è stata aggiunta due volte | scegli un'altra persona |
| *L'arrivo n. &lt;numero&gt;/&lt;anno&gt; è già chiuso o inviato e le camere &lt;camera&gt; e &lt;camera&gt; hanno un CIN diverso: usa il Trasferimento ospiti* | stai spostando l'arrivo in una camera di un'altra struttura | usa [Trasferimento ospiti](trasferimento-ospiti.md) |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è stato modificato da &lt;utente&gt; dopo che l'hai aperto: ricaricalo* | un'altra postazione ha salvato prima di te | riapri la scheda e ripeti la modifica |
| *Il listino &lt;codice&gt; &lt;stagione&gt; è tornato in preparazione, ma questo soggiorno lo usava già: il prezzo è calcolato da lì, controllalo* | il listino con cui era stato fatto il prezzo è di nuovo in preparazione | controlla il prezzo, oppure riattiva il listino da [Listini nuovi](../configurazione/listini-nuovi.md) |
| *Salva prima le modifiche all'arrivo.* | hai chiesto il ricalcolo con modifiche in sospeso | premi **Salva** e riprova |
| *Il prezzo è già quello del listino di oggi.* | non c'è nulla da ricalcolare | nessuna azione |
| *L'arrivo ha il conto manuale: per usare il listino togli prima «Conto manuale»* | le quote sono scritte a mano | togli la spunta **Conto manuale** e salva |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è in un giorno già chiuso: non si può più eliminare* | la chiusura del giorno è già stata fatta | se il giorno chiuso è l'ultimo, puoi eliminare la chiusura da [Questura e ISTAT](../adempimenti/questura-e-istat.md) |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è già stato inviato ai portali: non si può più eliminare* | le schedine sono già partite | lascialo e registra la partenza |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; fa parte di un cambio di camera: non si può eliminare da solo* | il soggiorno continua in un'altra camera | lascialo in archivio |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; ha già un documento emesso: elimina prima il documento* | c'è una fattura o uno scontrino | annulla ed elimina prima il documento |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; ha degli incassi in cassa: elimina prima i movimenti di cassa* | è stato incassato qualcosa | elimina prima i movimenti da [Gestione cassa](../adempimenti/gestione-cassa.md) |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; ha degli addebiti scritti a mano: toglili prima dal conto* | nel conto ci sono extra inseriti a mano | toglili da [Conto e partenza](conto-e-partenza.md) |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è in una schedina con altri arrivi: non si può eliminare da solo* | la schedina è di un gruppo o di una famiglia in più camere | lascialo in archivio |

## Note

- L'arrivo si registra anche quando la schedina non è completa o manca un nome: controlla sempre lo stato degli occupanti prima della chiusura del giorno.
- Dopo il check-in la prenotazione risulta chiusa e le sue notti passano all'arrivo.
- Ombrelloni, campi e sale dell'ospite sono in **Risorse prenotate**, nella pagina *Generale*: ecco [che cosa succede quando il soggiorno cambia](risorse-prenotazioni.md#quando-il-soggiorno-cambia).
- Cambiando date, agenzia, trattamento, listino o sconto, la modifica passa agli ospiti che avevano lo stesso valore; chi ne aveva uno diverso lo mantiene.
- Se cambi solo le date, le notti già pattuite e i supplementi restano al prezzo di allora, anche se intanto è cambiato: i supplementi seguono il nuovo numero di notti.
- Eliminando un arrivo si tolgono anche i suoi ospiti, le schedine non ancora inviate, i veicoli e gli addebiti automatici. Non si può annullare. La prenotazione da cui è nato torna fra quelle in attesa di arrivo, con la sua camera e il suo prezzo; se intanto la camera è stata data ad altri torna senza camera. Se non c'è più posto, è annullata o ha un altro arrivo, resta chiusa. Un avviso lo dice.
- La scheda non ha un comando per togliere un solo ospite: prima di confermare un check-in controlla bene camera e persone.
- Nell'elenco dei documenti emessi la data non è riportata: la trovi in [Riepilogo fatture e ricevute](../adempimenti/riepilogo.md).
- Non sono ancora disponibili **Leggi documento** e il codice QR per CheckinFacile.
- In un arrivo nuovo senza prenotazione il listino e la convenzione dell'agenzia entrano da soli, se non li hai già scelti tu.

## Vedi anche

- [Arrivi da prenotazione](arrivi-da-prenotazione.md)
- [Conto e partenza](conto-e-partenza.md)
- [Questura e ISTAT](../adempimenti/questura-e-istat.md)
- [Sostituzione camera](sostituzione-camera.md)
- [Ospiti](../configurazione/ospiti.md)
