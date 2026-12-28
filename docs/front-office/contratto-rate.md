---
title: Rate di un contratto
description: "Il piano delle rate di un contratto stagionale, la fattura o lo scontrino di ogni rata e che cosa fare se il documento si annulla."
percorso: Prenotazioni ▸ Contratti stagionali ▸ Contratto ▸ Rate
pagina: RateContratto.vue
---

# Rate di un contratto

Il riquadro **Rate** della scheda del [contratto](contratto.md): quanto si paga, quando, e con quale documento.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ Contratti stagionali ▸ **Contratto**, in fondo alla pagina **Contratto e rate**
    - **Quando si usa:** dopo aver salvato il contratto, per dividere il prezzo, e a ogni scadenza, per emettere il documento

---

## A cosa serve

Il contratto costa 2.400 € e il cliente paga in quattro volte. Fai il piano: 600 € il 1° marzo, poi ogni tre mesi. A ogni scadenza premi **Emetti documento** sulla rata e
scegli fattura o scontrino. La somma delle rate è sempre il totale del contratto.

## Prima di cominciare

- Il contratto deve essere salvato. Per emettere i documenti deve essere anche attivo.
- Serve la [voce di addebito](../configurazione/voci-di-addebito.md) della rata: da lì viene l'IVA. Se il prezzo viene dal listino c'è già.
- Per la fattura l'intestatario deve essere in [Clienti](../configurazione/clienti.md).

## La schermata

![Rate di un contratto](../assets/img/front-office/contratto-rate.png)

Una riga per rata, con sotto quanto è fatturato e quanto no. Premendo **Emetti documento** si apre il riquadro *Documento della rata*.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Rata**, **Scadenza**, **Importo** | Le rate, in ordine di scadenza |
| **Documento** | Il comando per emetterlo, oppure il documento già emesso: cliccalo per aprire il PDF |
| **Quante rate**, **La prima il**, **Poi ogni** | Il piano: numero, prima scadenza e distanza, da un mese a 12 |
| **Voce di addebito (dà l’IVA)** | *quella del listino*, o una scelta da te |
| **Intestatario** | A chi va la fattura. Per lo scontrino diventa **Cliente (facoltativo)** |
| **Pagamento** | Proposto dalla scheda del cliente |
| **Incasso in prima nota** | Registra l'incasso insieme al documento. È già accesa con i pagamenti immediati e la puoi togliere; con gli altri è spenta |

### Che cosa dice lo Stato

| Stato | Significato |
|---|---|
| *scade fra &lt;n&gt; giorni*, *scade domani*, *scade oggi* | Da fatturare |
| *scaduta da &lt;n&gt; giorni* | La scadenza è passata e il documento non c'è |
| *pagata* | Il documento è incassato per intero |
| *da incassare &lt;importo&gt;* | Il documento c'è: resta da incassare quella cifra, dalle [Scadenze](../adempimenti/scadenze.md) |
| *fatturata* | Il documento c'è, ma il programma non sa quanto è stato incassato |
| *annullata*, *stornata con la nota di credito n. &lt;numero&gt;* | Il documento non vale più: vedi sotto |
| *annullata dalla disdetta* | La rata non è più dovuta |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Fai il piano**, **Rifai il piano** | Divide in rate quello che non è ancora fatturato |
| **Dividi &lt;importo&gt;** | Calcola le rate |
| **Rata a mano** | Aggiunge una rata da scrivere |
| **Salva il piano**, **Annulla** | Registra il piano, o lascia tutto com'era |
| **Emetti documento** | Apre il riquadro per la fattura o lo scontrino |
| **Emetti la fattura**, **Stampa lo scontrino** | Emette, dopo una conferma |
| **Rimetti da fatturare** | Compare se il documento della rata è annullato o stornato |

## Come si fa

### Fare il piano

1. Premi **Fai il piano**.
2. Scrivi **Quante rate**, **La prima il** e **Poi ogni**.
3. Controlla la **Voce di addebito (dà l’IVA)**.
4. Premi **Dividi &lt;importo&gt;**: compaiono le rate. Gli eventuali centesimi vanno sull'ultima.
5. Se serve, cambia una scadenza o un importo, o aggiungi una **Rata a mano**.
6. Quando leggi *Le rate fanno &lt;importo&gt;* premi **Salva il piano**: compare *Piano delle rate salvato*.

Puoi rifarlo quando vuoi: **le rate già fatturate restano come sono** e si divide quello che manca.

