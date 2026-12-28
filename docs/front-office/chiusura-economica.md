---
title: Chiusura economica
description: "Fissa la produzione e gli incassi di ogni giorno, senza toccare i conti."
percorso: Statistiche ▸ Chiusura economica
pagina: ChiusuraEconomica.vue
---

# Chiusura economica

Fissa nella main courante la produzione e gli incassi di ogni giorno, così i numeri di una giornata chiusa non cambiano più.

!!! info "In sintesi"

    - **Dove si trova:** Statistiche ▸ **Chiusura economica**
    - **Quando si usa:** una volta al giorno, a giornata finita; meglio se la fa il programma di notte

---

## A cosa serve

Oggi correggi il conto di una camera di lunedì. Senza chiusura la produzione di lunedì cambia, e non coincide più con il
foglio che hai già consegnato. Con la chiusura lunedì resta com'era e la differenza entra come rettifica nella giornata che
si chiude dopo.

La chiusura non modifica prezzi, addebiti manuali e documenti. Aggiorna le righe automatiche dei conti, come fa l'apertura del conto.

## Prima di cominciare

- Per chiudere, cambiare le impostazioni e scegliere le nature serve il permesso **Struttura dell'hotel**: vedi [Permessi](../configurazione/permessi.md). Senza, la schermata si guarda soltanto.
- L'archivio deve essere su PostgreSQL.
- Conferma la natura delle voci **prima** della prima chiusura: vale da quel momento in avanti, le giornate già chiuse non cambiano.

## La schermata

![Chiusura economica](../assets/img/front-office/chiusura-economica.png)

A sinistra la chiusura automatica, il riepilogo e il pulsante per chiudere. A destra due schede: **Giornate**, con le giornate
chiuse, e **Natura delle voci**, dove dici che cosa è ogni [voce di addebito](../configurazione/voci-di-addebito.md).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Chiudi da sola ogni notte** | Se è spuntata, il programma chiude da solo il giorno appena finito |
| **Dalle ore** | L'ora da cui parte la chiusura della notte, da 0 a 12 |
| **Chiuso fino al** | L'ultima giornata chiusa, oppure *mai* |
| **Voci da confermare** | Quante voci hanno una natura proposta e non ancora confermata |
| **Voci senza natura** | Quante voci non hanno né natura né proposta: contano nella produzione, senza sapere in quale colonna |
| **Chiusa** | **Di notte**, **A mano**, **Recuperata** (un giorno rimasto indietro) o **Apertura** (la prima) |
| **Produzione**, **Incassi** | I totali della giornata, comprese le rettifiche dei giorni prima |
| **Da controllare** | Quanti conti o voci hanno un avviso |
| **Natura** | **Camera**, **Pasti**, **Extra**, **Imposta di soggiorno**, **Sconto**, **Incasso**, **Caparra** o **Non indicata** |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Chiudi fino a ieri** | Chiude in ordine tutte le giornate che mancano, fino a ieri |
| **Conferma tutte** | Conferma in una volta le nature proposte |
| **Aggiorna** | Rilegge le giornate e le voci |
| **Excel** | Esporta l'elenco delle giornate |

## Come si fa

### Cominciare

1. Clicca sulla scheda **Natura delle voci** e controlla le proposte.
2. Correggi quelle sbagliate e scegli una natura per le voci **Non indicata**.
3. Premi **Conferma tutte**.
4. Premi **Chiudi fino a ieri**, poi **Apri**.
5. Nell'elenco compare la giornata di ieri, con **Apertura**. Raccoglie i conti fino a quel giorno e non ha produzione né incassi.
6. Spunta **Chiudi da sola ogni notte** e scegli l'ora.

### Vedere che cosa controllare

1. Clicca sulla scheda **Giornate**.
2. Fai doppio clic su una giornata con un numero in **Da controllare**.
3. Leggi gli avvisi: dicono quale arrivo guardare e perché.
4. Sistema il conto. Alla chiusura successiva la differenza entra come rettifica.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *&lt;n&gt; voci hanno una proposta da confermare* | Il programma propone una natura, ma vale solo dopo la conferma | Controlla e premi **Conferma tutte** |
| *Il trattamento &lt;codice&gt; comprende i pasti ma ha tutto il prezzo su una voce sola: camera e pasti non si potranno distinguere* | In [Trattamenti](../configurazione/trattamenti.md) il prezzo non è diviso fra più voci | Dividi il prezzo fra camera e pasti, se ti serve distinguerli |
| *Ci sono &lt;n&gt; conti o voci da controllare: doppio clic sulla giornata.* | Alcuni conti hanno un avviso | Fai doppio clic sulla giornata |
| *Arrivo n. &lt;numero&gt;/&lt;anno&gt;: Il conto non è stato ricalcolato: &lt;motivo&gt;* | Manca un prezzo o un dato: il conto resta fuori da questa giornata | Correggi quanto indicato: il conto rientra alla chiusura successiva |
| *La chiusura della notte comincia dopo l’apertura: premi «Chiudi fino a ieri».* | Hai spuntato **Chiudi da sola ogni notte** ma la main courante non è ancora aperta | Fai la prima chiusura a mano: da lì in poi il programma chiude da solo |
| *Arrivo n. &lt;numero&gt;/&lt;anno&gt;: la voce &lt;codice&gt; ha la data del &lt;data&gt; e resta fuori dalla chiusura* | L'addebito ha una data lontana più di un anno dal soggiorno, o non ha la data | Correggi la data dell'addebito nel conto |
| *Il &lt;data&gt; non è ancora finito* | Si chiudono solo le giornate passate | Aspetta domani |
| *Il &lt;data&gt; è già chiuso* | La giornata è stata chiusa anche da un altro posto | Premi **Aggiorna** |
| *La chiusura del &lt;data&gt; non torna con i conti e non è stata scritta. Arrivi: &lt;elenco&gt;. Segnalalo all'assistenza* | Il controllo finale ha trovato una differenza | Non è stato scritto niente: chiama l'assistenza con i numeri indicati |
| *La chiusura economica si fa solo con l'archivio su PostgreSQL* | L'archivio è di un altro tipo | Chiama l'assistenza |
| *L'arrivo n. &lt;numero&gt;/&lt;anno&gt; è nella main courante e non si elimina: porta il conto a zero* | L'arrivo è in una giornata chiusa | Togli gli addebiti dal conto invece di eliminare l'arrivo |

## Note

!!! warning "Una giornata chiusa non si riapre"

    Quello che cambia dopo entra come rettifica nella prima giornata che si chiude.

- Se cambi le percentuali o le voci di un [trattamento](../configurazione/trattamenti.md), la divisione nuova fra camera e pasti vale per le notti ancora da chiudere: quelle già chiuse restano divise com'erano.
- La prima chiusura si fa sempre a mano: la spunta da sola non apre la main courante.
- Se il programma resta spento qualche notte, alla ripartenza chiude da solo i giorni mancanti, che compaiono come **Recuperata**.
- Se qualcuno sta lavorando su un conto proprio in quel momento, il conto si salta e rientra alla chiusura successiva.
- La chiusura economica non è quella per la polizia e l'ISTAT: quella si fa da [Questura e ISTAT](../adempimenti/questura-e-istat.md). Anche se arriva in ritardo, la produzione delle notti già chiuse resta giusta.

## Vedi anche

- [Statistiche](statistiche.md)
- [Voci di addebito](../configurazione/voci-di-addebito.md)
- [Trattamenti](../configurazione/trattamenti.md)
- [Permessi](../configurazione/permessi.md)
