---
title: Allotment
description: "Le camere riservate alle agenzie, per tipologia e per periodo, con quante ne hanno prenotate."
percorso: Configurazione ▸ Agenzie ▸ Allotment
pagina: AllotmentView.vue, AllotmentEdit.vue
---

# Allotment

I contratti che riservano un certo numero di camere di una tipologia per un periodo.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Agenzie ▸ **Allotment**
    - **Quando si usa:** quando firmi un contratto con camere garantite; poi per ridurre o restituire la quota

---

## A cosa serve

Un tour operator vuole quattro doppie e sei matrimoniali garantite da giugno a settembre. Crei l'allotment: ogni
notte del periodo quelle camere risultano riservate, senza decidere quali sono. Ogni prenotazione fatta
sull'allotment ne consuma una.

Se invece vuoi chiudere una **camera precisa** (la 105, non «una matrimoniale») usa
[Camere su allotment](camere-su-allotment.md).

## Prima di cominciare

- Le tipologie devono esistere in [Camere e tipologie](camere-e-tipologie.md).

## La schermata

![Allotment](../assets/img/configurazione/allotment.png)

### L'elenco

Una riga per contratto, con periodo, scadenza, tipologie e la percentuale già prenotata. Il doppio clic apre la scheda.

### La scheda

A sinistra i dati del contratto e il **Periodo di variazione**; a destra le **Tipologie e camere riservate**. In alto
i totali: *Camere*, *Notti riservate*, *Notti prenotate*, *Prenotazioni*.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Lo assegna il programma |
| **Descrizione** | Fino a 30 caratteri. Obbligatoria |
| **Dal**, **Al** | Il periodo, ultima notte compresa. Non si cambia dopo l'inserimento |
| **Scadenza** | L'ultimo giorno utile per prenotare sull'allotment. Dal giorno dopo le camere non prenotate tornano all'albergo |
| **Stato** | Nell'elenco: **Scaduto** quando la scadenza è passata |
| *Ancora riservate: …* | Quando le quantità non sono uguali in tutto il periodo: quante camere restano riservate, e in quali date |
| **Tipologia** | La tipologia riservata. Non si cambia dopo l'inserimento |
| **Camere** | Quante camere al giorno |
| Percentuale a fianco della riga | Notti prenotate su notti riservate |
| **Periodo di variazione** | **Dal** e **Al** in cui valgono le nuove quantità |
| *Prenotato da: &lt;agenzie&gt;* | Chi ha prenotato sull'allotment |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna**, **Nuovo**, **Modifica** | Nell'elenco: rileggono, creano, aprono la riga scelta |
| **Salva** (++f2++) | Salva l'allotment |
| **Elenco** | Torna all'elenco |
| **+ Tipologia** | Aggiunge una riga. Solo in un allotment nuovo, al massimo 16 |
| **Altri ▸ Rilascia quota libera** | Restituisce all'albergo le camere non prenotate del periodo di variazione |
| **Altri ▸ Elimina l'allotment** | Cancella l'allotment, se nessuna prenotazione lo usa |

## Come si fa

### Creare un allotment

1. Premi **Nuovo**.
2. Scrivi la **Descrizione**, **Dal**, **Al** ed eventualmente la **Scadenza**.
3. Scegli la **Tipologia** e scrivi quante **Camere**.
4. Per altre tipologie premi **+ Tipologia**.
5. Premi **Salva**. Compare *Allotment &lt;codice&gt; salvato* e i totali mostrano le notti riservate.

### Cambiare le camere in un periodo

1. Apri l'allotment.
2. In **Periodo di variazione** scrivi **Dal** e **Al**.
3. Correggi le **Camere** delle tipologie da cambiare: le altre restano come sono.
4. Premi **Salva**. *Notti riservate* cambia; fuori dal periodo resta tutto com'era.

### Restituire le camere non vendute

1. Apri l'allotment e scrivi il **Periodo di variazione**.
2. Premi **Altri ▸ Rilascia quota libera**.
3. Conferma *Rilasciare la quota libera?* Compare *Quota libera rilasciata* e le camere non prenotate tornano in vendita.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca la descrizione dell'allotment.* | Campo vuoto | Compilalo |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | Il testo scritto non corrisponde a niente in archivio. Non è stato salvato niente | Scegli con ++f4++, o svuota il campo |
| *La fine dell'allotment deve essere dopo l'inizio.* | Date non in ordine | Correggile |
| *Indica almeno una tipologia con le sue camere* | Nessuna tipologia | Aggiungila |
| *Non si possono inserire tipologie uguali in righe diverse* | Tipologia ripetuta | Tieni una riga sola |
| *La tipologia &lt;codice&gt; non è sempre disponibile nel periodo: la notte del &lt;data&gt; ha &lt;n&gt; camere impegnate su &lt;n&gt;* | Quella notte la tipologia è già troppo occupata | Accorcia il periodo o libera le camere |
| *Indica il periodo di variazione: le nuove quantità valgono solo per i giorni di questo periodo.* | Hai cambiato le **Camere** senza scrivere il periodo | Scrivi **Dal** e **Al** della variazione |
| *Il periodo di variazione non può iniziare prima dell'allotment* / *Il periodo di variazione non può finire dopo l'allotment* | Variazione fuori dal contratto | Correggi le date |
| *Per la tipologia &lt;codice&gt; le camere riservate non bastano: la notte del &lt;data&gt; ne risultano già prenotate &lt;n&gt;* | Stai riducendo sotto le camere già prenotate | Scrivi almeno quel numero |
| *L'allotment &lt;codice&gt; è scaduto il &lt;data&gt;: le camere non prenotate sono tornate all'albergo. Togli l'allotment dalla prenotazione o sposta la scadenza* | Stai prenotando su un allotment scaduto | Prenota senza allotment, oppure sposta la **Scadenza** |
| *Indica il periodo di variazione in cui rilasciare la quota non prenotata.* | **Rilascia quota libera** senza date | Scrivi il periodo |
| *L'allotment &lt;codice&gt; è stato modificato da &lt;utente&gt; dopo che l'hai aperto: ricaricalo* | Due persone sullo stesso allotment | Torna all'elenco e riapri |
| *L'allotment non può essere eliminato: è utilizzato da una o più prenotazioni. Per liberare soltanto la quota non ancora prenotata, indica il periodo e rilascia la quota libera* | Ci sono prenotazioni | Usa **Rilascia quota libera** |

## Note

- **Dopo la scadenza** le camere non prenotate tornano in vendita da sole, anche sui portali. Le prenotazioni già prese
  restano sull'allotment e si possono modificare. Se il contratto si prolunga, sposta la **Scadenza**. Senza scadenza le
  camere restano riservate fino all'ultimo giorno.
- **Rilascia quota libera** serve per restituire le camere prima della scadenza.
- Per cambiare la descrizione o la scadenza il periodo di variazione non serve.
- Una variazione su tutto il periodo cambia anche le **Camere** del contratto; una variazione su una parte si legge in
  *Ancora riservate*.

## Vedi anche

- [Agenzie](agenzie.md)
- [Camere su allotment](camere-su-allotment.md)
- [Disponibilità](../front-office/disponibilita.md)
