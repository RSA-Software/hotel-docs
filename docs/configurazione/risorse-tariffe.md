---
title: Prezzi delle risorse
description: "Quanto costano ombrelloni, campi e sale: periodi, file, esterni, settimane, compresi nel soggiorno ed extra."
percorso: Risorse ▸ Configurazione ▸ Prezzi
pagina: risorse/Configura.vue
---

# Prezzi delle risorse

Scrivi quanto costa ogni categoria, che cosa è compreso nel soggiorno e che cosa si paga in più.

!!! info "In sintesi"

    - **Dove si trova:** Risorse ▸ **Configurazione**, scheda **Prezzi**
    - **Quando si usa:** a inizio stagione e quando cambi un prezzo

---

## A cosa serve

Un ombrellone costa 60 euro al giorno da giugno a settembre, 80 in prima fila. Scrivi due righe: il programma usa da solo quella giusta. Accanto,
**Quanto costa?** ti fa provare il conto prima di salvare.

## Prima di cominciare

- La categoria deve esistere: vedi [Risorse prenotabili](risorse.md).
- Serve la **Modifica** su *STRUTTURA DELL'HOTEL*.

## La schermata

![Prezzi delle risorse](../assets/img/configurazione/risorse-prezzi.png)

In alto le categorie. A sinistra le righe del listino, scritte come frasi; a destra la riga aperta e, sotto, **Quanto costa?**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Prezzo €**, **Si paga** | *al giorno*, *a settimana*, *a persona al giorno* o *all’ora* |
| **Dal**, **Al** | Il periodo in cui vale, compresi il primo e l'ultimo giorno |
| **Giorni** | I giorni della settimana; tutti accesi = sempre |
| **Solo per alcuni** | Restringe la riga a ospiti o esterni, a una fila, a un'area o a una fascia |
| **Comprese nel soggiorno** | Quante risorse al giorno non paga ogni camera o piazzola, in quale periodo e in quale fila |
| **Extra** | Una cosa in più, con prezzo *una volta*, *al giorno* o *all’ora*. **Per tutte le categorie** la propone ovunque |
| **Quanto costa?** | Il conto di prova, anche su righe non ancora salvate |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Prezzo**, **Compresa**, **Extra** | Aggiungono una riga |
| **Salva** (++f2++) | Registra tutto il listino della categoria |
| **Duplica** | Una riga uguale, da cambiare |
| **Togli** | Toglie la riga aperta; vale quando salvi |

## Come si fa

### Scrivere un prezzo diverso per la prima fila

1. Scrivi la riga normale, per esempio 60 euro al giorno da giugno a settembre.
2. Premi **Duplica** e scrivi 80.
3. Apri **Solo per alcuni** e in **Fila** scegli *1*.
4. In **Quanto costa?** prova la fila 1 e la fila 2.
5. Premi **Salva**.

### Quale riga vale

Vince la riga più precisa: *fila 1* batte tutte le file, *agosto* batte giugno-settembre. Se due righe valgono per lo stesso giorno e nessuna sta
dentro l'altra, il programma non sceglie: le segna in rosso e non salva.

| Righe | Che cosa succede |
|---|---|
| Giugno – settembre 60 €; agosto 90 € | Ad agosto 90 € |
| Giugno – settembre, fila 1, 80 €; agosto, tutte le file, 90 € | Per la prima fila ad agosto valgono tutte e due: aggiungi *agosto, fila 1* |

### Il prezzo a settimana

Sette giorni di fila, sullo stesso posto, prendono il prezzo a settimana se c'è. I giorni che restano si pagano a giornata. Con 10 giorni, 60 euro al
giorno e 350 a settimana, il conto è 350 + 3 × 60 = **530 euro**. La settimana prende il prezzo del suo primo giorno.

### La festa che finisce dopo la mezzanotte

Con un prezzo **a giornata** o **a persona** si paga una giornata sola, quella in cui la festa comincia, se finisce entro le 6 del mattino. Una sala a
300 euro al giorno, presa sabato dalle 22:00 alle 02:00, costa 300 euro. Se finisce dopo le 6, si paga anche il giorno dopo.

Con un prezzo **all'ora** si pagano tutte le ore: a 50 euro, dalle 22:00 alle 02:00 sono 200 euro.

Gli extra seguono la stessa regola: un proiettore a 20 euro **al giorno** costa 20 euro, uno **all'ora** si paga per tutte le ore.

### Un ombrellone compreso per camera

1. In *Comprese nel soggiorno* premi **Compresa**.
2. Scrivi il periodo e **Quante per alloggio**: *1*.
3. Se vale solo per una fila, sceglila in **In quale fila**.
4. Premi **Salva**. Il primo ombrellone di ogni camera non si paga, il secondo sì.

### Che cosa succede alle prenotazioni già fatte

Chi ha già prenotato tiene il prezzo di quel giorno, anche se poi cambi il listino.

- Con un prezzo *a persona al giorno*, se cambiano le persone il prezzo le segue in proporzione, anche se la riga non c'è più.
- Un extra tolto dal listino resta nelle prenotazioni che lo avevano, e nel loro totale, finché resta prenotato il suo giorno.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Le righe &lt;numero&gt; e &lt;numero&gt; valgono tutte e due per &lt;giorno&gt;: cambia i periodi o aggiungi una riga più precisa* | Due righe si accavallano | Cambia i periodi, o aggiungi una riga per quel caso |
| *Le righe &lt;numero&gt; e &lt;numero&gt; valgono tutte e due per &lt;giorno&gt;: le loro fasce orarie si accavallano* | In una categoria a ore due fasce hanno minuti in comune, e ognuna ha il suo prezzo | Correggi gli orari delle fasce nella categoria |
| *Ancora nessun prezzo: senza, il conto non si può calcolare.* | Il listino è vuoto | Premi **Scrivi il primo prezzo** |
| *Riga &lt;numero&gt;: scrivi il prezzo* | Una riga è senza prezzo | Scrivilo; se è gratis scrivi 0 |
| *Extra &lt;nome&gt;: scegli la voce di addebito* | L'extra non saprebbe come andare in conto | Sceglila |
| *L'extra &lt;nome&gt; è in una prenotazione da oggi in poi: non si può togliere* | Qualcuno lo ha già chiesto | Toglilo dopo quella data |
| *L'extra &lt;nome&gt; è nella prenotazione n. &lt;numero&gt;, ancora da pagare: non si può togliere* | Un esterno lo ha preso e non ha ancora lo scontrino, la ricevuta o la fattura | Apri quella prenotazione in **Risorse**, **Prenotazioni** e fai il documento, o annullala |
| *Il listino è stato modificato da un altro utente: riaprilo e riscrivi le tue modifiche* | Un collega ha salvato prima di te | Riapri e ripeti la modifica |

## Note

- Un prezzo che manca non vale mai zero: la prenotazione dice *non calcolabile* e non si salva finché non c'è un prezzo.
- Cambiare il listino non cambia le prenotazioni già fatte.
- A ore, una prenotazione a cavallo di due fasce paga ogni parte con il suo prezzo.

## Vedi anche

- [Risorse prenotabili](risorse.md)
- [Prenotazioni risorse](../front-office/risorse-prenotazioni.md)
- [Voci di addebito](voci-di-addebito.md)
