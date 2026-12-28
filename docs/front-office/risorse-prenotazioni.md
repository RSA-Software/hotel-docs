---
title: Prenotazioni risorse
description: "L'elenco delle prenotazioni di ombrelloni, campi e sale, e i campi della prenotazione."
percorso: Risorse ▸ Prenotazioni
pagina: risorse/Prenotazioni.vue
---

# Prenotazioni risorse

L'elenco di chi ha prenotato, con quelle da incassare e quelle da spostare. Qui trovi anche la spiegazione di ogni campo della prenotazione,
che è uguale su mappa, planning ed elenco.

!!! info "In sintesi"

    - **Dove si trova:** Risorse ▸ **Prenotazioni**
    - **Quando si usa:** per ritrovare una prenotazione, incassare gli esterni e sistemare chi ha un posto fuori servizio

---

## A cosa serve

Un cliente chiama e dice solo il cognome. Lo scrivi nella ricerca e trovi la sua prenotazione. Se l'ombrellone 23 si è rotto,
in **Da spostare** vedi chi va avvisato.

## Prima di cominciare

- Serve almeno una categoria con le sue risorse: vedi [Risorse prenotabili](../configurazione/risorse.md).

## La schermata

![Prenotazioni risorse](../assets/img/front-office/risorse-prenotazioni.png)

In alto il periodo e la ricerca, sotto le quattro viste con il numero di prenotazioni e le categorie, poi l'elenco. Un clic su una riga apre la prenotazione di lato.

## Campi e indicatori

### L'elenco

| Elemento | Descrizione |
|---|---|
| **Confermate** | Quelle con almeno un giorno nel periodo |
| **Da incassare** | Gli esterni confermati senza ricevuta né fattura, di qualunque data, con il totale |
| **Da spostare** | Quelle che da oggi in poi sono su un posto fuori servizio, di qualunque data |
| **Annullate** | Annullate e *Non si è presentato*, nel periodo |
| *Nome, camera, telefono o numero* | Restringe l'elenco |
| Colonna **Stato** | Per gli esterni dice *Da incassare*, *Con ricevuta* o *Con fattura* |

### La prenotazione

| Elemento | Descrizione |
|---|---|
| **Per chi** | Cognome o camera di un ospite, oppure il nome di un esterno |
| **Dal**, **Al** | I giorni. Un ospite può prenotare dall'arrivo alla partenza, compresi tutti e due |
| **Dalle**, **Alle** | L'orario, per ciò che si prenota a ore |
| **Orario** | La fascia della giornata, se la categoria ne ha |
| **Persone** | Quante persone usano la risorsa |
| **Telefono**, **Email** | Solo per gli esterni il telefono; l'email è in *Note, prezzo a mano e altro* |
| **Extra** | Le cose in più, per esempio un lettino: scegli quante con **+** e **-** |
| **Prezzo a mano, in tutto** | Sostituisce il prezzo del listino per tutta la prenotazione. Gli extra restano a parte |
| **Note** | Si leggono anche sul foglio del giorno |
| Riquadro della ricevuta o della fattura | Compare quando un esterno ha il suo documento: numero, data, importo e se è *pagata*, *da incassare* o *annullata* |
| **Totale** | Si aggiorna mentre scrivi. *non calcolabile* vuol dire che manca una tariffa |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Prenota**, **Salva le modifiche** (++f2++) | Registra |
| **Per tutto il soggiorno** | Mette le date di arrivo e partenza dell'ospite |
| **Fai pagare** | Solo per gli esterni: apre scontrino o fattura |
| **Apri il PDF**, **Annulla**, **Elimina** | Nel riquadro del documento di un esterno |
| **Scrivi il prezzo a mano** | Compare quando il prezzo non si calcola |
| **Sposta** | Scegli il posto da cambiare: si apre la [Mappa](risorse-mappa.md) per toccare quello nuovo |
| **Non si è presentato** | Libera il posto. C'è dal primo giorno in poi |
| **Annulla la prenotazione** | Libera il posto, dopo conferma |
| **Riprendi la prenotazione** | Rimette in vita una annullata, se i posti sono ancora liberi |

## Come si fa

### Far pagare un esterno

Chi alloggia in hotel paga con il conto della camera. Un esterno paga da qui:

1. Apri la sua prenotazione, anche da **Da incassare**.
2. Premi **Fai pagare**.
3. Lascia **Scontrino**, oppure scegli **Fattura** e indica l'**Intestatario**.
4. Se non paga in contanti scegli il **Pagamento**.
5. Premi **Stampa lo scontrino** o **Emetti la fattura** e conferma.

