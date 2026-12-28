---
title: Gestione cassa
description: "Entrate e uscite di cassa, con i totali per cassa, pagamento e settore."
percorso: Contabilità ▸ Gestione cassa
pagina: GestioneCassa.vue
---

# Gestione cassa

Registra il denaro che entra ed esce dalle casse dell'albergo e ne mostra i totali del periodo.

!!! info "In sintesi"
    - **Dove si trova:** Contabilità ▸ Gestione cassa.
    - **Quando si usa:** per annotare un incasso o una spesa e per il controllo di fine turno.

---

## A cosa serve

Ogni movimento ha importo, cassa, modalità di pagamento e settore, e può richiamare un arrivo o una prenotazione. Per esempio, il saldo in contanti di un cliente si registra come **Entrata** nel settore **SOGGIORNO** con il numero dell'arrivo; la sera, con **Dal** e **Al** su oggi, vedi quanto c'è in ogni cassa.

## Prima di cominciare

- Serve almeno una cassa: si crea dal comando **Casse** di questa schermata.
- Per creare o cambiare le casse serve il permesso **Struttura dell'hotel**: vedi [Permessi](../configurazione/permessi.md). I movimenti non lo richiedono.
- Gli operatori si gestiscono nelle [Tabelle](../configurazione/tabelle.md).

## La schermata

![Gestione cassa](../assets/img/adempimenti/gestione-cassa.png)

In alto i comandi e i filtri, sotto l'elenco dei movimenti; a destra **Entrate**, **Uscite**, **Saldo** e le linguette **Per cassa**, **Per pagamento**, **Per settore**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Dal**, **Al** | Periodo dei movimenti; in partenza oggi. |
| **Cassa** | Una cassa o **Tutte le casse**. |
| **Operatore** | Un operatore o **Tutti gli operatori**. |
| **Data**, **N.**, **Descrizione**, **Entrata**, **Uscita**, **Pagamento**, **Settore**, **Cassa** | Colonne dell'elenco. |
| **Rif.** | Arrivo (*Arr. n/anno*) o prenotazione (*Pren. n/anno*) collegati. |

### Scheda del movimento

| Elemento | Descrizione |
|---|---|
| **Data** | Obbligatoria: da 7 giorni fa a oggi. |
| **Movimento** | **Entrata** o **Uscita**. |
| **Importo**, **Descrizione**, **Cassa** | Obbligatori; la descrizione è in maiuscole, al massimo 50 caratteri. |
| **Operatore** | Facoltativo. |
| **Modalità di pagamento** | CONTANTI, CARTA DI CREDITO, BANCOMAT, ASSEGNO, BONIFICO. |
| **Settore** | SOGGIORNO, TESSERA CLUB, PULIZIA, BUONO PASTO, TELI, TRANSFERT, BUONO COOPERATIVA, CULLA, MEDICO, TASSA, VARIE, RISTORANTE, PASSAGGI LUNCH. |
| **Arrivo n.** / **anno**, **Prenotazione n.** / **anno** | Collegamento facoltativo. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo** | Nuovo movimento. |
| **Modifica** (o doppio clic) | Apre il movimento scelto. |
| **Aggiorna** | Rilegge l'elenco. |
| **Stampa** | **Elenco dei movimenti** o **Raggruppata per settore**. |
| **Excel** | Esporta l'elenco, con operatore, arrivo, prenotazione e utente. |
| **Casse** | Gestisce le casse. |

## Come si fa

### Registrare un incasso o una spesa

1. Premi **Nuovo**.
2. Controlla la **Data** e scegli **Entrata** o **Uscita**.
3. Scrivi **Importo** e **Descrizione**.
4. Scegli **Cassa**, **Modalità di pagamento** e **Settore**.
5. Se serve, indica arrivo o prenotazione.
6. Premi **Salva** (o ++f2++): compare *Movimento n. &lt;numero&gt; salvato: entrata di &lt;importo&gt;* (o *uscita di &lt;importo&gt;*).

Se il movimento si apre già collegato a un arrivo, il programma può proporre il saldo: *Proposto il saldo dell'arrivo di &lt;cliente&gt;: totale cliente più tassa di soggiorno meno caparra.* Se l'arrivo ha già movimenti compare *L'arrivo ha già movimenti di cassa: niente importo proposto.*

### Aggiungere o rinominare una cassa

1. Premi **Casse**.
2. Per aggiungerne una usa **Nuova cassa**: indica **Cod.** (massimo 4 caratteri) e **Descrizione** (30) e premi ++enter++.
3. Per cambiare il nome usa **Rinomina** (la matita) accanto alla cassa.

### Eliminare una cassa

1. Premi **Casse** e cerca la cassa.
2. Premi **Elimina** (solo per le casse *mai usata*) e conferma.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indica il periodo.* / *Il periodo finisce prima di cominciare.* | Date mancanti o invertite. | Correggi **Dal** e **Al**. |
| *Scegli prima un movimento* | **Modifica** senza selezione. | Clicca una riga. |
| *Non ci sono casse in archivio: creane una dal comando Casse della gestione cassa.* | Nessuna cassa. | Creala con **Casse**. |
| *Indica la data.* / *Indica l'importo.* / *Scrivi la descrizione.* / *Scegli la cassa.* | Campo obbligatorio vuoto. | Compilalo. |
| *La data deve essere tra il &lt;data&gt; e oggi: i movimenti più vecchi di 7 giorni non si inseriscono e non si modificano* | Data fuori dall'intervallo. | Usa una data recente. |
| *Movimento del &lt;data&gt;: è più vecchio di 7 giorni e non si modifica più. Si può solo eliminare.* | Stai aprendo un movimento vecchio. | Se è sbagliato puoi solo eliminarlo. |
| *L'arrivo n. &lt;numero&gt;/&lt;anno&gt; non esiste* / *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; non esiste* | Riferimento errato. | Controlla numero e anno. |
| *La cassa &lt;codice&gt; non esiste in archivio* / *L'operatore &lt;numero&gt; non esiste in archivio* | Dato cancellato nel frattempo. | Scegline un altro. |
| *Numero di movimento già usato da un'altra postazione: riprova* | Due salvataggi insieme. | Premi di nuovo **Salva**. |
| *Il movimento è stato modificato da un'altra postazione: ricarica* | Un collega lo ha cambiato. | Premi **Aggiorna** e riaprilo. |
| *Il movimento è stato cancellato da un'altra postazione* | Non esiste più. | Premi **Aggiorna**. |
| *Eliminare il movimento di cassa?* | Conferma di cancellazione. | Premi **Elimina** solo se sei sicuro. |
| *La cassa &lt;codice&gt; c’è già.* / *La cassa &lt;codice&gt; esiste già* | Codice duplicato. | Usa un altro codice. |
| *La cassa &lt;codice&gt; è usata da &lt;numero&gt; movimento/i: non si può eliminare* | Cassa con movimenti. | Lasciala; puoi rinominarla. |
| *&lt;codice&gt; · &lt;descrizione&gt; non ha movimenti. L’eliminazione non si può disfare.* | Conferma di cancellazione di una cassa. | Conferma se sei sicuro. |
| *Nessun movimento nel periodo.* | Il riepilogo è vuoto. | Cambia periodo o filtri. |

## Note

L'elenco mostra al massimo 5000 movimenti: se compare *(i primi 5000)*, restringi il periodo.

## Vedi anche

- [Scheda cliente](scheda-cliente.md)
- [Tabelle](../configurazione/tabelle.md)
