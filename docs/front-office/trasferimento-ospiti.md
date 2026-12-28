---
title: Trasferimento ospiti
description: "Sposta uno o più ospiti in un'altra camera a partire da una certa data."
percorso: Ricevimento ▸ Trasferimento ospiti
pagina: CambioCamera.vue
---

# Trasferimento ospiti

Sposta gli ospiti scelti in un'altra camera a partire da un giorno. Le notti già passate restano nella prima camera.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Trasferimento ospiti**
    - **Quando si usa:** quando un ospite già in casa cambia camera durante il soggiorno

---

## A cosa serve

La famiglia Ferrari è nella 103 da tre notti e si guasta l'aria condizionata. Scegli la data di oggi, la 103 e la 106 libera, spunti gli ospiti e premi **Trasferisci**: sul Tableau le tre notti passate restano sulla 103 e il soggiorno prosegue nella 106, dove si fa anche il conto. Puoi anche spostare un solo componente, che raggiunge un'altra camera già occupata.

## Prima di cominciare

- Gli ospiti devono essere già arrivati: per una prenotazione usa [Sostituzione camera](sostituzione-camera.md).
- La camera di destinazione deve essere libera, oppure occupata da un altro arrivo. Non può essere prenotata nel giorno scelto.

## La schermata

![Trasferimento ospiti](../assets/img/front-office/trasferimento-ospiti.png)

- **Fascia in alto**: il giorno dal quale gli ospiti cambiano camera e i comandi.
- **Da camera**: la camera attuale, con gli ospiti da spuntare.
- **A camera**: la destinazione, con chi c'è già e chi è *in arrivo*.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Giorno | La prima notte nella nuova camera |
| **Da camera**, **A camera** | La camera attuale e quella di destinazione |
| Casella accanto all'ospite | Sceglie chi si trasferisce. Chi non ha ancora un nome è scritto *Adulto 2, senza nome*. È spenta per chi *Parte entro la data scelta: non si trasferisce* |
| **Libera**, **Prenotata**, **Occupata**, **Chiusa** | Lo stato della camera nel giorno |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Trasferisci** | Esegue il trasferimento, dopo conferma; è spento finché non hai scelto le due camere |
| **Ricarica** | Rilegge la situazione delle due camere |

## Come si fa

### Trasferire gli ospiti

1. Scegli il giorno del cambio.
2. Scegli **Da camera** e spunta gli ospiti.
3. Scegli **A camera**: gli ospiti compaiono come *in arrivo*.
4. Premi **Trasferisci**.
5. Leggi il riepilogo in *Trasferimento ospiti?*, che dice anche chi resta dov'è, e conferma: compare *Ospiti trasferiti*.
6. Leggi gli avvisi: se la camera era libera indicano il numero del nuovo arrivo.

### Trasferire da o verso una piazzola

1. Scegli il giorno e i due alloggi. Le caselle degli ospiti sono già spuntate e ferme: una piazzola si paga intera, quindi **si passa tutti insieme**.
2. Se da una camera si va in piazzola, scrivi mezzo e lunghezza.
3. Premi **Trasferisci** e conferma.
4. Fra una camera e una piazzola leggi due totali, delle sole notti dal cambio alla partenza: scegli se tenere il prezzo pattuito o rifarlo.

Nasce un arrivo nuovo, che si porta tutto il conto. L'alloggio di arrivo deve essere **libero**. Fra due piazzole il prezzo resta quello pattuito, e le letture del [contatore](contatore-corrente.md) seguono gli ospiti.

