---
title: Agenzie
description: "Agenzie, tour operator e portali: anagrafica, commissioni, convenzione, allotment e conto."
percorso: Configurazione ▸ Agenzie ▸ Agenzie
pagina: AgenzieView.vue, AgenzieEdit.vue
---

# Agenzie

Le agenzie, i tour operator e i portali che ti mandano clienti, con le condizioni commerciali e il conto di ognuno.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Agenzie ▸ **Agenzie**
    - **Quando si usa:** quando cominci a lavorare con un'agenzia; poi per controllarne il conto

---

## A cosa serve

Un tour operator lavora con te al 12% di commissione, paga le bevande dei suoi clienti e ha un suo listino. Tieni
qui tutte le sue condizioni: la commissione serve all'estratto conto e alla proposta di fatturazione, e nel
[Tableau](../front-office/tableau.md) riconosci le sue camere dal colore.

## Prima di cominciare

- La [convenzione](convenzioni.md), se l'agenzia paga solo una parte del conto.
- Il cliente o il fornitore da associare, in [Clienti](clienti.md) e [Fornitori](fornitori.md): servono per il conto e per il riepilogo contabile.

## La schermata

![Agenzie](../assets/img/configurazione/agenzie.png)

### L'elenco

Una riga per agenzia, con città, telefono, commissione, listino e convenzione. In basso quante sono. Il doppio clic
apre la scheda.

### La scheda