### Emettere il documento di una rata

1. Premi **Emetti documento** sulla rata. Si può fare anche prima della scadenza.
2. Scegli **Fattura** o **Scontrino**.
3. Scegli l'**Intestatario** e controlla il **Pagamento**.
4. Premi **Emetti la fattura** o **Stampa lo scontrino** e conferma.
5. La rata porta il numero del documento e dice se è *pagata* o *da incassare*.

![Rate pagate e da incassare](../assets/img/front-office/contratto-rate-incassi.png)

Con contanti, carta, assegno o contrassegno **Incasso in prima nota** è già accesa e la rata nasce *pagata*. Se il cliente non ha ancora pagato scegli **Fattura** e togli la spunta: la rata resta *da incassare*. Con un bonifico, una rimessa diretta (anche a vista) o un pagamento a termine la spunta è spenta e la rata resta *da incassare* finché non incassi la scadenza. Le regole sono quelle del [conto](conto-e-partenza.md).

Lo **scontrino** si emette solo se incassi subito, con la spunta accesa: la cassa lo registra come pagato. In tutti gli altri casi emetti una fattura.

!!! warning "Il documento è definitivo"

    Porta la data di oggi, non quella della scadenza, ed è già emesso: non resta una bozza da correggere.

### Se annulli o storni il documento di una rata

1. Annulla il documento, oppure fai la nota di credito per tutto l'importo. Se era già incassato e restituisci i soldi, prima annulla l'incasso dalle [scadenze](../adempimenti/scadenze.md): altrimenti resta in prima nota.
2. Torna nel contratto: la rata dice che il documento è annullato o stornato, ma non è ancora da fatturare.
3. Premi **Rimetti da fatturare** e conferma.
4. Emetti il documento nuovo.

Dopo averla rimessa, il documento annullato **non si ripristina più**. La nota di credito non si può togliere finché c'è la fattura che storna.

