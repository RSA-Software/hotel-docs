---
title: Presenze di un contratto
description: "Chi è in piazzola con un contratto stagionale: entrata, uscita, imposta di soggiorno ed extra."
percorso: Prenotazioni ▸ Contratti stagionali ▸ scheda ▸ Presenze
pagina: PresenzeContratto.vue
---

# Presenze di un contratto

Il contratto occupa la piazzola tutta la stagione, ma le persone vanno e vengono. Qui registri quando ci sono davvero: servono la schedina per la Questura e l'imposta di soggiorno.

!!! info "In sintesi"

    - **Dove si trova:** nella scheda del [contratto](contratto.md), alla pagina **Presenze**
    - **Quando si usa:** ogni volta che qualcuno entra in piazzola o va via

---

## A cosa serve

La famiglia Greco ha la piazzola da aprile a settembre. Venerdì arrivano in tre: li spunti e premi **Entrano in 3**. Domenica li spunti di nuovo e premi **Escono in 3**. Nel conto del contratto compare l'imposta di soggiorno delle due notti.

## Prima di cominciare

- Il contratto deve essere **Attivo**.
- Conviene scrivere prima i **Nominativi**: qui li trovi già in elenco.

## La schermata

![Chi è in piazzola, chi è uscito e chi entra](../assets/img/front-office/contratto-presenze.png)

In alto quante persone ci sono e quante ne ammette il contratto. Sotto, chi è in piazzola e le ultime cinque uscite; in fondo **Chi entra**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Entrato**, **Uscito** | I giorni veri. *previsto* è il giorno in cui si aspetta l'uscita |
| **Esente** | Non paga l'imposta di soggiorno: residente, accompagnatore, lavoratore. L'esenzione per età la calcola il conto |
| *schedina da fare*, *schedina fatta* | Apre l'arrivo di quella persona, alla schedina |
| *non è fra i nominativi* | È in piazzola ma non nell'elenco del contratto |
| Tipo, accanto a chi entra | Adulto, ragazzo, bambino o infant: è proposto dall'età e lo puoi cambiare |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Entra** / **Entrano in &lt;n&gt;** | Registra l'entrata di chi hai spuntato |
| **Un’altra persona** | Aggiunge chi non è fra i nominativi |
| **Esce** / **Escono in &lt;n&gt;** | Registra l'uscita di chi hai spuntato |
| **Scegli tutti** | Spunta tutti quelli in piazzola |
| Calendario, sulla riga di chi è uscito | *Correggi il giorno dell’uscita* |
| Freccia, sulla riga di chi è uscito | *Non è uscito: annulla l’uscita* |
| **Imposta di soggiorno** | *Porta nel conto le notti passate, anche di chi è ancora dentro* |
| **Extra** | *Un addebito in più nel conto: visitatori, persone fuori contratto* |

## Come si fa

### Registrare chi entra

1. In **Chi entra** spunta le persone e controlla il tipo.
2. Premi **Entra**.
3. Controlla **Dal giorno** e, se la sai, l'**Uscita prevista**. Vuota vale la fine del contratto.
4. Conferma. Chi entra insieme sta in una schedina sola, intestata al primo della lista.
5. Clicca *schedina da fare* e completa i dati, come in ogni [arrivo](arrivo.md).

### Registrare chi esce

1. Spunta chi va via e premi **Esce**.
2. Controlla **Giorno dell’uscita** e conferma. L'imposta delle notti passate va nel conto del contratto.

### Mettere in conto l'imposta di chi è ancora dentro

1. Premi **Imposta di soggiorno**.
2. Apri il **Conto** del contratto: c'è una riga con le notti fino a oggi. La volta dopo si aggiungono solo quelle nuove.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *&lt;contratto&gt; è ancora una bozza: attivalo prima* | Il contratto non è attivo | Premi **Attiva** nella scheda |
| *&lt;contratto&gt; comincia il &lt;data&gt;: il &lt;data&gt; non si può ancora entrare* | L'entrata è prima dell'inizio | Correggi il giorno, o fai un [arrivo](arrivo-piazzola.md) normale |
| *Il &lt;data&gt; è già chiuso (ultima chiusura giornaliera del &lt;data&gt;): l'ingresso non si può registrare* | Il giorno è chiuso | Controlla il giorno, o elimina la chiusura da [Questura e ISTAT](../adempimenti/questura-e-istat.md) |
| *&lt;nome&gt; non è fra i nominativi del contratto* | È un avviso: l'entrata è registrata | Aggiungi la persona ai **Nominativi**, se serve |
| *&lt;nome&gt; è fra i nominativi del contratto, ma in un altro periodo* | Come sopra | Correggi il periodo del nominativo |
| *Nella piazzola ora ci sono &lt;n&gt; persone e il contratto ne ammette &lt;n&gt;: se paga, aggiungi l'extra «persona fuori contratto»* | Sono più del massimo. L'entrata è registrata | **Aggiungi l’extra** oppure **Non addebitare** |
| *&lt;nome&gt; è già in piazzola.* | La persona è già entrata | Nulla |
| *Dal &lt;data&gt; il contratto cambia piazzola: fino ad allora l'uscita è prevista per quel giorno. Quando passano nell'altra registra l'uscita e il nuovo ingresso* | Il contratto ha un cambio già in programma | Quel giorno fai uscire e rientrare le persone |
| *&lt;nome&gt; è entrato il &lt;data&gt;: non può uscire prima* | Le date sono invertite | Correggi il giorno |
| *I conteggi dei giorni già chiusi non cambiano da soli: per &lt;giorni&gt; rifai la chiusura* | Hai registrato in ritardo un'uscita | Rifai quelle chiusure da [Questura e ISTAT](../adempimenti/questura-e-istat.md) |
| *&lt;nome&gt; non ha la data di nascita e l'imposta di soggiorno gli è contata per intero, anche se è un bambino* | Non si sa l'età | Scrivi la data nella schedina |
| *La tipologia &lt;codice&gt; non ha l'addebito dell'imposta di soggiorno: completala nella struttura, l'imposta non è stata addebitata* | Manca un dato della categoria | Completala in [Camere e tipologie](../configurazione/camere-e-tipologie.md) |
| *Le presenze non si sono potute rileggere: &lt;motivo&gt;* | Il servizio non ha risposto | Premi **Rileggi** |

## Note

- Chi esce e rientra lo stesso giorno continua il conteggio delle notti consecutive dell'imposta.
- Se l'imposta è già in un documento e poi correggi un'uscita, il conto aggiunge la differenza, anche negativa.
- L'arrivo di una presenza non ha un conto suo: tutto va nel conto del contratto.
- In un **Rimessaggio** non entra nessuno: c'è solo il mezzo.

## Vedi anche

- [Contratto](contratto.md)
- [Conto e partenza](conto-e-partenza.md)
- [Contatore della corrente](contatore-corrente.md)
- [Questura e ISTAT](../adempimenti/questura-e-istat.md)
