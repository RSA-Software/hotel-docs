---
title: Contratto
description: "La scheda di un contratto stagionale: piazzola, periodo, prezzo, attivazione, cambio di piazzola, disdetta ed eliminazione."
percorso: Prenotazioni ▸ Contratti stagionali ▸ Contratto
pagina: ContrattoEdit.vue
---

# Contratto

La scheda di un contratto stagionale, dalla bozza alla disdetta.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ **Contratti stagionali**, poi **Nuovo** o doppio clic su una riga
    - **Quando si usa:** per scrivere il contratto, attivarlo, cambiare piazzola o periodo, registrare la disdetta

---

## A cosa serve

Il contratto tiene insieme il titolare, la piazzola, il periodo e il prezzo. Finché è una bozza lo correggi liberamente e la piazzola resta in vendita.
Quando lo attivi la piazzola è sua fino alla fine, e puoi fatturare le rate.

## Prima di cominciare

- Il titolare deve essere già in archivio: [Ospiti](../configurazione/ospiti.md).
- Il prezzo si propone da solo se il [Listino piazzole](../configurazione/listino-piazzole-tessere-stagionali.md) ha una riga **Stagionali** per quel tipo e quelle date.

## La schermata

![Contratto](../assets/img/front-office/contratto.png)

In alto il numero, lo stato e i comandi. A destra il titolare, i totali e le pagine:

- **Contratto e rate**: i riquadri **Contratto**, **Prezzo** e **Rate**. Le rate hanno la loro [pagina del manuale](contratto-rate.md).
- **Nominativi**: chi può stare in piazzola.
- **Presenze**: chi c'è davvero, con entrate e uscite. Vedi [Presenze di un contratto](contratto-presenze.md).
- **Contatore**: le letture della corrente. Vedi [Contatore della corrente](contatore-corrente.md). Come **Presenze**, c'è dopo l'attivazione.
- **Note**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| *Rinnova il contratto n. …*, *Rinnovato con il n. …* | Compaiono in alto dopo un [rinnovo](rinnovo-contratti.md): cliccando il numero apri l'altro contratto |
| **Titolare** | Chi ha firmato |
| **Piazzola** | Quella a cui vale il contratto. In una bozza può mancare |
| **Tipo** | **Stagionale**, **Annuale**, **Mensile**; **Rimessaggio** e **Rimessaggio al mese** per chi lascia solo il mezzo |
| **Dal**, **Al (partenza)** | Il periodo. **Al** è il giorno in cui va via: la piazzola quel giorno è già libera, e la riga sotto lo ricorda |
| *Piazzole:* | Compare solo se il contratto ha cambiato piazzola: dice dove sta e da quando a quando. I periodi finiti sono in grigio, quello di adesso ha *(oggi)* |
| **Mezzo**, **Lunghezza (m)**, **Targa**, **Nazione del mezzo** | Il mezzo del cliente. Servono a controllare che la piazzola sia adatta |
| **Persone fino a** | Quante persone al massimo; vuoto vuol dire *senza limite*. Con il rimessaggio non c'è |
| **Descrizione**, **Importo (€)** | Il prezzo di tutto il contratto e come si chiama |
| **Listino** | Il listino da cui viene il prezzo |
| **Voce in più**, **Addebito**, **Quantità**, **Prezzo** | Una voce oltre al prezzo fisso, per esempio la seconda auto |
| **Fatturato**, **Da fatturare**, **Totale** | A destra. *Scaduto* compare se una rata è passata senza documento, *Annullato* se la disdetta ha tolto delle rate |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Registra il contratto |
| **Attiva** | Da bozza ad attivo: occupa la piazzola |
| **Disdici** | Libera la piazzola prima della fine |
| **Correggi la disdetta** | Cambia il giorno della disdetta |
| **Conto** | Apre il conto del contratto, per gli extra: vedi [Conto e partenza](conto-e-partenza.md) |
| **Elenco** | Torna ai [Contratti stagionali](contratti-stagionali.md) |
| **Altri ▸ Annulla la disdetta** | Rimette attivo il contratto fino alla fine di prima |
| **Altri ▸ Ricarica** | Rilegge il contratto |
| **Altri ▸ Elimina il contratto** | Lo toglie dall'archivio, se è vuoto |
| **Usa questo prezzo** | Prende il prezzo del listino al posto del tuo |
| **Aggiungi una voce del listino…**, **Voce a mano** | Aggiungono una voce al prezzo |
| **Aggiungi un nominativo**, **Aggiungi il titolare** | Nella pagina **Nominativi** |

## Come si fa

### Scrivere un contratto

1. In [Contratti stagionali](contratti-stagionali.md) premi **Nuovo**.
2. Scegli **Titolare**, **Piazzola** e **Tipo**, poi scrivi **Dal** e **Al (partenza)**.
3. Controlla il prezzo: se il listino ce l'ha compare da solo, altrimenti scrivi **Descrizione** e **Importo (€)**.
4. Aggiungi le voci in più, se servono.
5. Premi **Salva**: compare *Contratto registrato* e lo stato è **Bozza**.
6. Fai il [piano delle rate](contratto-rate.md).

