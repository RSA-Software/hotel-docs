---
title: Questura e ISTAT
description: "Schedine P.S., file per Alloggiati Web, chiusura del giorno, registro P.S. e modelli ISTAT."
percorso: Questura e ISTAT ▸ Questura e ISTAT
pagina: Questura.vue
---

# Questura e ISTAT

Gli adempimenti di ogni giorno in quattro passi: completare le schedine, comunicarle alla Questura, chiudere il giorno, preparare i dati ISTAT.

!!! info "In sintesi"

    - **Dove si trova:** Questura e ISTAT ▸ **Questura e ISTAT**
    - **Quando si usa:** ogni giorno, a check-in finiti; a inizio mese per il C59

---

## A cosa serve

Ieri sono arrivate sei famiglie. Apri il giorno di ieri: il primo passo dice che a una schedina manca il documento. La
completi, scarichi il file per il portale della Polizia e chiudi il giorno. Il programma numera il registro P.S.,
conta arrivati e partiti e scrive i dati per l'ISTAT.

Se l'invio diretto ai portali è configurato, le schedine partono da [Invii ai portali](invii-ai-portali.md) e il file non serve.

## Prima di cominciare

- Gli ospiti devono avere la schedina: si compila nella [Scheda dell'arrivo](../front-office/arrivo.md).
- Nei dati della [ditta](../configurazione/ditte.md) servono il codice della nazione e, per il file telematico, il codice della struttura.
- Comuni e nazioni devono avere i codici della Questura e dell'ISTAT: [Comuni](../configurazione/comuni.md), [Nazionalità](../configurazione/nazionalita.md).

## La schermata

![Questura e ISTAT](../assets/img/adempimenti/questura-e-istat.png)

- **Barra in alto**: il giorno e i comandi. Sotto, il **Settore**: Tutti, Hotel o Campeggio.
- **I quattro passi**, ciascuno con lo stato **Fatto**, **Da fare**, **Dopo** o **Da verificare** e il suo pulsante.
- **Schedine ferme**: compare quando una schedina non può partire, di qualunque giorno: manca un dato o è stata rifiutata. **Completa** apre l'arrivo: vedi
  [Invii ai portali](invii-ai-portali.md).
- **Schedine di &lt;giorno&gt;**: l'elenco delle schedine. Un doppio clic apre l'arrivo.

### Il dialogo Chiusura del giorno

Mostra i conteggi prima di scriverli: per ogni settore i presenti di ieri, arrivati, partiti e presenti stanotte, poi le provenienze e gli avvisi.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Schedine** | quante sono complete sul totale |
| **Alloggiati Web** | tutte le schedine del giorno, qualunque **Settore** sia scelto. È **Fatto** solo quando risultano inviate al portale |
| **Chiusura del giorno** | i presenti nella notte; a giorno chiuso, i numeri del registro P.S. |
| **ISTAT** | gli arrivi del mese contati per il C59 |
| **Pronta** | la schedina ha tutti i dati |
| *Manca &lt;cosa&gt;* | il primo dato mancante della schedina |
| *Adulto 2, senza nome*, *&lt;nome&gt;: manca &lt;cosa&gt;* | chi manca nella schedina di quella famiglia: l'invio automatico aspetta |
| **Nel registro** | il giorno è chiuso: la schedina non si modifica più |
| **Fuori dal registro** | completata dopo la chiusura del giorno: si può inviare e ancora correggere. Per metterla nel registro elimina la chiusura e rifalla |
| **Presenti ieri** | nel dialogo di chiusura; proposto dalla chiusura precedente, si può correggere |
| **Moduli ISTAT** | i numeri dei moduli del giorno |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Completa la prima** | apre l'arrivo della prima schedina incompleta |
| **Stampa schedine** | stampa le schedine da un numero a un altro |
| **Registro P.S.** | stampa il registro di un periodo, con tutti gli ospiti o i soli intestatari |
| **Alloggiati Web**, **Scarica il file** | scaricano il file da caricare sul portale della Polizia |
| **Chiudi il giorno** | apre il dialogo di chiusura |
| **Stampa la chiusura** | stampa la chiusura del giorno aperto |
| **Riepilogo C59** | calcola il riepilogo mensile |
| **Altri ▸ Stampa una chiusura** | stampa la chiusura di un altro giorno |
| **Altri ▸ Stampa il modello ISTAT** | stampa il modello di un giorno chiuso |
| **Altri ▸ Riepilogo delle chiusure** | stampa le chiusure di un periodo |
| **Altri ▸ Elimina l'ultima chiusura** | riapre l'ultimo giorno chiuso |
| **Altri ▸ Riepilogo presenze** | stampa le presenze, con filtri per agenzia, nazionalità e trattamento |
| **Altri ▸ Riepilogo mensile ISTAT C59** | come **Riepilogo C59** |
| **Altri ▸ File telematico ISTAT** | scarica il file di un giorno chiuso |
| **Altri ▸ Invii ai portali** | apre [Invii ai portali](invii-ai-portali.md) |

## Come si fa

### Comunicare le schedine con il file

1. Scegli il giorno di arrivo.
2. Se ci sono schedine incomplete, premi **Completa la prima** e aggiungi i dati che mancano.
3. Premi **Scarica il file**.
4. Se compaiono avvisi, annulla e correggi: il portale rifiuta le righe incomplete.
5. Carica il file sul portale Alloggiati Web entro 24 ore dall'arrivo.

### Chiudere il giorno

1. Scegli il giorno da chiudere, di norma quello dopo l'ultima chiusura.
2. Premi **Chiudi il giorno**.
3. Controlla i conteggi e gli avvisi; se è la prima chiusura, scrivi i **Presenti ieri**.
4. Premi **Chiudi il giorno** (++f2++).
5. Alla domanda *Stampare il modello ISTAT?* premi **Stampa** se ti serve.
6. La chiusura risulta **Fatto** e le schedine **Nel registro**.

!!! warning "Dopo la chiusura le schedine complete non si modificano"

    Un ospite senza schedina, o con una schedina senza provenienza, non entra nel registro né nei conteggi ISTAT: completa le schedine
    prima di chiudere. Se lo fai dopo, la schedina si può inviare alla Questura, ma per contare l'ospite devi eliminare la chiusura e rifarla.

### Correggere un giorno appena chiuso

1. Premi **Altri ▸ Elimina l'ultima chiusura**.
2. Controlla la data e premi **Sì, procedi**.
3. Correggi gli arrivi o le schedine.
4. Chiudi di nuovo il giorno: gli arrivati riprendono la numerazione del registro.

### Preparare il C59 del mese

1. Premi **Riepilogo C59**.
2. Scegli **Mese** e **Anno** e premi **Calcola**.
3. Controlla italiani per regione e stranieri per paese.
4. Se c'è l'elenco *Non contati (&lt;n&gt;)*, completa i dati degli ospiti indicati e ricalcola.
5. Premi **Stampa**, che si attiva quando tutte le schedine sono contate.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna schedina registrata per questo giorno.* | non ci sono arrivi con schedina | controlla il giorno e il settore |
| *La schedina non è legata a un arrivo.* | l'arrivo della schedina non c'è più | controlla la schedina con l'assistenza |
| *Nessun invio registrato: se hai caricato il file a mano sul portale, è a posto.* | il giorno è chiuso e il programma non ha inviato le schedine: il passo è **Da verificare** | controlla sul portale che il file sia stato caricato |
| *Inviate &lt;n&gt;, le altre no: guarda «Invii ai portali».* | solo una parte delle schedine è arrivata al portale | completa l'invio da [Invii ai portali](invii-ai-portali.md) |
| *Nessuna schedina da inviare per il &lt;data&gt;* | tutte le schedine sono escluse o assenti | controlla il giorno |
| *Alloggiati Web: &lt;n&gt; avvisi* | il file ha dati mancanti o senza il codice della Questura | correggi le schedine; **Scarica lo stesso** produce comunque il file |
| *&lt;alloggio&gt;, arrivo n. &lt;n&gt;/&lt;anno&gt;: &lt;chi manca&gt;. Chi manca non è nel file: va aggiunto a mano sul portale* | in quella camera c'è una persona senza nome o con un dato mancante | annulla e completa l'arrivo; se scarichi lo stesso, aggiungila sul portale |
| *&lt;n&gt; schedine sono di strutture con un altro CIN: non sono in questo file, vanno inviate con le loro utenze* | hai più strutture | inviale da [Invii ai portali](invii-ai-portali.md) |
| *Il &lt;data&gt; non è ancora finito: non si chiude un giorno futuro* | la data è nel futuro | scegli un giorno fino a oggi |
| *Il &lt;data&gt; è già chiuso: l'ultima chiusura è del &lt;data&gt;* | il giorno è già stato chiuso o saltato | nessuna azione |
| *Saltato: l'ultima chiusura è del &lt;data&gt;.* | hai chiuso un giorno successivo | vedi le Note |
| *Non è il giorno dopo l'ultima chiusura (&lt;data&gt;): i giorni in mezzo restano senza chiusura* | stai saltando dei giorni | annulla e chiudi prima i giorni mancanti |
| *&lt;n&gt; ospiti arrivati senza schedina: non entrano nel registro né nei conteggi* | mancano delle schedine | annulla, completa gli arrivi e riprova |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt; in camera &lt;numero&gt;: l'ospite n. &lt;n&gt; non ha ancora un nome e l'imposta di soggiorno gli è contata per intero. Scrivi nome e data di nascita nella sua schedina, dalla scheda dell'arrivo* | in quella camera c'è una persona senza nome; la chiusura si può fare lo stesso | annulla, completa l'arrivo e riprova; se è un bambino, senza la data di nascita paga l'imposta |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt; in camera &lt;numero&gt;: &lt;nome&gt; non ha la data di nascita e l'imposta di soggiorno gli è contata per intero, anche se è un bambino. Scrivila nella sua schedina, dalla scheda dell'arrivo* | è registrato come ragazzo, bambino o infant, ma senza la data il programma non sa se è esente | annulla, scrivi la data e riprova |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt; in camera &lt;numero&gt;: la tipologia della camera manca o non è in archivio, e serve all'imposta di soggiorno. Correggila nell'arrivo e riprova* | la chiusura si è fermata su quell'arrivo e non ha scritto niente | scegli la **Tipologia** nell'[arrivo](../front-office/arrivo.md), salva e ripeti la chiusura |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt;, &lt;nome&gt;: la schedina non è completa, manca &lt;cosa&gt;. Resta fuori dal registro e dai conteggi: completala prima di chiudere* | alla schedina manca anche la provenienza | annulla, completa l'arrivo e riprova |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt;, &lt;nome&gt;: la schedina non è completa, manca &lt;cosa&gt;. Completala prima di chiudere: finché manca non parte per la Questura* | l'ospite è contato, ma la sua schedina è ferma | annulla, completa l'arrivo e riprova |
| *Arrivo n. &lt;n&gt;/&lt;anno&gt;, &lt;nome&gt;: parte senza provenienza, manca lo stato di residenza nella schedina. È fra i partiti ma non nel dettaglio ISTAT* | all'arrivo era stato contato senza provenienza | completa la schedina e rifai la chiusura |
| *&lt;n&gt; ospiti partono senza numero di registro P.S. (schedina fatta dopo la chiusura dell'arrivo): non contano fra i partiti* | la schedina è stata fatta tardi | controlla i **Presenti ieri** |
| *Il codice nazione (ISO) della ditta non è impostato: la chiusura non distingue italiani e stranieri* | manca un dato della ditta | completalo in [Ditte](../configurazione/ditte.md) |
| *Spostare la partenza dell'arrivo camping n. &lt;n&gt;/&lt;anno&gt; al &lt;data&gt; non è possibile (&lt;motivo&gt;). Se è partito registra la partenza, altrimenti togli «La partenza segue le chiusure» dall'arrivo; poi rifai la chiusura* | una partenza mobile non trova posto: la piazzola è già di altri | se è andato via fai il check-out dal [conto](../front-office/conto-e-partenza.md); se resta togli **La partenza segue le chiusure** nell'[arrivo](../front-office/arrivi-camping.md), o cambia piazzola con [Sostituzione piazzola](../front-office/sostituzione-piazzola.md) |
| *Il &lt;data&gt; non è chiuso.* | il modello ISTAT vuole un giorno chiuso | chiudi il giorno o cambia data |
| *Non c'è nessuna chiusura del giorno.* | non hai mai chiuso un giorno | nessuna azione |
| *Manca il codice della struttura nei dati della ditta* | serve per il file telematico | completalo in [Ditte](../configurazione/ditte.md) |
| *Nessun arrivo o partenza nella chiusura del &lt;data&gt; per il settore scelto* | il giorno non ha movimenti | cambia settore o giorno |
| *La data finale è prima di quella iniziale.* | le date della stampa sono invertite | correggi il periodo |

## Note

- La chiusura numera il registro P.S. degli arrivati, scrive i conteggi ISTAT, rifà gli addebiti automatici del giorno e sposta in avanti le partenze mobili del campeggio.
- Si elimina solo l'ultima chiusura. Un giorno saltato si può chiudere solo eliminando, una alla volta, le chiusure successive. Eliminare una chiusura non riporta indietro le partenze mobili già spostate.
- Il programma sa solo degli invii fatti da [Invii ai portali](invii-ai-portali.md): un file caricato a mano sul portale non lo vede.
- Il **Settore** filtra ciò che vedi, non il file per Alloggiati Web, che contiene sempre tutte le schedine del giorno della struttura principale.
- Il C59 riguarda la struttura principale; conta l'intero soggiorno nel mese di arrivo.

## Vedi anche

- [Invii ai portali](invii-ai-portali.md)
- [Scheda dell'arrivo](../front-office/arrivo.md)
- [Aggiorna partenze](../front-office/aggiorna-partenze.md)
- [Strutture e accessi](../configurazione/strutture-e-accessi.md)
