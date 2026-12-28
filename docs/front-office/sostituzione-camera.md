---
title: Sostituzione camera
description: "Scambia per intero i soggiorni di due camere, o sposta un soggiorno in una camera libera."
percorso: Ricevimento ▸ Sostituzione camera
pagina: CambioCamera.vue
---

# Sostituzione camera

Scambia due camere: chi occupa la prima passa nella seconda e viceversa. Se una delle due è libera, il soggiorno si sposta e basta.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Sostituzione camera**
    - **Quando si usa:** quando un soggiorno va cambiato di camera per intero, dall'arrivo alla partenza

---

## A cosa serve

La prenotazione Moretti ha la camera 208 e la prenotazione Rossi la 210, ma Moretti chiede il balcone, che c'è solo nella 210. Scegli le due camere e premi **Sostituisci**: i due soggiorni si scambiano in un solo passaggio, senza cercare una camera d'appoggio.

Se invece l'ospite ha già dormito nella camera e cambia solo da oggi in poi, usa [Trasferimento ospiti](trasferimento-ospiti.md).

## Prima di cominciare

- Almeno una delle due camere deve avere una prenotazione o un arrivo nel giorno scelto.
- Ognuna delle due camere deve essere libera, a parte lo scambio, per tutte le notti del soggiorno che riceve.

## La schermata

![Sostituzione camera](../assets/img/front-office/sostituzione-camera.png)

- **Fascia in alto**: il giorno in cui cercare i soggiorni e i comandi.
- **Da camera** e **A camera**: per ogni camera scelta, lo stato, il periodo, la tipologia, la prenotazione o l'arrivo e gli ospiti.
- **Piede**: il supplemento facoltativo e la spiegazione dell'operazione.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Giorno | Serve solo a trovare i soggiorni: lo scambio riguarda tutto il loro periodo |
| **Da camera**, **A camera** | Le due camere da scambiare |
| **Libera**, **Prenotata**, **Occupata**, **Chiusa** | Lo stato della camera nel giorno; *Chiusa* significa riservata a un allotment |
| **Supplemento da aggiungere** | Facoltativo: un [supplemento](../configurazione/supplementi.md) da aggiungere ai soggiorni spostati |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Sostituisci** | Esegue lo scambio, dopo conferma; è spento finché non hai scelto le due camere |
| **Inverti** | Scambia i riquadri **Da camera** e **A camera** |
| **Ricarica** | Rilegge la situazione delle due camere |

## Come si fa

### Scambiare due camere

1. Scegli un giorno in cui i soggiorni sono presenti.
2. Scegli **Da camera** e **A camera**.
3. Controlla periodo e ospiti nei due riquadri.
4. Se serve, scegli il **Supplemento da aggiungere**.
5. Premi **Sostituisci**.
6. Leggi gli spostamenti elencati in *Sostituzione camera?* e conferma: compare *Sostituzione camera fatta* e i riquadri mostrano la nuova situazione.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non si sa se è stata registrata* / *Il servizio non ha risposto dopo l'invio: può averla registrata oppure no.* *Le due camere si rileggono: controlla chi c'è adesso prima di rifarlo.* | La rete è caduta dopo la conferma | Guarda chi c'è nei due alloggi. Rifai solo se non è cambiato niente |
| *Le due camere sono la stessa.* | Hai scelto due volte la stessa camera | Cambia una delle due |
| *Non riesco a leggere le camere: il numero &lt;numero&gt; non vale. Riprova.* | Il servizio non ha risposto e il campo è rimasto vuoto | Controlla la rete e riscrivi il numero |
| *Il &lt;data&gt; entrambe sono libere: non c'è niente da spostare.* | Nel giorno scelto non c'è nessun soggiorno | Cambia giorno o camere |
| *La camera &lt;numero&gt; è occupata la notte del &lt;data&gt; (&lt;movimento&gt;)* | Un altro soggiorno occupa la camera in una delle notti | Sposta prima quel soggiorno, o scegli un'altra camera |
| *La camera &lt;numero&gt; è chiusa per un allotment su camere: si sposta da Camere su allotment* | La camera è riservata a un allotment | Vedi [Camere su allotment](../configurazione/camere-su-allotment.md) |
| *La camera &lt;numero&gt; ha un day use: si cambia dalla sua scheda* | Arrivo e partenza nello stesso giorno | Cambia camera dall'[arrivo](arrivo.md) |
| *La prenotazione n. &lt;numero&gt; ha il blocco del trasferimento di camera* | La prenotazione è bloccata su quella camera | Togli il blocco dalla [prenotazione](prenotazione.md) |
| *La prenotazione n. &lt;numero&gt; è in un allotment: non può passare a una camera di un'altra tipologia. Togli prima l'allotment dalla prenotazione* | Le due camere sono di tipologia diversa | Togli l'allotment, o scegli una camera della stessa tipologia |
| *La prenotazione n. &lt;numero&gt; è passata da &lt;tipologia&gt; a &lt;tipologia&gt;: il prezzo resta quello registrato, ricontrollalo* | Lo scambio è riuscito ma la tipologia è cambiata | Controlla il prezzo della prenotazione |
| *Una piazzola del campeggio si scambia solo con un'altra piazzola* | Hai scelto una camera e una piazzola | Usa [Sostituzione piazzola](sostituzione-piazzola.md) |
| *Tipologia &lt;codice&gt; esaurita la notte del &lt;data&gt;: &lt;numero&gt; camere impegnate su &lt;numero&gt;* | La prenotazione supererebbe le camere della tipologia | Scegli una camera di un'altra tipologia |
| *Forzare l’overbooking?* | Un arrivo supera le camere della tipologia | Premi **Sì, procedi** solo se sai come sistemare gli ospiti |
| *La situazione della camera &lt;numero&gt; è cambiata da quando l'hai aperta: ricaricala* | Un altro utente ha modificato i soggiorni | Premi **Ricarica** e ripeti |
| *L'arrivo n. &lt;numero&gt; è già chiuso o inviato e le camere &lt;numero&gt; e &lt;numero&gt; hanno un CIN diverso: usa il Trasferimento ospiti* | Le camere appartengono a strutture diverse e la giornata di arrivo è già chiusa | Usa [Trasferimento ospiti](trasferimento-ospiti.md) |
| *L'arrivo n. &lt;numero&gt; è in una schedina con altri arrivi e le camere &lt;numero&gt; e &lt;numero&gt; hanno un CIN diverso: elimina prima la schedina, poi rifalla per ogni struttura* | La schedina di P.S. riunisce ospiti di più arrivi | Elimina la schedina in [Questura e ISTAT](../adempimenti/questura-e-istat.md) e ripeti |
| *Il &lt;data&gt; è fuori dall'esercizio &lt;anno&gt;* | Il giorno non appartiene all'esercizio aperto | Cambia giorno o esercizio |

## Note

- Il prezzo registrato non cambia, nemmeno con una tipologia diversa. L'eventuale supplemento si aggiunge quando premi **Sostituisci**: la domanda lo nomina, con l'importo se è fisso, e il totale nuovo si legge poi nella scheda.
- Aprendo la schermata dal [Tableau](tableau.md) o dalla [Situazione del giorno](situazione-del-giorno.md) la prima camera e il giorno sono già scritti.

## Vedi anche

- [Trasferimento ospiti](trasferimento-ospiti.md)
- [Sostituzione piazzola](sostituzione-piazzola.md)
- [Tableau](tableau.md)
- [Strutture e accessi](../configurazione/strutture-e-accessi.md)
