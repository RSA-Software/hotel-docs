---
title: Sostituzione piazzola
description: "Sposta un soggiorno in un'altra piazzola o scambia due piazzole occupate."
percorso: Ricevimento ▸ Sostituzione piazzola
pagina: CambioCamera.vue
---

# Sostituzione piazzola

Sposta un arrivo o una prenotazione da una piazzola a un'altra; se sono occupate tutte e due, le scambia.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Sostituzione piazzola**
    - **Quando si usa:** quando un ospite cambia posto o due ospiti si scambiano la piazzola

---

## A cosa serve

L'ospite della piazzola 12 chiede più ombra e la 30 è libera: scegli 12 e 30, premi **Sostituisci** e l'intero soggiorno
passa alla 30. Se nella 30 c'è già qualcuno, i due soggiorni si scambiano di posto.

## Prima di cominciare

- Il soggiorno o la prenotazione devono essere registrati: [Arrivo in piazzola](arrivo-piazzola.md), [Prenotazioni](prenotazioni.md).

## La schermata

![Sostituzione piazzola](../assets/img/front-office/sostituzione-piazzola.png)

- **Barra in alto**: il giorno in cui guardare le piazzole e i comandi.
- **Da piazzola** e **A piazzola**: la ricerca della piazzola e, sotto, chi la occupa in quel giorno.

Aprendola dalla scheda di un arrivo camping, giorno e prima piazzola sono già compilati.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Libera**, **Prenotata**, **Occupata**, **Chiusa** | lo stato della piazzola nel giorno scelto; **Chiusa** se è riservata a un allotment |
| Movimento | numero dell'arrivo o della prenotazione, intestatario, ospiti e periodo |
| **Supplemento da aggiungere** | facoltativo: un supplemento da applicare ai movimenti spostati |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Sostituisci** | sposta o scambia i movimenti, dopo la conferma |
| **Inverti** | scambia le due piazzole scelte |
| **Ricarica** | rilegge la situazione delle due piazzole |

## Come si fa

### Spostare un ospite in un'altra piazzola

1. Scegli un giorno in cui l'ospite è presente.
2. In **Da piazzola** scegli quella attuale.
3. In **A piazzola** scegli la nuova.
4. Se serve, indica il **Supplemento da aggiungere**.
5. Premi **Sostituisci**.
6. Leggi lo spostamento nella domanda *Sostituzione piazzola?* e premi **Sostituisci**.
7. Compare *Sostituzione piazzola fatta* e i riquadri mostrano la nuova situazione.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non si sa se è stata registrata* / *Il servizio non ha risposto dopo l'invio: può averla registrata oppure no.* *Le due camere si rileggono: controlla chi c'è adesso prima di rifarlo.* | La rete è caduta dopo la conferma | Guarda chi c'è nei due alloggi. Rifai solo se non è cambiato niente |
| *Scegli le due piazzole.* | ne manca una | completa la scelta |
| *Le due camere sono la stessa.* | hai scelto due volte la stessa piazzola | cambiane una |
| *Non riesco a leggere le piazzole: il numero &lt;numero&gt; non vale. Riprova.* | il servizio non ha risposto e il campo è rimasto vuoto | controlla la rete e riscrivi il numero |
| *Il &lt;data&gt; entrambe sono libere: non c'è niente da spostare.* | nel giorno scelto non c'è nessuno | controlla giorno e piazzole |
| *La piazzola &lt;numero&gt; è occupata la notte del &lt;data&gt; (&lt;movimento&gt;)* | la destinazione è impegnata in un'altra notte del soggiorno | scegli un'altra piazzola |
| *Forzare l'overbooking?* | la tipologia di destinazione è al completo | **Sì, procedi** sposta lo stesso |
| *La piazzola &lt;numero&gt; non è del tutto adatta: &lt;motivo&gt;* | lo scambio è fatto, ma il mezzo non va bene per la nuova piazzola | controlla con il cliente, o cambia di nuovo |
| *Più persone del massimo* | la nuova piazzola tiene meno persone | **Va bene lo stesso**, o torna indietro e scegline un'altra |
| *Quale prezzo vale?* / *Il supplemento scelto cambia il prezzo. I totali sono delle prenotazioni che si scambiano.* | hai indicato un supplemento per una prenotazione | **Senza supplemento** scambia al prezzo di adesso, **Con il supplemento** lo aggiunge |
| *La prenotazione n. &lt;n&gt;/&lt;anno&gt; ha il blocco del trasferimento di camera* | la prenotazione è bloccata su quella piazzola | togli il blocco dalla [prenotazione](prenotazione.md) |
| *La prenotazione n. &lt;n&gt;/&lt;anno&gt; è in un allotment: non può passare a una camera di un'altra tipologia. Togli prima l'allotment dalla prenotazione* | la quota dell'allotment vale solo per la sua tipologia | scegli una piazzola della stessa tipologia o togli l'allotment |
| *La piazzola &lt;numero&gt; è chiusa per un allotment su camere: si sposta da Camere su allotment* | la piazzola è riservata a un'agenzia | usa [Camere su allotment](../configurazione/camere-su-allotment.md) |
| *Una piazzola del campeggio si scambia solo con un'altra piazzola* | una delle due è una camera | scegli due piazzole |
| *La piazzola &lt;numero&gt; è del contratto n. &lt;n&gt;/&lt;anno&gt;: la piazzola si cambia dal contratto* | una delle due è di un contratto stagionale | apri il [contratto](contratto.md) e cambia lì la piazzola |
| *La situazione della piazzola &lt;numero&gt; è cambiata da quando l'hai aperta: ricaricala* | un'altra postazione ha modificato la piazzola | premi **Ricarica** e riprova |
| *La prenotazione n. &lt;n&gt;/&lt;anno&gt; è passata da &lt;tipologia&gt; a &lt;tipologia&gt;: il prezzo resta quello registrato, ricontrollalo* | la nuova piazzola è di un'altra tipologia | controlla il prezzo della prenotazione |

## Note

- Si sposta il movimento intero, dal primo all'ultimo giorno: la data serve solo a trovarlo. Per cambiare solo da un certo giorno, in una prenotazione, usa [Cambiare alloggio da una data](cambiare-alloggio.md).
- Il prezzo registrato non cambia, salvo il supplemento che aggiungi: se c'è almeno una prenotazione, il totale nuovo si vede e si conferma prima di scambiare. Se le piazzole sono tutte e due occupate, il supplemento va a entrambi i movimenti.

## Vedi anche

- [Arrivi camping](arrivi-camping.md)
- [Sostituzione camera](sostituzione-camera.md)
- [Tableau](tableau.md)