![Far pagare un esterno](../assets/img/front-office/risorse-prenotazioni-paga.png)

**Incasso in prima nota** registra da solo l'incasso. Con un pagamento a termine, come un bonifico, si spegne: la fattura resta da incassare e la
trovi nello scadenzario. Lo scontrino si può fare solo se il cliente paga subito.

Le fatture emesse da qui sono fatture come le altre: si inviano da [Fatture elettroniche attive](../adempimenti/fatture-attive.md).

### Correggere una prenotazione già pagata

1. Apri la prenotazione: in alto c'è il riquadro con la ricevuta o la fattura.
2. Premi **Elimina** e conferma. Se era già incassata, il programma ti dice quale movimento resta in prima nota.
3. Correggi la prenotazione, salva e premi di nuovo **Fai pagare**.

Con **Annulla** il documento resta in archivio come annullato e la prenotazione gli rimane legata.

### Sistemare chi ha un posto fuori servizio

1. Premi **Da spostare**.
2. Apri la prenotazione: in alto leggi quale posto non si può usare.
3. In **Sposta** premi quel numero e tocca un posto libero sulla mappa.
4. Premi **Salva le modifiche**: la prenotazione esce dall'elenco.

### Annullare una prenotazione

1. Apri la prenotazione.
2. Premi **Annulla la prenotazione** e conferma.
3. I posti tornano liberi e la prenotazione passa in **Annullate**.

### Quando il soggiorno cambia

Le risorse seguono la persona. Nella scheda dell'arrivo e in quella della prenotazione dell'hotel il riquadro **Risorse prenotate** le elenca
tutte: un clic apre quella che ti serve.

| Che cosa fai | Che cosa succede alle risorse |
|---|---|
| Check-in | Passano all'arrivo e gli importi entrano nel conto |
| Cambio di camera | Seguono l'ospite, con gli importi e con i giorni già passati nella camera di prima |
| Partenza anticipata o date spostate, anche dal portale | Restano come sono: il programma ti dice quali giorni sono rimasti fuori e ti chiede se liberarli |
| Contratto di piazzola: uscita di una persona o disdetta | Restano come sono: il programma ti dice quali giorni sono rimasti fuori, e li togli in **Risorse**, **Prenotazioni** |
| Soggiorno più lungo | Se sono libere, **Prolunga** le porta fino all'ultima notte, con la spesa in più scritta sul pulsante |
| Prenotazione annullata, scaduta o non arrivata | Si annullano e i posti tornano liberi |
| Arrivo eliminato | Tornano alla prenotazione dell'hotel e gli importi escono dal conto |

Per liberare i giorni rimasti fuori:

