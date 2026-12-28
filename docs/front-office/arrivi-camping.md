---
title: Arrivi camping
description: "Gli arrivi in piazzola: elenco, scheda con attrezzatura, veicoli ed energia, dettaglio degli importi."
percorso: Camping ▸ Arrivi camping
pagina: ArriviView.vue
---

# Arrivi camping

L'elenco degli arrivi in piazzola e la scheda con cui li registri e li modifichi.

!!! info "In sintesi"

    - **Dove si trova:** Camping ▸ **Arrivi camping**
    - **Quando si usa:** per seguire e chiudere gli arrivi registrati col vecchio camping di HotWin

---

!!! note "Quando si vede"

    La voce compare solo se ci sono ancora arrivi del vecchio camping di HotWin da chiudere: senza check-out, oppure
    partiti da meno di 30 giorni. Gli arrivi nuovi si registrano con [Arrivo in piazzola](arrivo-piazzola.md).

## A cosa serve

Hai cominciato a usare le piazzole nuove, ma tre ospiti erano già arrivati col vecchio camping. Qui li trovi: aggiorni veicoli,
energia e date, completi le schedine e li fai partire. Il loro conto resta quello del vecchio listino.

## Prima di cominciare

- Le piazzole devono esistere, nel settore campeggio: [Camere e tipologie](../configurazione/camere-e-tipologie.md).
- Serve almeno un trattamento per il campeggio: [Trattamenti camping](../configurazione/trattamenti-camping.md).
- I prezzi di questi arrivi vengono dal [Listino camping](../configurazione/listino-camping.md) di HotWin.
- Il cliente deve essere già in archivio: [Ospiti](../configurazione/ospiti.md).

## La schermata

![Arrivi camping](../assets/img/front-office/arrivi-camping.png)

L'elenco è come quello di [Arrivi](arrivi.md), ma con le sole piazzole, vecchie e nuove, dagli ultimi 30 giorni a domani. La piazzola 2 si legge *P 2* e si cerca
scrivendo *p 2*, *p2* o *piazzola 2*. Un doppio clic apre la scheda.

### La scheda dell'arrivo camping

In alto il titolo (**Arrivo camping &lt;numero&gt;/&lt;anno&gt;**), lo stato **In piazzola** o
**Partito** e i comandi. A destra i totali, le pagine e le stampe. Le pagine sono:

- **Generale**: soggiorno, piazzola e trattamento, ospiti con lo stato della schedina, condizioni.
- **Schedine P.S.**: gli ospiti in piazzola e, per quello scelto, i dati per la Questura. Il numero accanto dice quante schedine sono incomplete.
- **Attrezzatura e mezzi**: alloggio, mezzi e servizi con il prezzo al giorno, i veicoli con la targa, l'energia.
- **Dettaglio importi**: come si forma il totale, voce per voce.
- **Addebiti**: le voci addebitate.
- **Note**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Piazzola**, **Ospite**, **Arrivo**, **Partenza**, **Notti**, **Persone**, **Stato** | le colonne principali dell'elenco |
| **Persone**, **Attrezzatura e mezzi**, **Totale**, **Caparra**, **Saldo** | i totali della scheda |
| **Cliente** | l'intestatario; si sceglie solo alla registrazione |
| **Caratteristica** | la caratteristica della piazzola |
| **La partenza segue le chiusure** | la partenza è mobile: slitta in avanti con la chiusura del giorno o con [Aggiorna partenze](aggiorna-partenze.md). Dopo il check-out non slitta più |
| **Completa** / **Incompleta** | stato della schedina di ogni ospite; se è incompleta, accanto al nome c'è il primo dato che manca |
| **Agenzia che paga**, **Convenzione**, **Sconto**, **% Sconto**, **Caparra** | le condizioni del soggiorno |
| **Alloggio**, **Mezzi**, **Servizi** | quantità e prezzo al giorno; le quantità vengono dal trattamento degli ospiti e dai veicoli e periodi di energia registrati |
| **Giorni pagati**, **Al giorno**, **Importo** | il dettaglio di ogni voce del conto |

Nel dialogo dei veicoli e dell'energia:

