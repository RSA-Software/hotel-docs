---
title: Corrispettivi non pagati
description: "Emettere le ricevute CNP per i soggiorni pagati dalle agenzie e poi fatturarle all'agenzia."
percorso: Doc. Fiscali ▸ Corrispettivi non pagati
pagina: Cnp.vue
---

# Corrispettivi non pagati

Gestisce i soggiorni pagati da un'agenzia: prima la ricevuta per corrispettivo non pagato (CNP), poi la fattura all'agenzia.

!!! info "In sintesi"

    - **Dove si trova:** Doc. Fiscali ▸ Corrispettivi non pagati
    - **Quando si usa:** il giorno della partenza degli ospiti d'agenzia e, a fine periodo, per fatturare.

---

## A cosa serve

L'agenzia paga a fine mese. Alla partenza emetti le CNP; a fine mese emetti un'unica fattura all'agenzia che le riunisce.

## Prima di cominciare

- L'[agenzia](../configurazione/agenzie.md) deve essere registrata e indicata come pagante sulla prenotazione.
- Nella [ditta](../configurazione/ditte.md), scheda della contabilità, deve essere impostata la causale **Fatturazione Ricevute Fiscali CNP** (registro delle fatture emesse, clienti).

## La schermata

![Corrispettivi non pagati](../assets/img/adempimenti/corrispettivi-non-pagati.png)

Due schede: **Emetti** e **Fattura all’agenzia**. L'agenzia scelta vale per entrambe.

## Campi e indicatori

### Scheda Emetti

| Elemento | Descrizione |
|---|---|
| **Agenzia** | Obbligatoria. |
| **In partenza il** | Il giorno delle partenze; propone oggi. |
| **Data ricevute** | Se vuoto vale il giorno della partenza. |
| **Anche i non arrivati** | Comprende i mancati arrivi. |
| **Prenotazioni in partenza** | Prenot., Ospite, Camera, Arrivo, Tratt., Gruppo, Quota agenzia. Le righe *già emessa, n. &lt;n&gt;* o *nessuna quota* non si possono scegliere. |
| Totali | **Prenotazioni**, **Da emettere**, **Totale**. |

Le prenotazioni in arrivo, scadute o annullate non compaiono.

### Scheda Fattura all’agenzia

| Elemento | Descrizione |
|---|---|
| **Ricevute dal**, **al** | Periodo; propone dal primo del mese a oggi. |
| **Data fattura** | Vuota vale oggi. |
| **Sintetica** / **Dettagliata** | Sintetica: ricevute consecutive raggruppate per IVA. Dettagliata: una riga per ogni riga di ricevuta, con intestatario e voucher. |
| **Mostra le già fatturate** | Mostra anche quelle già in fattura. |
| **Ricevute da fatturare** | Ricevuta, Data, Ospite, Voucher, Gruppo, Commissione, Totale. |
| Totali | **Ricevute scelte**, **Commissioni**, **Totale**. |

Compaiono solo le ricevute emesse o contabilizzate.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge l'elenco. |
| **Excel** | Esporta le righe spuntate. |
| **Emetti &lt;n&gt; ricevute** | Emette una ricevuta per prenotazione. |
| **Fattura &lt;n&gt; ricevute** | Emette una sola fattura all'agenzia. |

## Come si fa

### Emettere le CNP

1. Apri la scheda **Emetti** e scegli l'**Agenzia**.
2. Controlla **In partenza il**.
3. Togli la spunta alle prenotazioni da saltare.
4. Premi **Emetti &lt;n&gt; ricevute**.
5. La conferma dice l'importo che avranno le CNP: se l'agenzia paga al netto, è la quota senza la commissione. Premi **Emetti**: compare il numero delle CNP emesse.

### Fatturare all'agenzia

1. Apri la scheda **Fattura all’agenzia**.
2. Indica il periodo e il formato.
3. Togli la spunta alle ricevute da lasciare fuori.
4. Premi **Fattura &lt;n&gt; ricevute**.
5. Premi **Emetti la fattura**.
6. Se vuoi controllarla, premi **Apri la fattura**.

La fattura è intestata al cliente dell'agenzia, con il suo pagamento; le ricevute restano segnate come fatturate. La commissione resta sulle ricevute.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegli l'agenzia* / *Scegli le prenotazioni* | Dati mancanti. | Completa la scelta. |
| *Nessuna prenotazione di questa agenzia in partenza quel giorno.* | Elenco vuoto. | Controlla data e agenzia. |
| *Prenotazione &lt;n&gt;/&lt;anno&gt;: non è più tra quelle dell'agenzia in partenza quel giorno* | È cambiata nel frattempo. | Premi **Aggiorna**. |
| *L’agenzia è cambiata: controlla l’elenco delle sue prenotazioni, poi emetti.* (nella fattura: *delle sue ricevute*) | Hai premuto il comando mentre il programma cercava ancora l'agenzia. | Guarda l'elenco nuovo e premi di nuovo. |
| *Prenotazione &lt;n&gt;/&lt;anno&gt;: la CNP c'è già, la n. &lt;n&gt;* | Già emessa. | Nessuna azione. |
| *Nessuna CNP da fatturare a questa agenzia nel periodo.* | Niente da fatturare. | Allarga il periodo. |
| *Nessuna Ricevuta Fiscale Selezionata!* | Nessuna spunta. | Spunta le ricevute. |
| *Causale contabilizzazione Ric. Fiscali CNP non impostata o non valida !* | Parametro mancante. | Impostala nella [ditta](../configurazione/ditte.md). |
| *La causale della fattura delle CNP deve essere sul registro delle fatture emesse* / *La causale della fattura delle CNP deve essere sui clienti* | Causale errata. | Correggi la causale. |
| *Una ricevuta scelta non c'è più: ricarica l'elenco* | Elenco superato. | Premi **Aggiorna**. |
| *Il cliente dell'agenzia non c'è* | Cliente mancante. | Controlla l'agenzia. |
| *Le ricevute scelte non hanno importi da fatturare* | Importi a zero. | Controlla le ricevute. |

## Note

Se una prenotazione non si può emettere, il programma lo segnala e prosegue con le altre.

## Vedi anche

- [Ricevute e scontrini](ricevute.md)
- [Fatture](fatture.md)
- [Contabilizza ricevute](contabilizza-ricevute.md)