La bozza si può salvare anche su una piazzola già presa: un avviso dice da chi, e si attiva solo quando è libera.

### Che cosa succede al prezzo

- Finché il prezzo è quello del listino, segue piazzola, tipo e date.
- Se lo scrivi a mano resta il tuo. Accanto leggi *Dal listino: …* e con **Usa questo prezzo** torni a quello.
- Su un contratto già salvato il listino propone soltanto: il prezzo cambia solo se lo scegli tu.
- Il listino dà il prezzo di **una unità**: per una seconda auto al giorno scrivi tu quanti giorni.

Se cambi il prezzo quando ci sono già le rate, quelle non fatturate si rifanno da sole e un avviso dice quanto fanno. Il totale non può scendere sotto quello già fatturato.

### Attivare il contratto

1. Salva la bozza.
2. Premi **Attiva**.
3. Alla domanda *Attivare il contratto n. &lt;numero&gt;?* premi **Attiva**: compare *Contratto n. &lt;numero&gt; attivo*.

Da ora la piazzola è occupata in quelle notti. Se non è libera leggi chi c'è, con il collegamento per aprirlo. Se la piazzola è **fuori servizio** il contratto si attiva lo
stesso, ma un avviso ti ricorda di rimetterla in servizio prima dell'arrivo.

### Scrivere chi può stare in piazzola

1. Apri la pagina **Nominativi**.
2. Premi **Aggiungi il titolare**, oppure **Aggiungi un nominativo** e scegli la persona.
3. Scrivi **Dal** e **Al** solo per chi viene in una parte del periodo.
4. Premi **Salva**.

È un elenco, non una registrazione: non crea arrivi né schedine. Chi entra e chi esce si registra in [Presenze](contratto-presenze.md).

### Cambiare piazzola a stagione iniziata

1. Scegli la nuova **Piazzola** e premi **Salva**.
2. In **Cambio di piazzola** scrivi **Dal giorno**: le notti di prima restano dove sono.
3. Premi **Cambia e salva**.

Sotto le date compare la riga *Piazzole:* con i periodi, per esempio *A12 dal 01/04/2027 al 01/06/2027*. Il cambio si può fare più volte, e si può tornare alla piazzola di
prima. Nel [Tableau](tableau.md) c'è una barra per ogni periodo.

Di un contratto la piazzola si cambia **solo da qui**: [Sostituzione piazzola](sostituzione-piazzola.md) e il trascinamento nel Tableau non lo spostano.

### Registrare la disdetta

1. Premi **Disdici**.
2. Scrivi **Piazzola libera dal**: da quel giorno puoi darla ad altri.
3. Premi **Disdici**.
4. Se ci sono rate non fatturate che scadono da quel giorno in poi, leggi quali sono e scegli **Disdici e annulla le rate** o **Non disdire**.

Le rate che scadevano prima si devono ancora fatturare. Quelle già fatturate restano: se non sono dovute serve una nota di credito.

### Correggere o annullare la disdetta

1. Per cambiare giorno premi **Correggi la disdetta**, scrivi la data e premi **Correggi**.
2. Per tornare indietro premi **Altri ▸ Annulla la disdetta** e conferma: compare *Contratto n. &lt;numero&gt; di nuovo attivo*.

Tornano le notti, ognuna nella piazzola di allora, e le rate com'erano. Non si può più fare se la piazzola è stata data ad altri, o se dopo la disdetta hai emesso un documento del
contratto: in quel caso va prima eliminato il documento.

### Eliminare un contratto

1. Premi **Altri ▸ Elimina il contratto**.
2. Conferma: compare *Contratto n. &lt;numero&gt; eliminato*.

!!! warning "Non si può tornare indietro"

    Il contratto sparisce con le sue rate. Si elimina solo se è vuoto: con documenti, addebiti, incassi, mezzi o letture dei contatori si può soltanto disdire.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegli il titolare.* / *Scegli la piazzola.* | Manca un dato per attivare | Compila il campo |