| Elemento | Descrizione |
|---|---|
| **Cliente** | l'ospite a cui si addebita |
| **Tipo veicolo** | AUTO, MOTO, CAMPER, CARRELLO, BUS |
| **Targa**, **Nazionalità**, **Marca e modello** | i dati del veicolo |
| **Inizio**, **Giorni**, **Fine** | il periodo da addebitare, dentro quello dell'arrivo |
| **La fine segue la partenza mobile dell'arrivo** | se la partenza slitta, slitta anche la fine |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | rilegge l'elenco |
| **Nuovo** | registra un [arrivo in piazzola](arrivo-piazzola.md), con il listino nuovo |
| **Modifica** | apre l'arrivo scelto |
| **Salva** (++f2++) | registra l'arrivo o le modifiche |
| **Elenco** | torna all'elenco |
| **Trova targa** | cerca un veicolo per targa, anche in parte: apre [Trova veicoli](trova-veicoli.md) |
| **Conto e partenza** | apre il conto di questo arrivo in [Conto e partenza](conto-e-partenza.md) |
| Un clic su un ospite | apre la sua schedina nella pagina **Schedine P.S.** |
| **Aggiungi veicolo**, **Aggiungi energia** | aprono il dialogo per registrare veicoli e periodi di energia |
| **Periodo** | modifica il periodo di energia |
| **Nuovo addebito** | apre l'inserimento in [Conto e partenza](conto-e-partenza.md) |
| **Altri ▸ Sostituzione piazzola** (++f7++) | apre [Sostituzione piazzola](sostituzione-piazzola.md) già compilata |
| **Altri ▸ Elimina l'arrivo** | elimina l'arrivo con i suoi ospiti, dopo conferma: vedi le Note |
| **Schedine P.S.**, **Veicoli**, **Energia**, **Addebiti** | le stampe, nel riquadro a destra |

## Come si fa

### Registrare un veicolo

1. Con l'arrivo già salvato, apri *Attrezzatura e mezzi* e premi **Aggiungi veicolo**.
2. Scegli il **Cliente** e il **Tipo veicolo**.
3. Scrivi la **Targa** e controlla il periodo.
4. Premi **Salva**: compare *Veicolo salvato* e la scheda resta aperta per inserirne un altro.
5. Premi **Chiudi**: il veicolo è nella pagina con la sua targa.

### Registrare l'energia elettrica

1. Con l'arrivo già salvato, apri *Attrezzatura e mezzi* e premi **Aggiungi energia**.
2. Scegli il **Cliente** e il periodo.
3. Premi **Salva**: compare *Periodo di energia salvato*.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun arrivo in piazzola negli ultimi 30 giorni: usa Nuovo per registrarne uno.* | l'elenco è vuoto | premi **Nuovo** |
| *Mancano: &lt;campi&gt;.* | non hai compilato i campi obbligatori | compila i campi indicati |
| *Elenco non aggiornato: &lt;motivo&gt;* | la rilettura non è riuscita: vedi le righe di prima | premi **Aggiorna** accanto al messaggio |
| *L'arrivo non ha schedine registrate* | hai chiesto la stampa **Schedine P.S.** prima di registrarle | completa le schedine, premi **Salva** e ristampa |
| *Il soggiorno deve durare almeno una notte* | arrivo e partenza sono nello stesso giorno | sposta la partenza |
| *La piazzola &lt;numero&gt; è occupata la notte del &lt;data&gt; (&lt;movimento&gt;)* | la piazzola non è libera | cambia piazzola o date |
| *La camera &lt;numero&gt; non è una piazzola del campeggio* | hai scelto una camera | scegli una piazzola |
| *Nessuna piazzola ha il numero &lt;numero&gt;.* | il numero scritto non esiste nel campeggio | controllalo, o scegli dall'elenco |
| *Non riesco a leggere le piazzole: il numero &lt;numero&gt; non vale. Riprova.* | il servizio non ha risposto e il campo è rimasto vuoto | controlla la rete e riscrivi il numero |
| *Forzare l'inserimento in piazzola?* | la tipologia è al completo per almeno una notte | **Sì, procedi** registra in overbooking; altrimenti cambia piazzola |
| *Per la data di arrivo del &lt;data&gt; è già stata eseguita la chiusura* | il giorno di arrivo è chiuso | controlla la data |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è stato modificato da &lt;utente&gt; dopo che l'hai aperto: ricaricalo* | un'altra postazione ha salvato prima di te | riapri la scheda e ripeti la modifica |
| *Salva prima l'arrivo.* | il comando richiede un arrivo registrato | premi **Salva** e riprova |
| *Il listino camping non ha prezzi per il &lt;data&gt;.* | manca la fascia di prezzo per quella data | completa il [Listino camping](../configurazione/listino-camping.md) |
| *Gli importi sono una stima: quelli esatti li calcola il conto.* | il conto non è ancora stato calcolato | apri **Conto e partenza** |
| *Il periodo deve stare dentro l'arrivo, dal &lt;data&gt; al &lt;data&gt;* | il veicolo o l'energia escono dal soggiorno | correggi le date |
| *L'arrivo non ha clienti: inserisci prima gli ospiti.* | non c'è un ospite a cui addebitare | controlla gli ospiti dell'arrivo |
| *Il veicolo è stato modificato da un'altra postazione: ricarica* | un'altra persona ha cambiato il veicolo | chiudi il dialogo e riaprilo |
| *Scegli il trattamento: in piazzola vale un tipo di soggiorno, non quello della prenotazione.* | il check-in viene da una prenotazione con un trattamento d'albergo | scegli il **Trattamento** |
| *Questa piazzola non ha ancora un nome: scegli il cliente che arriva.* | la prenotazione comprende più camere e questa non ha il nome dell'ospite | scegli il **Cliente** |
| *Dati degli ospiti salvati. Schedina P.S. da completare: &lt;motivo&gt;* | quello che hai scritto è salvato, ma alla schedina manca un dato | completa il dato indicato e premi **Salva** |
| *Schedina P.S. da completare: &lt;motivo&gt;* | l'arrivo è salvato, i dati degli ospiti no; quello che hai scritto resta a video | segui il messaggio e premi di nuovo **Salva** |
| *Arrivo non trovato.* | l'arrivo è stato eliminato | torna all'elenco |
| *Prenotazione n. &lt;n&gt; non trovata.* | la prenotazione è stata eliminata | torna all'elenco |
| *Non è stato possibile leggere l'arrivo dal servizio.* | il servizio non risponde | controlla la rete e riapri la scheda |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è in un giorno già chiuso: non si può più eliminare* | la chiusura del giorno è già stata fatta | se il giorno chiuso è l'ultimo, puoi eliminare la chiusura da [Questura e ISTAT](../adempimenti/questura-e-istat.md) |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è già stato inviato ai portali: non si può più eliminare* | le schedine sono già partite | lascialo e registra la partenza |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; fa parte di un cambio di camera: non si può eliminare da solo* | il soggiorno continua in un'altra camera | lascialo in archivio |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; ha già un documento emesso: elimina prima il documento* | c'è una fattura o uno scontrino | annulla ed elimina prima il documento |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; ha degli incassi in cassa: elimina prima i movimenti di cassa* | è stato incassato qualcosa | elimina prima i movimenti da [Gestione cassa](../adempimenti/gestione-cassa.md) |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; ha degli addebiti scritti a mano: toglili prima dal conto* | nel conto ci sono extra inseriti a mano | toglili da [Conto e partenza](conto-e-partenza.md) |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; è in una schedina con altri arrivi: non si può eliminare da solo* | la schedina è di un gruppo o di una famiglia in più camere | lascialo in archivio |