1. Apri la scheda dell'arrivo o della prenotazione.
2. In **Risorse prenotate**, accanto a *Fuori dal soggiorno*, premi **Libera**.
3. Controlla i giorni e conferma: escono dalla prenotazione e dal conto.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *&lt;Risorsa&gt; è già di &lt;nome&gt; il &lt;data&gt;* | Qualcuno l'ha presa, anche un attimo prima di te | Scegli un altro posto o un altro giorno |
| *&lt;Risorsa&gt; è fuori servizio il &lt;data&gt;* | È stata segnata come non utilizzabile | Scegli un altro posto |
| *&lt;Categoria&gt;: chiusi il &lt;data&gt;, si prenota dal &lt;giorno&gt; al &lt;giorno&gt;* | La data è fuori dalla stagione | Cambia data |
| *&lt;Risorsa&gt; si prenota dalle &lt;ora&gt; alle &lt;ora&gt;* | L'orario è fuori dall'apertura | Cambia orario |
| *Il &lt;data&gt; è fuori dal soggiorno, che va dal &lt;data&gt; al &lt;data&gt;* | L'ospite non è in hotel quel giorno | Correggi le date |
| *L'ospite è già partito il &lt;data&gt;* | Il soggiorno è finito | Se torna solo per la spiaggia, prenota come esterno |
| *L'ospite ha cambiato camera: cercalo di nuovo* | Il soggiorno è passato a un'altra camera | Cerca di nuovo il cognome |
| *&lt;Categoria&gt;: possono prenotare solo gli ospiti dell'hotel* | La categoria è riservata | Scegli l'ospite dall'elenco |
| *&lt;Categoria&gt;: possono prenotare solo gli esterni* | La categoria è riservata | Scrivi il nome di un esterno |
| *&lt;Categoria&gt;: al massimo &lt;numero&gt; persone* | Le persone superano i posti di quel giorno, contati su tutto quello che hai scelto: un ombrellone da 2 e un lettino da 1 bastano per 3 | Aggiungi una risorsa o riduci le persone |
| *Manca la tariffa di &lt;Categoria&gt; per &lt;giorno&gt;* | Il listino non copre quel giorno | Premi **Scrivi il prezzo a mano**, o completa i [prezzi](../configurazione/risorse-tariffe.md) |
| *La prenotazione è nella &lt;ricevuta o fattura&gt; n. &lt;numero&gt; del &lt;data&gt;: elimina prima quella* | Vuoi cambiare o annullare una prenotazione che ha già il suo documento | Elimina il documento, poi correggi |
| *Lo scontrino si emette solo se si incassa subito: accendi «Incasso in prima nota», oppure emetti una fattura.* | Hai tolto l'incasso | Riaccendilo, o passa a **Fattura** |
| *Lo scontrino si emette solo se si incassa subito: scegli contanti, carta o assegno, oppure emetti una fattura.* | Il pagamento scelto è a termine | Cambia pagamento, o passa a **Fattura** |
| *Scegli l’intestatario della fattura.* | Manca il cliente | Indicalo in **Intestatario** |
| *La cassa non ha confermato lo scontrino* | Il registratore non ha risposto | Guarda la cassa: se lo scontrino c'è premi **È uscito, registralo**, altrimenti **Non è uscito** e riprova |
| *Ricevuta già incassata* | Annulli o elimini un documento pagato | Leggi quale movimento resta in prima nota. Se restituisci i soldi, toglilo a mano |
| *La prenotazione è gratis: non c'è niente da pagare* | Il totale è zero | Niente da fare |
| *La prenotazione è stata modificata da un altro utente: riaprila e riscrivi le tue modifiche* | Un collega ha salvato prima di te | Chiudi, riapri e ripeti la modifica |
| *&lt;Risorsa&gt; resta prenotato fuori dal soggiorno per &lt;numero&gt; giorni, dal &lt;data&gt; al &lt;data&gt;. Si vedono in «Risorse prenotate», nella scheda* | Hai cambiato le date del soggiorno | Premi **Libera**, oppure lasciale se l'ospite torna per la spiaggia |
| *&lt;Risorsa&gt; resta prenotato fuori dal soggiorno il &lt;data&gt;. Si vede in Risorse, Prenotazioni* | Una persona è uscita prima, o il contratto di piazzola è stato disdetto | Apri la prenotazione in **Risorse**, **Prenotazioni** e togli quei giorni |
| *Le risorse finiscono con la partenza di prima (&lt;risorse&gt;). Si vedono in «Risorse prenotate», nella scheda, e da lì si prolungano* | Il soggiorno si è allungato | Apri la scheda e premi **Prolunga** |
| *Liberare i giorni fuori dal soggiorno?* | Stai per togliere i giorni elencati | Conferma con **Libera** |
| *&lt;Risorsa&gt; del &lt;data&gt; è già in un documento: resta prenotato finché non elimini quello* | Quel giorno è già in una fattura o in uno scontrino | Elimina prima il documento |
| *Intanto le prenotazioni sono cambiate: controlla di nuovo quali giorni sono fuori dal soggiorno* | Un collega le ha modificate | Ricontrolla l'elenco e premi di nuovo **Libera** |
| *Annullata anche la prenotazione di &lt;risorse&gt;* | La prenotazione dell'hotel non è più attiva | Niente: i posti sono di nuovo liberi |
| *L'arrivo ha delle risorse prenotate (&lt;risorse&gt;): annullale prima* | Elimini un arrivo che non viene da una prenotazione | Annulla le risorse, poi elimina l'arrivo |
| *Quello che hai scritto non è ancora salvato.* | Stai lasciando una prenotazione non registrata | Premi **Lascia** per rinunciare, altrimenti torna e salva |

## Note

- Se in hotel c'è qualcuno con lo stesso cognome, scegli l'ospite dall'elenco oppure **Nessuno di questi: è un esterno**. Finché non scegli non si può prenotare.
- Se cambi una prenotazione già fatta, i giorni che non tocchi tengono il prezzo di allora, anche se il listino è cambiato. Se sposti tutta la prenotazione in giorni che costano uguale, il prezzo la segue.
- Una prenotazione annullata non si cancella: resta in **Annullate**.
- Le risorse non contano come camere: non cambiano occupazione, presenze, schedine e imposta di soggiorno.

## Vedi anche

- [Mappa risorse](risorse-mappa.md)
- [Planning risorse](risorse-planning.md)
- [Prezzi delle risorse](../configurazione/risorse-tariffe.md)
