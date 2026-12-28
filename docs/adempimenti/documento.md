---
title: Scheda fattura e ricevuta
description: "La scheda di una fattura o di una ricevuta: intestazione, righe, totali, conferma, email e fattura elettronica."
percorso: Doc. Fiscali ▸ Fatture
pagina: GestioneFattureEdit.vue
---

# Scheda fattura e ricevuta

Qui compili, controlli ed emetti un singolo documento: fattura, nota di credito o ricevuta fiscale.

!!! info "In sintesi"

    - **Dove si trova:** si apre da Doc. Fiscali ▸ Fatture o Doc. Fiscali ▸ Ricevute e scontrini, con **Nuova** / **Nuovo**, **Modifica** o doppio clic.
    - **Quando si usa:** per un documento da compilare a mano o per completare e correggere uno esistente.

---

## A cosa serve

Un'azienda chiede una fattura per l'affitto della sala riunioni: crei il documento, scegli l'intestatario, aggiungi la riga, salvi e premi **Conferma**.

## Prima di cominciare

- [Clienti](../configurazione/clienti.md), [pagamenti](../configurazione/pagamenti.md), [banche](../configurazione/banche.md) e [aliquote IVA](../configurazione/aliquote-iva.md) devono essere registrati.

## La schermata

![Scheda fattura e ricevuta](../assets/img/adempimenti/documento.png)

- La testata: tipo, numero e registro (o **Nuovo**), lo stato e i comandi.
- **Mostra menu** apre a destra le sezioni **Generale**, **Righe**, **Piede**, **Totali**, **Allegati**, **Allegati DigitHub**, **Allegati SDI**. Alcune compaiono solo dopo il primo salvataggio; **Piede** non c'è sulle ricevute, **Allegati SDI** c'è solo sulle fatture.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Intestatario**, **Destinatario** | Codice e ricerca con la lente, la barra spaziatrice o il doppio clic. |
| **Registro**, **Nr.**, **Data** | Il numero si modifica solo su un documento nuovo. |
| **%Sconto** | Sconto sull'intero documento, imposta di soggiorno compresa: per lasciarla intera metti lo sconto sulle altre righe. |
| **Dati del Documento** | Gruppo, Data Diversa, Tipo Vendita, Ordine e data, **Add. Bolli**, **Add. Spese**, raggruppamento e, sulle fatture, **Tipo Documento** (TD01 - FATTURA, TD04 - NOTA CREDITO, TD24 e gli altri codici). |
| **Inviata Digithub il**, **Inviata Email il** | Avvisi con la data dell'ultimo invio. |
| **Soggiorno** | **Ospite**, **Agenzia**, **Voucher**, **Commissione** e percentuale, più l'origine (camera, arrivo, prenotazione, gruppo). Si modifica solo se il documento è SALVATA. |
| **Tabelle Collegate** | Sezione, Operatore, Pagamento, Banca, Agente, Causale Magazzino, Causale Contabile, **Giro Agente**, Commessa, Cen. Costo/Ricavo. |

### Righe

**Aggiungi**, **Modifica** (su un documento non più modificabile diventa **Dettagli**) ed **Elimina** (solo se SALVATA). Nella riga indichi articolo, deposito, descrizione, unità di misura, codice IVA, quantità, prezzo, sconti, spese, provvigioni e note. Con ++f4++ sul prezzo vedi i listini dell'articolo; nella descrizione ++enter++ passa a una riga nuova, ++ctrl+enter++ al campo successivo, ++f10++ apre le note particolari.

Quando scrivi un codice, anche con il lettore di codici a barre, il programma legge descrizione, IVA, unità di misura e prezzo dell'articolo. Puoi premere subito **Salva**: aspetta che arrivino. Se scrivi un altro codice vale l'ultimo. Un prezzo che scrivi tu dopo il codice resta. Se cambi l'articolo, lotto, SSCC, GTIN, scadenza e numeri di serie si svuotano: riscrivili. Se in una riga già salvata torni all'articolo di prima, tornano com'erano; se intanto ne hai scritto uno a mano, resta solo quello.