Se si sposta solo qualcuno, toglilo da questo arrivo e registra un arrivo suo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non si sa se è stata registrata* / *Il servizio non ha risposto dopo l'invio: può averla registrata oppure no.* *Le due camere si rileggono: controlla chi c'è adesso prima di rifarlo.* | La rete è caduta dopo la conferma | Guarda chi c'è nei due alloggi. Rifai solo se non è cambiato niente |
| *Il &lt;data&gt; la camera &lt;numero&gt; non è occupata.* | Nella prima camera non c'è un arrivo registrato | Controlla giorno e camera |
| *Il trasferimento non si fa su una camera prenotata.* | La destinazione ha una prenotazione nel giorno | Scegli un'altra camera |
| *La camera &lt;numero&gt; è chiusa per un allotment su camere il &lt;data&gt;* | La destinazione è riservata a un allotment | Scegli un'altra camera |
| *La camera &lt;numero&gt; risulta ancora occupata dall'arrivo n. &lt;numero&gt;, che ha già il check-out del &lt;data&gt;. Accorcia prima la partenza di quell'arrivo, oppure scegli un'altra camera* | Chi era nella camera di destinazione è partito in anticipo, ma le sue notti sono ancora prenotate fino alla partenza prevista | Nella scheda di quell'[arrivo](arrivo.md) porta la partenza al giorno del check-out, poi ripeti il trasferimento |
| *Adulto 2, senza nome, non può andare da solo nella camera &lt;numero&gt;: un arrivo nuovo ha bisogno di un intestatario. Scrivi prima il suo nome nella scheda dell'arrivo* | Nella camera libera andrebbe solo chi non ha un nome | Scrivi il nome nella scheda dell'[arrivo](arrivo.md), oppure trasferisci con lui un ospite che ha il nome |
| *Scegli gli ospiti da trasferire.* | Nessun ospite spuntato | Spunta almeno un ospite |
| *Non riesco a leggere le camere: il numero &lt;numero&gt; non vale. Riprova.* | Il servizio non ha risposto e il campo è rimasto vuoto | Controlla la rete e riscrivi il numero |
| *&lt;alloggio&gt; è occupato: con una piazzola di mezzo si passa solo in un alloggio libero.* | Nella destinazione c'è già qualcuno | Scegli un alloggio libero, oppure usa [Sostituzione piazzola](sostituzione-piazzola.md) per scambiare due piazzole |
| *&lt;motivo&gt;. Il trasferimento usa il listino proposto per le piazzole: completalo da Listini, poi riprova* | Il listino del campeggio non ha prezzi per quei giorni | Completa il [Listino piazzole](../configurazione/listino-piazzole.md) e ripeti |
| *Non calcolabile* / *Il prezzo di prima non è diviso per notte* | Nella scelta fra i due totali, quello pattuito non si può tenere | Usa il prezzo rifatto, oppure **Torna indietro** |
| *Con il conto manuale il prezzo non si può dividere fra i due alloggi: toglilo, fai il trasferimento e poi rimettilo* | L'arrivo ha il **Conto manuale** | Fai come dice il messaggio |
| *Non c'è nessun ospite da trasferire: nessuno parte dopo la data* | Il giorno scelto è quello della partenza, o dopo | Scegli un giorno prima |
| *L'arrivo … è stato registrato con il camping di HotWin: il trasferimento si fa da lì* | È un arrivo con il listino di prima, registrato dal programma desktop | Fai il trasferimento dal programma desktop |
| *&lt;alloggio&gt; è di un'altra categoria, da &lt;codice&gt; a &lt;codice&gt;: il prezzo resta quello pattuito. Per quello della nuova usa «Ricalcola il prezzo»* | La piazzola nuova ha un altro prezzo di listino | Ricalcola dal nuovo [arrivo](arrivo-piazzola.md), se va fatto pagare |
| *L'arrivo n. &lt;n&gt;/&lt;anno&gt; non ha un prezzo per ogni notte: usa prima «Ricalcola il prezzo»* | Manca il dettaglio del prezzo | Ricalcola il prezzo dalla scheda dell'arrivo |
| *La camera &lt;numero&gt; è occupata la notte del &lt;data&gt; (&lt;movimento&gt;)* | La destinazione non è libera per tutte le notti che restano | Scegli un'altra camera |
| *Forzare l’overbooking?* | Si superano le camere della tipologia | Premi **Sì, procedi** solo se sai come sistemare gli ospiti |
| *Il trasferimento porta con sé il conto delle notti già fatte, che non si può preparare. &lt;motivo&gt;* | Il conto della prima camera ha un problema | Risolvi il motivo indicato in [Conto e partenza](conto-e-partenza.md) |
| *Il &lt;data&gt; è già chiuso: fra camere con CIN diverso il trasferimento si fa in un giorno ancora aperto* | Le camere appartengono a strutture diverse e il giorno è chiuso | Scegli un giorno ancora aperto |
| *La camera &lt;numero&gt; ha un CIN diverso: per gli ospiti trasferiti serve una nuova schedina, con un intestatario e il suo documento* | Il trasferimento è riuscito, ma nella nuova struttura manca la schedina | Compilala in [Questura e ISTAT](../adempimenti/questura-e-istat.md) |
| *Nuovo arrivo n. &lt;numero&gt; nella camera &lt;numero&gt;* | La camera era libera | Nulla: è il nuovo arrivo degli ospiti |
| *L'importo manuale era già stato addebitato: nel nuovo arrivo è azzerato. Se serve, inserisci lì la differenza* | Il soggiorno aveva un prezzo scritto a mano, già sul conto | Controlla l'importo nel nuovo [arrivo](arrivo.md) |
| *La camera &lt;numero&gt; ha già un importo manuale: gli ospiti trasferiti non lo cambiano. Se serve, correggilo* | La destinazione ha un prezzo scritto a mano | Correggilo nell'arrivo, se serve |
| *La situazione della camera &lt;numero&gt; è cambiata da quando l'hai aperta: ricaricala* | Un altro utente ha modificato i soggiorni | Premi **Ricarica** e ripeti |

!!! warning "Attenzione"

    Non c'è un comando che annulla il trasferimento. Controlla giorno, ospiti e camera prima di confermare.

## Note

- Il soggiorno si divide in due: sul [Tableau](tableau.md) una freccia unisce i due pezzi.
- Se la destinazione è già occupata, gli ospiti entrano nell'arrivo di quella camera.
- Tutti gli addebiti degli ospiti trasferiti, compresi quelli delle notti già fatte, passano nella nuova camera: il conto si fa da lì.
- Chi si trasferisce in una camera occupata tiene la sua schedina, e non entra in quella di chi c'era già.
- Chi si trasferisce senza il capofamiglia resta nella schedina della sua famiglia. Se la camera nuova è di un'altra struttura serve invece una schedina nuova.
- Aprendo la schermata dal Tableau o dalla [Situazione del giorno](situazione-del-giorno.md) camera e giorno sono già scritti.

## Vedi anche

- [Sostituzione camera](sostituzione-camera.md)
- [Conto e partenza](conto-e-partenza.md)
- [Arrivo](arrivo.md)
