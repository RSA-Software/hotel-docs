---
title: Invii ai portali
description: "Invio diretto delle schedine ad Alloggiati Web e dei dati all'osservatorio turistico, con l'esito riga per riga."
percorso: Questura e ISTAT ▸ Invii ai portali
pagina: Invii.vue
---

# Invii ai portali

Manda le schedine alla Polizia di Stato e i movimenti all'osservatorio turistico senza scaricare file, e mostra cosa è partito e cosa no.

!!! info "In sintesi"

    - **Dove si trova:** Questura e ISTAT ▸ **Invii ai portali**
    - **Quando si usa:** ogni giorno, dopo i check-in per Alloggiati Web e dopo la chiusura del giorno per l'osservatorio

---

## A cosa serve

La sera apri la pagina: Alloggiati Web ha tre schedine da inviare. Premi **Invia**: due risultano **Inviato**, una è in
**Errore** perché manca il numero del documento. La correggi nell'arrivo e premi **Ripeti l'invio**: parte solo quella.

Con più strutture ogni CIN ha la sua riga e le sue utenze.

## Prima di cominciare

- Gli accessi ai portali si inseriscono in [Strutture e accessi](../configurazione/strutture-e-accessi.md).
- Le schedine devono essere complete: [Scheda dell'arrivo](../front-office/arrivo.md).
- Per l'osservatorio turistico il giorno deve essere chiuso: [Questura e ISTAT](questura-e-istat.md).

## La schermata

![Invii ai portali](../assets/img/adempimenti/invii-ai-portali.png)

- **Barra in alto**: il giorno e i comandi. Sotto, per ogni portale, *invio automatico attivo* o *invio manuale*, e
  *Giorno non ancora chiuso* se manca la chiusura.
- **Schedine ferme**: compare in alto quando una schedina non può partire, qualunque giorno tu abbia scelto: a qualcuno manca il nome o un
  dato, il portale l'ha rifiutata, oppure è completa ma è passato il termine. Per ognuna leggi camera, arrivo, il motivo e da quando aspetta; è in rosso se l'arrivo è di oggi o di prima. **Completa** apre l'arrivo.
- **Tabella delle strutture**: una riga per struttura con il suo CIN, una colonna per portale. Clicca su una casella per vederne il dettaglio.
- **Dettaglio**: gli avvisi e l'elenco delle schedine o degli ospiti con il loro stato.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| *Nessun arrivo* | non c'è niente da comunicare |
| *&lt;n&gt; da inviare*, *Giornata da inviare* | l'invio è ancora da fare |
| *&lt;n&gt; da completare* | a qualcuno manca il nome o un dato: l'invio automatico aspetta |
| *Inviato*, *Giornata inviata* | il portale ha accettato i dati |
| *&lt;n&gt; in errore*, *Invio non riuscito* | il motivo è nel dettaglio |
| *&lt;n&gt; da controllare* | non si sa se il portale ha registrato la schedina: vedi *Come si fa* |
| *Non inviabile* | nel dettaglio trovi perché |
| **Da inviare**, **Inviato**, **Errore**, **Da controllare** | lo stato di ogni riga del dettaglio |
| *arrivo*, *partenza*, *in casa* | per l'osservatorio, il movimento dell'ospite nel giorno |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Invia tutto** | manda ciò che manca a tutti i portali e per tutte le strutture |
| **Aggiorna** | rilegge la situazione del giorno |
| **Accessi ai portali** | apre [Strutture e accessi](../configurazione/strutture-e-accessi.md) |
| **Controlla soltanto** | verifica i dati senza registrare nulla |
| **Invia** / **Ripeti l'invio** | manda le righe non ancora accettate della casella scelta |
| **Sul portale c'è** / **Sul portale non c'è** | risolvono una schedina **Da controllare**. **Sul portale c'è** chiude anche quella a cui hai aggiunto qualcuno a mano, quella rifiutata e quella oltre il termine che hai comunicato per altra via |

## Come si fa

### Inviare le schedine del giorno

1. Scegli il giorno: Alloggiati Web accetta solo gli arrivi di oggi e di ieri.
2. Clicca sulla casella **Alloggiati Web** della struttura.
3. Se vuoi una prova, premi **Controlla soltanto**.
4. Premi **Invia** e conferma.
5. Compare *Invio riuscito* e le righe risultano **Inviato**.

### Completare una schedina che aspetta

1. In alto, accanto alla schedina, premi **Completa**.
2. Nella pagina *Ospiti e schedine* scrivi il nome o il dato che manca e premi **Salva**.
3. Torna qui e premi **Aggiorna**: la schedina non è più nell'elenco e parte con l'invio automatico, o con **Invia**.

!!! warning "L'invio automatico aspetta sempre"

    Finché manca qualcuno o qualcosa la schedina non parte per nessuno della famiglia o del gruppo, anche se il termine passa. Le altre
    partono. Se devi mandarla lo stesso, premi **Invia**: parte chi è completo, e chi manca va aggiunto a mano sul portale.

### Dopo un invio a mano senza qualcuno

1. Aggiungi sul portale chi mancava: la schedina resta in elenco con *Già inviata: chi manca va aggiunto a mano sul portale.*
2. Completa i suoi dati anche nell'arrivo e premi **Salva**.
3. Qui scegli il giorno dell'arrivo, premi **Sul portale c'è** e poi **Segna inviata**: la schedina esce dall'elenco.

Vale anche per un familiare arrivato un giorno dopo gli altri: il portale non lo accetta da solo. Il giorno da scegliere è scritto accanto alla
schedina.

### Quando al posto di un ospite già inviato metti un'altra persona

1. Dopo il **Salva** un avviso nomina chi togliere e chi inviare.
2. Sul portale togli a mano la persona di prima.
3. Se è un ospite singolo, la schedina torna **Da inviare** e parte con l'invio automatico, o con **Invia**.
4. Se è in una famiglia, aggiungi a mano sul portale la persona nuova, poi qui premi **Sul portale c'è**.

Se poi rimetti la persona di prima, la sua schedina non riparte da sola: diventa **Da controllare**, perché sul portale
potrebbe esserci ancora. Lo stesso succede se scambi due ospiti già inviati fra due camere. Guarda sul portale e rispondi
come in *Risolvere una schedina da controllare*.

### Correggere una riga in errore

1. Leggi il motivo sotto il nome.
2. Correggi il dato nella [Scheda dell'arrivo](../front-office/arrivo.md) e salva.
3. Torna qui e premi **Ripeti l'invio**: le righe già accettate non ripartono.

### Risolvere una schedina da controllare

1. Accedi al portale Alloggiati Web e cerca la schedina.
2. Se c'è, premi **Sul portale c'è** e poi **Segna inviata**.
3. Se non c'è, premi **Sul portale non c'è** e poi **Rimetti da inviare**.
4. La riga diventa **Inviato** oppure **Da inviare**.

!!! warning "Controlla davvero sul portale"

    Se rimetti da inviare una schedina che il portale ha già registrato, il nuovo invio la registra due volte.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Accesso ad Alloggiati Web da configurare* / *Accesso all'osservatorio turistico da configurare* | mancano le credenziali | premi **Accessi ai portali** e inseriscile |
| *Il portale accetta solo gli arrivi di oggi e di ieri* | il giorno è troppo vecchio | comunica le schedine alla Questura per altra via |
| *La struttura &lt;n&gt; non ha l'ID appartamento di Alloggiati Web* | la struttura usa l'utenza per la gestione appartamenti ma manca il suo codice | completalo in [Strutture e accessi](../configurazione/strutture-e-accessi.md) |
| *Manca il codice della struttura assegnato dall'osservatorio* | dato mancante negli accessi | completalo in [Strutture e accessi](../configurazione/strutture-e-accessi.md) |
| *Il tracciato scelto non prevede l'invio da qui* | l'osservatorio della tua regione non è gestito | comunica i dati sul portale della regione |
| *Si invia dopo la chiusura del giorno* | il giorno è ancora aperto | chiudilo in [Questura e ISTAT](questura-e-istat.md) |
| *Una schedina è ferma* / *&lt;n&gt; schedine sono ferme* | l'invio automatico non può mandarle: accanto a ognuna c'è il motivo | premi **Completa** e correggi l'arrivo |
| *Una schedina non è completa* / *&lt;n&gt; schedine non sono complete* | hai premuto **Invia** e a qualcuno manca il nome o un dato | annulla e completa, oppure conferma |
| *non inviata: &lt;motivo&gt;* | il portale l'ha rifiutata, o l'invio non è riuscito | correggi il motivo: l'invio automatico riprova da solo |
| *completa, ma non è mai stata inviata* | è stata completata quando il portale non accettava più quel giorno | comunicala alla Questura per altra via, poi premi **Sul portale c'è** |
| *Poi, negli invii del &lt;data&gt;, premi «Sul portale c'è».* | qui la schedina non può più partire | quando l'hai comunicata, scegli quel giorno e premi il pulsante |
| *&lt;nome&gt; è anche nella schedina &lt;n&gt;: per non mandarlo due volte questa non parte. Salva di nuovo l'arrivo* | la stessa persona è rimasta in due schedine | apri l'arrivo e premi **Salva**; le altre schedine partono lo stesso |
| *Se le mandi adesso, chi manca va aggiunto a mano sul portale della Questura.* | hai premuto **Invia** o **Invia tutto** con delle schedine incomplete | annulla e completale; se confermi, parte solo chi è completo |
| *Già inviata: chi manca va aggiunto a mano sul portale.* | la schedina è partita senza qualcuno | vedi *Dopo un invio a mano senza qualcuno* |
| *&lt;nome&gt; era già sul portale: guarda se c'è ancora* | avevi messo un altro al suo posto e poi l'hai rimesso, oppure era già stato inviato da un'altra camera | cercalo sul portale, poi premi **Sul portale c'è** o **Sul portale non c'è** |
| *&lt;nome&gt;: non è sul portale* | ha i suoi dati, ma la schedina era già partita | aggiungilo sul portale, poi premi **Sul portale c'è** |
| *Il portale non accetta più questo giorno: comunicala alla Questura per altra via.* | la schedina è rimasta incompleta oltre il giorno dopo l'arrivo | completala e comunicala alla Questura |
| *&lt;n&gt; righe hanno un errore: il motivo è nell'elenco.* | alcuni dati sono stati rifiutati | correggi e ripeti l'invio |
| *Ospiti aggiunti dopo l'invio: vanno inseriti a mano sul portale* | hai aggiunto persone a una schedina già inviata | inseriscile sul portale |
| *&lt;ospite&gt;: l'arrivo non è ancora stato accettato dal portale* | l'osservatorio non conosce l'arrivo di chi parte | invia prima il giorno dell'arrivo |
| *&lt;ospite&gt;: il capofamiglia o il capogruppo non è ancora stato accettato dal portale* | l'intestatario è in errore | correggi prima l'intestatario |
| *La chiusura del giorno aspetta che tutti i soggiorni siano accettati* | qualche ospite è in errore | correggi e ripeti l'invio |
| *Il giorno è stato richiuso dopo l'invio: va rimandato* | la chiusura è stata rifatta | premi **Invia** |
| *Partenze di ospiti arrivati prima di questo invio: &lt;n&gt;. Vanno registrate sul portale* | gli arrivi non erano stati mandati da qui | registra le partenze sul portale |
| *Ospiti già inviati che non risultano più in questo giorno: &lt;n&gt;. Vanno corretti sul portale* | un arrivo già comunicato è stato spostato o tolto | correggi sul portale |
| *Controllo riuscito: niente è stato inviato* | la prova è andata bene | premi **Invia** |
| *Ospiti delle piazzole arrivati o partiti in questo giorno: &lt;n&gt;. Non si mandano a Turist@t* | Turist@t riceve solo gli ospiti delle camere | comunica i movimenti del campeggio come fai di solito |
| *Non c'è niente da inviare in questo giorno.* | tutto è già partito o non è inviabile | nessuna azione |

## Note

- Con **Invia** chi non ha tutti i dati resta fuori e gli altri partono. Se manca un dato al capofamiglia, invece, non parte nessuno della famiglia.
- L'elenco delle schedine ferme arriva a 30 giorni indietro; chi è ancora in casa si vede anche dopo.
- Contano le persone dell'arrivo: se gli adulti sono due e uno non è fra gli occupanti, la schedina aspetta.
- Chi è già stato inviato non riparte se cambia camera nella stessa struttura.
- Le schedine con **Escludi dall'invio** non compaiono.
- Dove l'invio automatico è attivo, le schedine partono da sole; quelle modificate da meno di 15 minuti aspettano il giro successivo. Le righe **Da controllare** restano ferme finché non le risolvi.
- L'invio automatico lo attiva l'assistenza.
- **Invia tutto** non rimanda ciò che è già stato accettato.

## Vedi anche

- [Questura e ISTAT](questura-e-istat.md)
- [Strutture e accessi](../configurazione/strutture-e-accessi.md)
- [Scheda dell'arrivo](../front-office/arrivo.md)