### Piede

Dati di trasporto, colli e peso, spese sanitarie per il 730 (**Escludi dall'invio**, **Tipo Invio 730**), vettori e note (**Scadenza Effetti**, **Annotazioni**, **Varie**).

### Totali

Merce e spese, riepilogo IVA, esente, non soggetto, non imponibile, imponibile, IVA, altri importi (abbuoni, acconto, omaggi, ritenuta, cassa previdenziale), cauzioni, margini e provvigioni.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** | Salva il documento. |
| **Aggiungi Riga** | Nuova riga; solo su documento salvato e ancora SALVATA. |
| **Conferma** | Emette (stampa) il documento. |
| **Esp. PDF** | Produce il PDF. |
| **Email** | Spedisce il documento. |
| **Integrazioni FE** | Dati aggiuntivi della fattura elettronica (solo fatture). |
| **Esporta FE** | Scarica il file XML senza trasmetterlo. C'è solo per fatture e autofatture. |
| **Invio FE** | Trasmette la fattura al Sistema di Interscambio. |
| **Controlla Esiti** | Mostra le risposte sulle fatture trasmesse. |
| **Annulla Doc.** / **Ripristina** | Annulla il documento o lo riporta a SALVATA; spento se è contabilizzato. |

**Esporta FE** e **Invio FE** compaiono solo per fatture e autofatture, quando il documento non è più solo salvato. Per un'autofattura il destinatario è la ditta stessa: **Cod. Destinatario** e **PEC** sono i suoi.

## Come si fa

### Creare e confermare un documento

1. Dall'elenco premi **Nuova** (o **Nuovo**).
2. In **Generale** scegli intestatario, data e **Pagamento**.
3. Premi **Salva**.
4. Premi **Aggiungi Riga**, compila la riga e confermala.
5. Controlla la sezione **Totali**.
6. Premi **Conferma**: il documento viene controllato ed emesso.

Dopo la conferma il programma può contabilizzare il documento da solo, se così è impostata la [ditta](../configurazione/ditte.md). Se il pagamento è immediato e restano scadenze aperte, ti chiede *Vuoi inserire l'incasso della Fattura?* (o *della Ricevuta Fiscale?*): rispondendo **Sì** si apre la [distinta di incasso](distinte.md) già compilata.

### Inviare la fattura elettronica

1. Premi **Invio FE**: si apre la finestra **Invia Fattura Elettronica**.
2. Controlla numero, registro, formato, trasmittente e destinatario: indica il **Codice Destinatario** (7 caratteri, 6 per la pubblica amministrazione) o la **PEC**.
3. Premi **Invia** (++f2++).

Se la fattura risulta già inviata compare un avviso: scegli **Invia comunque** solo se vuoi trasmetterla di nuovo.

### Annullare un documento

1. Premi **Annulla Doc.**
2. Leggi la domanda e premi **Annulla documento**.

!!! warning

    Annullando un documento già emesso vengono stornati i movimenti di magazzino, le scadenze e le provvigioni. Se ci sono incassi, devi poi correggere a mano lo scadenzario, a meno di ristampare il documento.

## Controlli e messaggi

Se la conferma è rifiutata, compare *&lt;documento&gt; n. &lt;numero/registro&gt; non confermato* con gli elenchi **Da correggere prima di procedere:** e **Da verificare:**.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca Intestatario Documento* | Intestatario non indicato. | Sceglilo. |
| *Manca Causale Magazzino* / *Manca Causale Contabile* | Causale non indicata. | Compila **Tabelle Collegate**. |
| *La causale di magazzino non deve essere indicata* | C'è una causale non ammessa. | Toglila. |
| *Indicare il tipo di pagamento !* | Fattura senza pagamento. | Scegli il **Pagamento**. |
| *Il cliente selezionato risulta non più attivo !* | Cliente cessato. | Controlla la scheda del cliente. |
| *E' stato superato il Fido concesso al Cliente (&lt;fido&gt;) per l' importo di &lt;importo&gt;* | L'esposizione supera il fido. | Valuta con l'amministrazione. |
| *È necessario indicare prima l'articolo!* | Riga senza articolo. | Indica l'articolo. |
| *La riga non è stata salvata: l'articolo &lt;codice&gt; non è stato letto. Premi di nuovo Salva per riprovare.* | Hai premuto **Salva** sulla riga, ma l'articolo non si è potuto leggere: la connessione si è interrotta o non c'è stata risposta entro 10 secondi. | Premi di nuovo **Salva**: l'articolo si rilegge. Se il messaggio torna, controlla la connessione. |
| *La riga non è stata salvata: i dati dell'articolo non sono arrivati. Controlla il prezzo e premi di nuovo Salva.* | L'articolo c'è, ma il suo prezzo non è arrivato. | Controlla prezzo e sconti, scrivili se mancano e premi di nuovo **Salva**: la riga si registra come la vedi. |
| *Il documento non è stato salvato: il ricalcolo dei totali non è riuscito. Riprova con Salva.* / *Il documento non è stato salvato: il ricalcolo dei totali non risponde. Riprova con Salva.* | Hai premuto **Salva** mentre i totali si ricalcolavano, e il ricalcolo si è interrotto o non ha risposto entro 10 secondi. | Premi di nuovo **Salva**: il ricalcolo si ripete da solo. Se il messaggio torna, controlla la connessione. |
| *Il documento non è stato salvato: nel frattempo ne è stato aperto un altro.* | Hai aperto un altro documento prima che il salvataggio partisse. | Riapri il primo, controlla i dati e premi **Salva**. |
| *Indicare il Codice Destinatario o la PEC.* | Mancano i dati di recapito elettronico. | Compilane uno. |
| *Vuoi eliminare la riga &lt;descrizione&gt;?* | Conferma di eliminazione riga. | Rispondi **Si** o **No**. |
| *Vuoi annullare &lt;documento&gt;? Il documento non è ancora stato emesso: cambia solo lo stato.* | Annullo di un documento salvato. | Conferma se vuoi. |
| *Vuoi annullare &lt;documento&gt;? Verranno stornati i movimenti generati all'emissione (magazzino, scadenze, provvigioni).* | Annullo di un documento emesso. | Conferma solo se sei sicuro. |
| *&lt;documento&gt; risulta annullato. Vuoi ripristinarlo allo stato SALVATO?* | Ripristino. | Premi **Ripristina**. |
| *Per il documento risultano già incassi per &lt;importo&gt; Euro.* | Il documento è stato incassato. | Premi **Annulla comunque** solo se poi sistemi lo scadenzario. |
| *Il documento è la rata &lt;n&gt; del contratto n. &lt;n&gt;/&lt;anno&gt;: duplicandola la rata sarebbe fatturata due volte. …* | Vuoi duplicare la fattura di una rata. | Scegli di eliminare l'originale, o emetti il documento dal contratto. |
| *La rata di questo documento è stata rimessa da fatturare: il documento resta annullato* | Vuoi ripristinare un documento la cui rata è di nuovo da fatturare. | Emetti un documento nuovo dal contratto. |

Nell'esportazione e nell'invio elettronico gli errori sono elencati in una finestra, dalla quale puoi fermarti (**Si**), correggere (**No**) o procedere comunque (**Forza Export** / **Forza Invio**).

## Note

La fattura o la ricevuta di una rata si gestisce con il suo contratto: vedi [Rate di un contratto](../front-office/contratto-rate.md).

- Se la **annulli** o la storni con una nota di credito, nel contratto premi **Rimetti da fatturare** per emetterne un'altra. Dopo, il documento annullato non si ripristina più.
- Se la **elimini**, la rata torna da fatturare da sola.
- La **duplichi** solo eliminando l'originale, altrimenti la stessa rata sarebbe fatturata due volte.

## Vedi anche

- [Fatture](fatture.md)
- [Ricevute e scontrini](ricevute.md)
- [Rate di un contratto](../front-office/contratto-rate.md)
- [Cruscotto fatture elettroniche](cruscotto-fatture.md)