## Note

- I numeri accanto all'attrezzatura si leggono soltanto: li ricava il programma. Per modificarli registra il veicolo o l'energia, o cambia il trattamento.
- Il camper si paga come attrezzatura, gli altri veicoli a giorni secondo il listino camping. L'energia si addebita se il trattamento la prevede.
- Spostando la partenza, veicoli ed energia restano dentro il periodo dell'arrivo; seguono la nuova partenza solo se la loro fine è mobile.
- Eliminando un arrivo si tolgono anche i suoi ospiti, le schedine non ancora inviate, i veicoli, l'energia e gli addebiti automatici. Non si può annullare. La prenotazione da cui è nato torna fra quelle in attesa di arrivo, con la sua camera e il suo prezzo; se intanto la camera è stata data ad altri torna senza camera. Se non c'è più posto, è annullata o ha un altro arrivo, resta chiusa. Un avviso lo dice.
- La scheda non ha un comando per togliere un solo ospite: controlla le persone prima di salvare.
- La prenotazione collegata si vede ma non si può indicare a mano.
- Chi tiene la piazzola per la stagione non si registra qui: vedi [Contratti stagionali](contratti-stagionali.md).
- La schedina è una per tutta la piazzola. Chi non ha tutti i dati resta fuori finché non lo completi, e non entra nella chiusura del giorno; se manca un dato al primo ospite, la schedina non si registra per nessuno. Quello che hai scritto è comunque salvato.
- Se cambi il nome di un ospite, il programma chiede se correggi la sua anagrafica o se è un'altra persona: vedi la [scheda dell'arrivo](arrivo.md).
- Non sono ancora disponibili **Aggiungi ospite**, **Leggi documento** e **Inserimento altri arrivi**.

## Vedi anche

- [Sostituzione piazzola](sostituzione-piazzola.md)
- [Aggiorna partenze](aggiorna-partenze.md)
- [Trova veicoli](trova-veicoli.md)
- [Conto e partenza](conto-e-partenza.md)
- [Listino camping](../configurazione/listino-camping.md)