Se invece **elimini** il documento, la rata torna da sola fra quelle da fatturare.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il piano delle rate si fa dopo aver salvato il contratto.* | Il contratto è nuovo | Premi **Salva** |
| *Il contratto non ha ancora il piano delle rate.* | Le rate non ci sono | Premi **Fai il piano** |
| *I documenti si emettono dopo aver attivato il contratto.* | È ancora una bozza | Premi **Attiva** |
| *Il contratto non ha le rate: i &lt;importo&gt; non compaiono fra quelli da fatturare finché non fai il piano* | Hai attivato o salvato un contratto senza rate | Fai il piano |
| *Le rate non fanno &lt;importo&gt;: mancano &lt;importo&gt;* (o *sono &lt;importo&gt; di troppo*) | La somma non torna | Correggi gli importi |
| *Scegli la voce di addebito delle rate: da lì viene l'aliquota IVA* | Il prezzo è scritto a mano e manca la voce | Scegli la **Voce di addebito** |
| *La scadenza del &lt;data&gt; è lontana dal contratto: va dal &lt;data&gt; al &lt;data&gt;* | Una scadenza è a più di un anno dal periodo | Correggi la data |
| *Prima salva o annulla il piano delle rate.* | Il piano è aperto | Finiscilo |
| *Prima emetti il documento della rata, o annulla.* | Il riquadro del documento è aperto | Emetti, o premi **Annulla** |
| *Scegli l’intestatario della fattura.* | Manca il cliente | Compila **Intestatario** |
| *Lo scontrino si emette solo se si incassa subito: scegli contanti, carta o assegno, oppure emetti una fattura.* | Con quel pagamento i soldi arrivano dopo, e la cassa darebbe lo scontrino per pagato | Cambia pagamento o scegli **Fattura** |
| *Lo scontrino si emette solo se si incassa subito: accendi «Incasso in prima nota», oppure emetti una fattura.* | La spunta è tolta | Se il cliente ha pagato accendila, altrimenti scegli **Fattura** |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | Il cliente o il pagamento scritto non corrisponde a niente in archivio. Non è stato emesso niente | Scegli con ++f4++, o svuota il campo |
| *Pagamento non trovato* | Il pagamento del documento non è più in archivio. Non è stato emesso niente | Scegline un altro, o ricrealo in [Pagamenti](../configurazione/pagamenti.md) |
| *Senza un pagamento non si crea la scadenza: il documento resta da incassare ma nello scadenzario non c'è* | Hai emesso una fattura senza scegliere il pagamento e senza la spunta | Quando arrivano i soldi registra l'incasso a mano in [prima nota](../adempimenti/prima-nota.md) |
| *Non riesco a leggere il tipo di pagamento: riprova.* | Il programma non sa se il pagamento scelto è immediato. Non è stato emesso niente | Premi di nuovo il pulsante di emissione |
| *L'incasso non avrebbe importi: nella causale contabile &lt;codice&gt; «&lt;descrizione&gt;» metti l'imputazione «1 - MANUALE» sulla riga in dare e su quella in avere, poi riprova* | La causale degli incassi non riporta l'importo. Il documento non è stato emesso | Correggi la [causale](../adempimenti/causali-contabili.md) e riprova. Se hai fretta, con la fattura puoi togliere la spunta **Incasso in prima nota**: la scadenza resta aperta. Lo scontrino invece non si emette |
| *Nei parametri contabili della ditta manca la causale «&lt;nome&gt;», o non è più in archivio* | Manca la causale degli incassi. Non è stato emesso niente | Impostala in **Parametri contabili** della [ditta](../configurazione/ditte.md) |
| *L'incasso con la carta è andato sul conto della cassa: nei parametri contabili della ditta manca la causale «Incassi per Banca»* | L'incasso è registrato, ma in cassa e non in banca | Imposta **Incassi per Banca** in **Parametri contabili** della [ditta](../configurazione/ditte.md) |
| *Emettere la fattura?* / *Stampare lo scontrino?* | Ultima conferma | Controlla importo e cliente |
| *La rata &lt;n&gt; ora è di &lt;importo&gt;, non di &lt;importo&gt;: ricarica il contratto* | Un collega ha cambiato il prezzo | **Altri ▸ Ricarica** |
| *La rata &lt;n&gt; è già fatturata: &lt;documento&gt; del &lt;data&gt;* | Il documento c'è già | Ricarica il contratto |
| *Forse il documento c’è già* | La rete è caduta dopo l'invio: può essere stato emesso oppure no | Guarda in [Fatture](../adempimenti/fatture.md) o [Ricevute e scontrini](../adempimenti/ricevute.md). **Ho controllato: emetti** solo se non c'è |
| *La cassa non ha confermato lo scontrino* / *Lo scontrino è uscito?* | La cassa non ha risposto | Guarda la cassa, poi **È uscito, registralo** o **Non è uscito** |
| *Il documento della rata non c’è più* | Il documento è stato eliminato da HotWin | **Emetti un documento nuovo** se la rata è davvero da fatturare |
| *Rimettere la rata da fatturare?* | Hai premuto **Rimetti da fatturare**. Se il documento di prima era incassato leggi anche per quanto | Conferma se devi emettere un documento nuovo. Se i soldi li hai già presi, togli la spunta **Incasso in prima nota**: altrimenti li registri due volte |
| *La rata &lt;n&gt; è anche nella &lt;documento&gt;: è fatturata due volte, una delle due va eliminata o stornata* | Lo stesso importo è in due documenti validi | Elimina o storna quello in più |
| *Restano fatturate &lt;n&gt; rate che scadono dopo la disdetta: …* | Hai disdetto un contratto con rate già fatturate in anticipo | Se non sono dovute fai la nota di credito |
| *Tornano da fatturare &lt;n&gt; rate: …* | Hai corretto o annullato la disdetta | Controlla le scadenze: qualcuna può essere già passata |

## Note

- Se il contratto è disdetto le rate non si cambiano più, ma quelle scadute prima della disdetta si fatturano ancora.
- Se cambia il prezzo del contratto, le rate non fatturate si rifanno da sole. Se erano tutte fatturate e il prezzo sale, nasce una rata nuova con la differenza.
- Il documento di una rata si riconosce dalla descrizione: *Contratto n. 1/2027, piazzola 12, rata 2 di 4*. Il numero di rate è quello del giorno in cui l'hai emesso.
- Se togli dalla prima nota l'incasso di una rata pagata, la rata torna *fatturata* ma la scadenza resta incassata: riaprila dalle [Scadenze](../adempimenti/scadenze.md) con **Annulla l'incasso**.
- Gli extra non sono rate: si addebitano e si fatturano dal [conto](conto-e-partenza.md) del contratto.

## Vedi anche

- [Contratto](contratto.md)
- [Rate dei contratti](rate-contratti.md)
- [Fatture](../adempimenti/fatture.md)
- [Ricevute e scontrini](../adempimenti/ricevute.md)
