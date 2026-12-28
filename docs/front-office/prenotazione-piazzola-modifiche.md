---
title: Quando la prenotazione in piazzola cambia
description: "Il cliente resta di più, parte prima o porta un'altra persona: che cosa succede al prezzo, quando i totali sono due e quale listino si usa."
percorso: Prenotazioni ▸ Prenotazioni ▸ Modifica
pagina: PrenotazioniEdit.vue
---

# Quando la prenotazione in piazzola cambia

Il prezzo salvato è **pattuito**: quello che hai detto al cliente resta, e si muove solo la parte che cambia. Quando i prezzi possibili sono due, per esempio se cambiano le date, scegli tu.

## Che cosa cambia il prezzo e che cosa no

| Che cosa modifichi | Che cosa succede al prezzo |
|---|---|
| Targa, nazione, ampere, note, ospite, **Bloccata** | Niente |
| Il numero della piazzola, nella stessa categoria | Niente |
| Persone, età, mezzo, voci, tessera, notti vuote | Cambia solo quella parte; il resto rimane com'era |
| Categoria | Cambia la piazzola. Persone e voci restano, se nel listino non hanno un prezzo diverso per categoria |
| **Sconto**, **% sconto**, **Sconto in valore** | Cambia lo sconto, non il prezzo delle notti |
| **Arrivo**, **Partenza**, **Notti** | [I totali possono essere due](#se-cambiano-le-date-due-totali) |
| **Agenzia pagante**, **Convenzione** | Il totale resta; si rifà la [divisione fra agenzia e cliente](prenotazione-piazzola.md) |
| Il listino, dalla schermata **Listino piazzole** | Niente, finché non premi [**Ricalcola il prezzo**](#quale-listino-si-usa) |
| Qualsiasi cosa, con **Conto manuale** | Niente: il totale è quello che hai scritto |

## Se cambiano le date: due totali

Il cliente aveva prenotato 14 notti con il prezzo da 14 notti in su, e ora parte un giorno prima. Paga 13 notti al prezzo che gli avevi fatto, o 13 notti al prezzo di chi ne resta 13? Il programma calcola tutti e due, non ne propone nessuno e **aspetta che scelga tu**.

![La durata è cambiata: i due totali](../assets/img/front-office/prenotazione-piazzola-modifiche.png)

| Totale | Come si calcola |
|---|---|
| **Tenendo quello pattuito** | Le notti già prenotate restano al loro prezzo. Quelle aggiunte si pagano a listino, una per una, senza i prezzi, gli sconti e i pacchetti di chi resta a lungo. Un supplemento per i soggiorni corti o lunghi si paga secondo la durata nuova |
| **Rifai tutto il prezzo** | Il soggiorno si ricalcola da capo con la durata nuova |

### Scegliere il prezzo

1. Cambia **Partenza**, **Arrivo** o **Notti**. Se i due totali sono diversi, nel riquadro **Prezzo** leggi *La durata è cambiata: ci sono due prezzi.* e in testata *Da scegliere*. Se hai spostato il soggiorno senza cambiare le notti leggi *Le date sono cambiate*.
2. Premi **Confrontali e scegli**. Se te ne dimentichi, la domanda arriva premendo **Salva**.
3. Confronta i totali; sotto, *Che cosa cambia* mostra le righe diverse.
4. Premi **Tieni questo** o **Usa questo**.
5. Premi **Salva**. Prima di salvare puoi ripensarci con **Cambia scelta**.

La scelta resta in **Storico modifiche**, con l'altro totale accanto. Se dopo la scelta cambi ancora qualcosa che tocca il prezzo, la domanda si rifà.

La domanda può arrivare anche spostando il soggiorno di qualche giorno senza cambiare le notti: quelle che restano tengono il loro prezzo, quelle nuove no. Se invece le date nuove non hanno nessuna notte in comune con quelle di prima, il prezzo si rifà tutto e non c'è niente da scegliere.

### I due totali senza cambiare le date

Se il cliente è passato in piazzola da una camera [tenendo il prezzo](cambiare-alloggio.md), quelle notti sono a *prezzo tenuto*. Lì i totali tornano a essere due anche quando cambi:

- la **Categoria**;
- il **Listino**;
- le notti con la **Piazzola vuota**;
- il pacchetto, con **Usalo lo stesso**.

La finestra si intitola *Il soggiorno è cambiato*: **Tieni questo** lascia il prezzo concordato, **Usa questo** lo rifà com'è adesso. Senza notti a prezzo tenuto, cambiando categoria il prezzo della piazzola si rifà e non c'è niente da scegliere.

Se i due totali sono uguali vedi un importo solo e premi **Conferma questo totale**.

### Un esempio

Piazzola Standard, 2 adulti in tenda, in luglio. Il [listino](../configurazione/listino-piazzole-esempi.md) dice 25 € a notte per la piazzola, 22 € da 14 notti in su, e 10 € ad adulto: 45 € a notte, o 42 €.

| Prenotato | Diventa | Tenendo quello pattuito | Rifai tutto il prezzo |
|---|---|---|---|
| 14 notti, 588 € | 13 notti | 13 × 42 = **546,00 €** | 13 × 45 = **585,00 €** |
| 14 notti, 588 € | 16 notti | 588 + 2 × 45 = **678,00 €** | 16 × 42 = **672,00 €** |
| 10 notti, 450 € | 14 notti | 450 + 4 × 45 = **630,00 €** | 14 × 42 = **588,00 €** |

Come vedi, nessuno dei due è sempre il più basso. Chi parte prima di solito preferisce il primo; chi allunga fino a raggiungere uno sconto preferisce il secondo. Che cosa concedere lo decide il campeggio: conviene avere una regola uguale per tutti al ricevimento.

## Quale listino si usa

Ogni prenotazione conserva **il listino di quando è stata salvata**. Le modifiche si calcolano con quello, anche se intanto hai cambiato i prezzi o attivato un listino nuovo.

**Esempio.** Dieci notti in Standard, 2 adulti, prenotate a 45 € a notte: 450 €. Poi porti la piazzola da 25 a 27 €. Il cliente richiama e aggiunge il cane, 3 € a notte:

- la prenotazione passa a 450 + 10 × 3 = **480,00 €**: la piazzola resta a 25;
- con **Ricalcola il prezzo** diventerebbe 10 × (27 + 20 + 3) = **500,00 €**.

**Ricalcola il prezzo**, in **Prezzo e conto** o in **Altri**, è l'unico modo per portare la prenotazione al listino di oggi. Prima di cambiare mostra il prezzo di adesso e quello nuovo. Le notti scritte a mano restano.

## Da camera a piazzola, e viceversa

Se cambi l'alloggio di **tutto** il soggiorno dalla scheda, il prezzo si rifà con il listino dell'altro settore. Da piazzola a camera si perdono mezzo, voci e tessera. Leggi il totale prima di salvare.

Se il cliente cambia alloggio **solo da un certo giorno**, usa [Cambiare alloggio da una data](cambiare-alloggio.md).

## Se intanto l'ha cambiata un collega

Salvando leggi *L'ha salvata un altro*. Premi **Rileggi**: vedi le sue modifiche, e quello che avevi scritto tu resta nei campi. Controlla e salva di nuovo. Lo stesso comando è in **Altri** ▸ **Rileggi la prenotazione**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La durata è cambiata: ci sono due prezzi.* | Le date nuove danno due totali diversi | **Confrontali e scegli** |
| *Le date sono cambiate: ci sono due prezzi.* / *Il soggiorno è cambiato: ci sono due prezzi.* | Hai spostato le date, o cambiato categoria, listino, notti vuote o pacchetto a notti con il prezzo tenuto | **Confrontali e scegli** |
| *La durata è cambiata: il prezzo è da confermare.* (o *Le date sono cambiate*, *Il soggiorno è cambiato*) | I due totali sono uguali | **Guarda e conferma**, poi **Conferma questo totale** |
| *I totali sono cambiati mentre sceglievi, e adesso sono uguali: guarda il numero nuovo e conferma.* | Nel frattempo è cambiato qualcosa che tocca il prezzo | Controlla l'importo e conferma |
| *I totali sono cambiati mentre sceglievi: guarda i numeri nuovi e scegli di nuovo.* | Nel frattempo è cambiato qualcosa che tocca il prezzo | Guarda i numeri nuovi e scegli |
| *Non calcolabile* | Uno dei due prezzi non si può fare: il motivo è scritto sotto | Scegli l'altro, o correggi quello che manca |
| *Il listino non sa dire quanto costa quello che cambia* | Accanto a *Non calcolabile*: nel listino manca qualcosa che serve a tenere il prezzo | Scegli l'altro totale, o rimetti com'era quello che hai cambiato |
| *Il prezzo pattuito non si può tenere con queste modifiche: le notti di prima sono state ricalcolate* | Il listino di allora non sa più dare quelle condizioni. Il primo totale si chiama *Ricalcolando le notti di prima* | Confronta i totali prima di scegliere |
| *Il listino di quando si è prenotato non basta per queste modifiche: il prezzo è calcolato con quello di oggi* | Per esempio la voce aggiunta allora non c'era, o le date nuove sono fuori da quel listino | Controlla il totale |
| *Il pacchetto «&lt;nome&gt;» non vale per questo soggiorno: non è stato applicato* | Con le date nuove non entra più | Controlla il totale |
| *Il pacchetto «&lt;nome&gt;» non è nel listino &lt;codice&gt; &lt;stagione&gt;: non è stato applicato* | Hai cambiato listino o categoria | Controlla il totale |
| *non è nel listino &lt;codice&gt;: toglila* / *La voce «&lt;nome&gt;» non è nel listino &lt;codice&gt; &lt;stagione&gt;: toglila o scegline un'altra* | La voce non c'è nel listino scelto adesso | Togli la voce con la **X** |
| *Un giorno di piazzola vuota è fuori dal soggiorno: è stato tolto* (o *&lt;n&gt; giorni di piazzola vuota sono fuori dal soggiorno: sono stati tolti*) | Hai accorciato il soggiorno | Controlla le notti vuote |
| *Gli adulti sono cambiati: riscrivi la loro età, se serve al prezzo* | Il listino ha una tariffa per anziani | Riscrivi le età |
| *Il soggiorno è cambiato: il prezzo concordato resta &lt;importo&gt;, ma in una riga sola* | La prenotazione ha un conto manuale | Se il prezzo non va più bene, riscrivilo |
| *Questa prenotazione in piazzola non ha un prezzo: usa «Ricalcola», o «Conto manuale»* | È stata registrata senza prezzo | Premi **Ricalcola il prezzo** |
| *Da camera a piazzola: il prezzo è stato rifatto con il listino del campeggio* / *Da piazzola a camera: mezzo, voci e prezzo della piazzola sono stati tolti* | Hai cambiato settore a tutto il soggiorno | Controlla il totale |
| *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; è bloccata: togli il blocco per cambiare piazzola* | Hai cambiato numero a una prenotazione bloccata | Togli **Bloccata** e ripeti |

## Vedi anche

- [Prenotare una piazzola](prenotazione-piazzola.md)
- [Cambiare alloggio da una data](cambiare-alloggio.md)
- [Listino piazzole: regole e offerte](../configurazione/listino-piazzole-regole.md)
- [Ricalcolo prenotazioni](ricalcolo-prenotazioni.md)