![Scheda dell'agenzia](../assets/img/configurazione/agenzie-scheda.png)

In alto a destra, per l'anno in corso, *Volume*, *Incassato*, *Commissioni* e *Sospeso*. Le sezioni sono:

- **Generale**: anagrafica, contatti, dati fiscali, colori nel tableau;
- **Condizioni e convenzione**: listino, commissione, prezzi all inclusive, addebiti a carico dell'agenzia;
- **Allotment**: i contratti di camere riservate che l'agenzia sta usando;
- **Produzione**: il conto dell'agenzia dal 1° gennaio;
- **Note**.

## Campi e indicatori

### Generale

| Elemento | Descrizione |
|---|---|
| **Codice** | Lo assegna il programma |
| **Ragione sociale** | Fino a 50 caratteri. Obbligatoria |
| **Indirizzo**, **Città**, **Prov.**, **CAP** | Fino a 30 caratteri indirizzo e città |
| **Nazionalità**, **Lingua** | Dagli archivi |
| **Telefono**, **Cellulare**, **Fax** | Fino a 14 caratteri, oltre non si scrive: metti i numeri senza spazi |
| **Partita IVA**, **Codice fiscale** | Dati fiscali |
| **Cliente associato**, **Fornitore associato** | Le schede contabili dell'agenzia |
| **Sfondo arrivo**, **Sfondo partenza**, **Testo** | I colori delle sue barre nel tableau, con l'anteprima |

### Condizioni e convenzione

| Elemento | Descrizione |
|---|---|
| **Listino** | Il listino concordato. Nella prenotazione va scelto a mano: vedi le Note |
| **Commissione %** | La percentuale riconosciuta |
| **Calcola su intero importo** | **Sì**: la commissione si calcola sulla quota agenzia IVA compresa. **No**: sulla quota agenzia senza IVA |
| **Società** | Solo un'indicazione: nella scheda distingue una società da un'agenzia, non cambia prezzi né documenti |
| **Convenzione** | Chi paga che cosa: sotto vedi le percentuali di agenzia e cliente |
| **Fatturazione al netto delle commissioni** | Il documento all'agenzia che paga toglie già la commissione, come sconto |
| **Prezzi all inclusive** | **Adulti**, **Ragazzi**, **Bambini**, **Infant**: *al giorno a persona, si aggiungono al trattamento* |

### Allotment e Produzione

| Elemento | Descrizione |
|---|---|
| *In corso*, *Futuro*, *Concluso* | Lo stato del contratto alla data di oggi |
| *Quote per tipologia* | Quante notti l'agenzia ha venduto su quelle riservate |
| **Volume d'affari** | Fatture meno note di credito |
| **Incassato**, **Commissioni**, **Sospeso** | Il conto dell'agenzia, con i movimenti sotto |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna**, **Nuovo**, **Modifica** | Nell'elenco: rileggono, creano, aprono la riga scelta |
| **Riepilogo contabile** | Nell'elenco: stampa fatture, incassi e commissioni di tutte le agenzie |
| **Salva** (++f2++) | Salva la scheda |
| **Elenco** | Torna all'elenco |
| **Prenotazioni** | Apre le [Prenotazioni](../front-office/prenotazioni.md) di questa agenzia |
| **Altri ▸ Nuovo allotment** | Crea un [allotment](allotment.md) |
| **Altri ▸ Verifica allotment** | Apre la stampa di verifica per questa agenzia |
| **Altri ▸ Duplica agenzia** | Crea una copia, con *(copia)* nel nome |
| **Altri ▸ Elimina l'agenzia** | Cancella l'agenzia, se non è usata |
| Stampe: **Estratto conto**, **Riepilogo contabile**, **Scheda agenzia** | Le prime due chiedono il periodo |
| **Apri l'allotment** | Dalla sezione **Allotment**, apre il contratto |
| **Tutte le agenzie** | Dalla sezione **Produzione**, apre la statistica di tutte |

## Come si fa

### Creare un'agenzia

1. Nell'elenco premi **Nuovo**.
2. Scrivi la **Ragione sociale** e i contatti.
3. Scegli **Cliente associato** e, se ti fattura le commissioni, **Fornitore associato**.
4. In **Condizioni e convenzione** scegli **Listino** e **Convenzione** e scrivi la **Commissione %**.
5. Premi **Salva**. Compare *Agenzia &lt;codice&gt; salvata*.

### Stampare l'estratto conto

1. Apri l'agenzia e, fra le stampe, scegli **Estratto conto**.
2. Controlla **Dal** e **Al**.
3. Premi **Stampa**. Si apre l'estratto conto del periodo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna agenzia: usa Nuovo per crearne una.* | Archivio vuoto | Premi **Nuovo** |
| *Manca la ragione sociale dell'agenzia.* | Campo vuoto | Compilalo |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | Il testo scritto non corrisponde a niente in archivio. Non è stato salvato niente | Scegli con ++f4++, o svuota il campo |
| *Il codice &lt;codice&gt; indicato per &lt;campo&gt; non esiste in archivio* | Listino, cliente, fornitore, nazione o lingua non più in archivio | Sceglilo di nuovo |
| *L'agenzia &lt;codice&gt; è stata modificata da &lt;utente&gt; dopo che l'hai aperta: ricaricala* | Due persone sulla stessa scheda | Torna all'elenco e riapri |
| *Salva prima l'agenzia* | Stampa da una scheda nuova | Salva, poi stampa |
| *L'agenzia non ha né un cliente né un fornitore collegato* | **Riepilogo contabile** senza schede associate | Associa cliente o fornitore |
| *La fine del periodo è prima dell'inizio* | Date della stampa non in ordine | Correggile |
| *Ci sono modifiche non salvate* / *Le modifiche a &lt;agenzia&gt; andranno perse.* | Stai chiudendo la scheda o aprendo un'altra agenzia | **Lascia** per perderle, altrimenti **Indietro** e salva |
| *L'agenzia &lt;nome&gt; non si può eliminare: compare in &lt;elenco&gt;* | Ha arrivi, soggiorni, prenotazioni o documenti fiscali | Lasciala in archivio |
| *Nessuna convenzione: gli addebiti sono tutti a carico del cliente.* | Nessuna convenzione scelta | Sceglila, se serve |

## Note

- **Listino e convenzione passano da soli** nella prenotazione e nell'arrivo nuovo quando scegli l'agenzia. Se hai già
  scelto tu un listino o una convenzione, restano i tuoi.
- **Le note tengono 50 caratteri**: arrivato al limite il campo non accetta altro testo. Sotto vedi quanti ne hai
  scritti.
- Un allotment non appartiene a un'agenzia: nella sua scheda compare solo dopo la prima prenotazione che lo usa. Le
  variazioni di un allotment non si vedono qui: aprilo.
- Se esci dalla scheda senza salvare non compare alcun avviso.

## Vedi anche

- [Convenzioni](convenzioni.md)
- [Allotment](allotment.md)
- [Clienti](clienti.md)
- [Portali](../front-office/portali.md)
- [Statistiche](../front-office/statistiche.md)