| *Indica l’inizio del contratto.* / *Indica la fine del contratto.* | Manca una data | Scrivila |
| *La fine del contratto deve venire dopo l’inizio.* | Le date sono uguali o invertite | Correggine una |
| *La piazzola «&lt;testo&gt;» non è stata riconosciuta: cercala con F4, oppure lascia il campo vuoto.* | Il numero non è di una piazzola, o l'elenco non si è letto. Il contratto non è salvato | Scegli con ++f4++. Per una bozza senza piazzola svuota il campo |
| *Il titolare «&lt;testo&gt;» non è stato riconosciuto: cercalo con F4.* | Il nome non corrisponde a nessuno in archivio. Il contratto non è salvato | Scegli con ++f4++ |
| *Con piazzola, tipo e date qui compare il prezzo del listino.* | Manca un dato per cercare il prezzo | Completa i campi |
| *&lt;motivo&gt;. Il prezzo si scrive a mano.* | Il listino non ha un prezzo per quel tipo e quelle date | Scrivilo, o completa il listino |
| *Il prezzo del listino si sta ancora calcolando: salva quando compare.* | Hai salvato troppo presto | Attendi e ripeti |
| *Una voce non ha la descrizione: scrivila o togli la voce.* / *&lt;voce&gt;: indica la quantità.* | Una voce in più è incompleta | Completala o toglila |
| *I nominativi sono &lt;n&gt;, il contratto ne ammette &lt;n&gt;: togline o aumenta le persone.* | Più nomi del massimo | Togline uno, o cambia **Persone fino a** |
| *&lt;nome&gt;: il periodo è fuori dal contratto, dal &lt;data&gt; al &lt;data&gt;* | Le date di un nominativo escono dal contratto, anche perché l'hai accorciato | Correggi le date in **Nominativi** |
| *La camera &lt;numero&gt; non è del campeggio: il contratto si fa su una piazzola* | Hai scelto una camera | Scegli una piazzola |
| *La piazzola &lt;numero&gt; in quel periodo non è libera: &lt;chi c'è&gt;. Il contratto si può scrivere ma non attivare* | La bozza è su una piazzola già presa | Cambia piazzola o date prima di attivare |
| *La piazzola non è libera: …* | Attivando, spostando o annullando la disdetta la piazzola risulta di altri | Apri chi c'è dal collegamento, poi libera la piazzola o scegline un'altra |
| *Non ci sono abbastanza piazzole* | La piazzola è libera, ma le prenotazioni senza numero di quella categoria resterebbero senza posto | **Vai avanti lo stesso** solo se sai dove metterle |
| *La piazzola &lt;numero&gt; è fuori servizio: rimettila in servizio prima dell'arrivo* | Avviso: il contratto è registrato lo stesso | Rimettila in servizio dal [Tableau](tableau.md) |
| *La piazzola &lt;numero&gt; non è del tutto adatta: &lt;motivo&gt;* | Mezzo, lunghezza o persone oltre quelli della piazzola. È un avviso | Controlla con il cliente |
| *Il totale è cambiato: &lt;n&gt; rate da fatturare ora fanno &lt;importo&gt;* | Hai cambiato prezzo o voci | Controlla il piano delle rate |
| *Le rate già fatturate fanno &lt;importo&gt;: il contratto non può scendere a &lt;importo&gt;. …* | Il nuovo totale è più basso di quanto hai già fatturato | Tieni almeno quella cifra, o elimina prima un documento |
| *Il contratto n. &lt;n&gt;/&lt;anno&gt; è stato modificato da &lt;utente&gt; dopo che l'hai aperto: ricaricalo* | Un collega ha salvato prima di te | **Altri ▸ Ricarica**, poi ripeti la modifica |
| *Ci sono modifiche non salvate: prima salva il contratto (F2).* | Hai premuto un comando con la scheda cambiata | Salva e ripeti |
| *Ci sono modifiche non salvate* | Stai chiudendo o cambiando scheda | **Lascia** per perderle |
| *Il contratto n. &lt;n&gt;/&lt;anno&gt; è disdetto: non si modifica più* | È già disdetto | Annulla prima la disdetta |
| *La disdetta annulla delle rate* | Ci sono rate non fatturate dal giorno della disdetta in poi | **Disdici e annulla le rate**, o **Non disdire** |
| *Il contratto n. &lt;n&gt;/&lt;anno&gt; ha già un documento emesso dopo la disdetta (&lt;documento&gt;): la disdetta non si corregge e non si annulla più, a meno di eliminare prima il documento* | Il conto è già stato chiuso | Elimina il documento, se è giusto farlo |
| *Il contratto n. &lt;n&gt;/&lt;anno&gt; ha già dei documenti: non si elimina, si può disdire* (o *degli addebiti sul conto*, *degli incassi in cassa*, *dei mezzi registrati*…) | Il contratto non è vuoto | Togli prima quello che dice il messaggio, o disdici |

## Note

- Un contratto può cominciare anche nell'anno prima di quello aperto, e finire al massimo tre anni dopo.
- **Rimessaggio**: c'è solo il mezzo. Non ha persone, e dal ristorante non gli si può addebitare niente.
- Se accorci il contratto a prima di un cambio di piazzola già scritto, resta sulla piazzola dell'ultima notte.
- Una piazzola usata da un contratto, anche solo per un periodo passato, non si può più eliminare dall'archivio.

## Vedi anche

- [Contratti stagionali](contratti-stagionali.md)
- [Rate di un contratto](contratto-rate.md)
- [Presenze di un contratto](contratto-presenze.md)
- [Rate dei contratti](rate-contratti.md)
- [Rinnovo dei contratti](rinnovo-contratti.md)
- [Conto e partenza](conto-e-partenza.md)
