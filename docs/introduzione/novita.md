---
title: Novità
description: Che cosa cambia in Facile Hotel, versione per versione.
---

# Novità

Qui trovi, versione per versione, quello che cambia per chi usa Facile Hotel: le funzioni nuove, i miglioramenti e le
correzioni. La versione che usi si legge in basso a sinistra, accanto a *FacileHotel v.*

## Versione 2026.12.01

In preparazione.

!!! warning "Dopo l'aggiornamento abilita chi modifica le camere"

    Chi non è amministratore vede la configurazione dell'hotel ma non la cambia, finché il suo gruppo non riceve la **Modifica** su
    *STRUTTURA DELL'HOTEL* in [Permessi](../configurazione/permessi.md).

!!! warning "Per chi installa l'aggiornamento"

    Servizio, programma web e modelli di stampa vanno aggiornati **insieme, prima il servizio**. Con i modelli nuovi e il servizio
    vecchio la testata del voucher resta vuota.

!!! warning "Dopo l'aggiornamento controlla chi gestisce gli utenti"

    Chi non è amministratore cambia i dati degli altri solo con la **Modifica** su *GESTIONE UTENTI*, e solo di chi non può più di
    lui: vedi [Utenti](../configurazione/utenti.md).

### Ombrelloni, campi e sale

**[Prenoti anche la spiaggia, la piscina, i campi e le sale](../front-office/risorse-mappa.md).**
È nuova la voce **Risorse** nel menu. Sulla mappa vedi i posti come sono davvero: tocchi quelli liberi, scrivi il cognome o la camera, leggi il
prezzo e premi **Prenota**. Può prenotare anche chi non dorme in hotel. Per campi e sale c'è il
[planning a ore](../front-office/risorse-planning.md), e la stampante prepara il foglio del giorno per il bagnino.

**[Seguono l'ospite da sole](../front-office/risorse-prenotazioni.md#quando-il-soggiorno-cambia).**
Al check-in passano sul suo conto e al cambio di camera vanno con lui. Se parte prima, il programma ti dice quali giorni sono rimasti fuori e li
libera con un clic; se resta di più, propone di prolungare.

**[Fai pagare chi non dorme in hotel](../front-office/risorse-prenotazioni.md#far-pagare-un-esterno).**
Apri la prenotazione, premi **Fai pagare** e scegli scontrino o fattura: l'incasso va da solo in prima nota. **Da incassare** elenca chi non ha
ancora pagato, e sul foglio del giorno il bagnino legge *sì* o *no* accanto a ogni esterno.

**[Si comincia con due domande](../configurazione/risorse.md).**
Tocchi le icone di quello che hai, scrivi quanti sono e quanto costano: il programma li crea numerati e li mette sulla mappa. I
[prezzi](../configurazione/risorse-tariffe.md) possono cambiare per periodo, fila, giorno, ospiti ed esterni, e un ombrellone può essere compreso
nella camera. Una festa in sala che finisce entro le 6 del mattino paga una giornata sola, extra compresi. Finché non crei niente, chi non configura la struttura non vede voci nuove.

!!! warning "Dopo l'aggiornamento abilita chi prenota"

    Dai al gruppo il permesso *RISORSE PRENOTABILI* in [Permessi](../configurazione/permessi.md): **Vista** per guardare e stampare,
    **Inserimento** per prenotare, **Modifica** per cambiare e annullare.

### Transfer

**[Organizzi le corse da e per aeroporti, stazioni e porti](../front-office/transfer-corse.md).**
È nuova la voce **Transfer** nel menu. Dalla scheda della prenotazione o dell'arrivo premi **Arrivo** o **Partenza**, scegli il luogo, scrivi l'ora e
confermi: il prezzo si calcola e al check-in va sul conto. Un importo scritto in prenotazione non ci va mai da solo: scegli tu se è già addebitato.

**[Vedi la giornata e scegli chi guida](../front-office/transfer-corse.md).**
Tutte le corse in ordine di orario, con autista e mezzo. Il programma avvisa se sono già in viaggio, prepara il foglio per l'autista e la conferma per il
cliente in italiano o in inglese. Da qui fai pagare anche chi non dorme in hotel.

**[Controlli le fatture di taxi e NCC](../front-office/transfer-vettori.md).**
Costo, ricavo e margine di ogni corsa, solo per chi ha il permesso.

**[Se una voce non si può eliminare, leggi dove è usata](../configurazione/transfer.md#controlli-e-messaggi).**
Vale per risorse, aree, luoghi, mezzi, autisti e per i clienti, i fornitori e le voci di addebito che usano: il messaggio dice il numero della
prenotazione o della corsa.

!!! warning "Dopo l'aggiornamento abilita chi organizza le corse"

    Dai al gruppo il permesso *TRANSFER* in [Permessi](../configurazione/permessi.md), e *COSTI E MARGINI DEI TRANSFER* solo a chi deve vedere quanto
    chiedono i vettori.

### Se hai solo l'hotel, leggi questo

Il campeggio ha portato con sé alcuni cambiamenti che vedi anche tu. Il prezzo di una prenotazione si calcola come prima.

**[I liberi possono essere meno di prima](../front-office/disponibilita.md).**
In **Disponibilità**, nel **Tableau** e in **Libere da vendere** si tolgono anche le prenotazioni che non hanno ancora la camera.
Con 10 doppie, 6 occupate e 2 prenotazioni senza camera, prima leggevi 4 e ora leggi **2**: le altre due sono già promesse. Se
assegni sempre la camera i numeri sono gli stessi di prima.

**[Chi è senza camera si vede nel Tableau](../front-office/tableau.md).**
Sta nella riga *Senza numero*, in fondo alla sua tipologia. Trascina la barra su una camera per assegnarla.

**[Il fuori servizio ha le date e il motivo](../front-office/tableau.md#mettere-una-camera-fuori-servizio).**
Dal **Tableau** indichi le notti in cui la camera non si può usare: in quelle non si prenota, nelle altre si vende come sempre. Prima
la camera spariva da tutte le date finché non la rimettevi in servizio. Le camere già segnate restano com'erano.

**[Chi è senza camera si vede anche nella Situazione del giorno](../front-office/situazione-del-giorno.md).**
È in fondo alla colonna, con *Senza camera*, e conta fra arrivi, ospiti in casa e partenze. Con **Assegna** gli dai la camera: vedi solo
quelle libere per tutto il soggiorno. C'è anche nella stampa, dove una camera che cambia ospite in giornata ha due righe.

**[A cavallo d'anno alcuni numeri possono scendere](../front-office/situazione-del-giorno.md).**
Le prenotazioni ricopiate nel nuovo esercizio si contavano due volte. Ora si contano una volta sola: in Home, Tableau, Disponibilità,
Situazione del giorno, Statistiche, arrivi e partenze previsti, ristorante e presenze. Se un numero è più basso di prima, prima era
doppio. Se la copia nuova è stata cambiata si vedono tutte e due: annulla la vecchia.

**[La stampa delle partenze previste può allungarsi](../front-office/arrivi-e-partenze.md).**
Ora ci sono anche i clienti diretti. Prima, su PostgreSQL, uscivano solo quelli con un'agenzia.

**[«Salva» nel riquadro del Tableau registra davvero](../front-office/tableau.md).**
Prima apriva la maschera completa. Ora scegli l'ospite e la prenotazione è salvata, con il totale che leggi nel riquadro. Se chiudi il
riquadro compilato, il programma chiede prima.

**[Il totale si conferma sempre prima di salvare](../front-office/prenotazione.md).**
Se premi **Salva** prima che il prezzo si veda, o se il listino cambia mentre scrivi una prenotazione nuova, leggi il totale e scegli
**Salva a …** o **Non salvare**. Se il prezzo non si calcola puoi premere **Riprova**.

**[Se la rete cade mentre salvi, il programma lo dice](../front-office/prenotazione.md).**
Non sa se la prenotazione è stata registrata: ti spiega dove controllare e non la rimanda da solo, così non la trovi due volte.

**[«Aggiungi camera» dice prima quanto costa](../front-office/prenotazione-piu-camere.md).**
Leggi il prezzo della camera in più e il totale di prima e di dopo. Non si registra niente finché non confermi.

**[Il voucher ha in testa la tua ditta](../front-office/prenotazione.md).**
Nome, indirizzo, partita IVA e telefono vengono dalla scheda della ditta: prima alcuni modelli avevano un'intestazione fissa.
La caparra è confermata solo se c'è. Se hai un voucher personalizzato vale il tuo e non cambia. Con gli archivi di HotWin (c-tree) si
stampano i modelli di HotWin: anche quelli standard ora hanno in testa la ditta, il resto del testo è quello di prima.

**[Fatture e scontrini del conto creano le scadenze](../front-office/conto-e-partenza.md).**
Prima una fattura da pagare con bonifico non compariva nello scadenzario. Ora c'è, e resta aperta finché non la incassi. Con contanti, carta,
assegno o contrassegno **Incasso in prima nota** è già accesa e la scadenza nasce pagata: se il cliente non ha ancora pagato fai una fattura e toglila. Vale solo
per i documenti nuovi. Sulle prime fatture elettroniche controlla i dati di pagamento prima dell'invio.

**[Lo scontrino solo se incassi subito](../front-office/conto-e-partenza.md).**
La cassa registra lo scontrino come pagato: prima lo dava pagato in contanti anche con un bonifico o senza l'incasso. Ora serve **Incasso in
prima nota** accesa; se il cliente paga dopo emetti una fattura. Vale anche per le [rate dei contratti](../front-office/contratto-rate.md).

**[La fattura senza pagamento lo dice](../front-office/conto-e-partenza.md).**
Se togli l'incasso e non scegli un pagamento la scadenza non può nascere: ora un avviso ti dice che il documento resta da incassare.

**[Annullare un documento già incassato](../front-office/conto-e-partenza.md).**
Il programma dice quanto è stato incassato e chiede conferma. L'incasso resta in prima nota: se restituisci i soldi, prima annullalo
dallo scadenzario, che toglie anche quella. Se l'incasso è arrivato dopo, dallo scadenzario o con una distinta, va tolto prima.

**[Lo sconto non riduce più l'imposta di soggiorno](../front-office/conto-e-partenza.md).**
Con uno **Sconto %** sul documento l'imposta resta intera, in fattura e sullo scontrino: lo sconto vale sulle altre voci e lo leggi
riga per riga. I documenti senza imposta, o senza sconto, restano come prima. Quelli già emessi non cambiano.

**[Ogni incasso ha la sua distinta](../adempimenti/scadenze.md).**
**Incassa** e **Paga** dello scadenzario, e l'incasso quando emetti un documento dal conto, creano da soli la distinta con il numero del
movimento di prima nota. Se annulli l'incasso di una scadenza se ne vanno tutti e due: prima la prima nota restava, e andava tolta a mano. Gli
incassi già registrati si annullano come prima; se il loro movimento c'è ancora, il programma lo dice e non ne scrive un altro. Così anche se
la scadenza è stata riaperta da HotWin.

**[Incassare e annullare dallo scadenzario](../adempimenti/scadenze.md).**
**Incassa** propone oggi se la scadenza è futura, e chiede conferma se scegli tu una data che deve ancora venire. Le ricevute e gli
scontrini incassati dallo scadenzario chiudono i crediti da ricevute, come nelle distinte: prima andavano sul conto del cliente. Se il
documento è stato annullato, tolto l'incasso la scadenza sparisce invece di tornare da incassare.

**[Le ricevute nelle distinte](../adempimenti/distinte.md).**
Una distinta fatta a mano chiude i crediti da ricevute, come **Incassa**: prima l'incasso andava sul conto del cliente e restavano aperti
tutti e due. Con fatture e ricevute insieme il movimento è uno solo, con una riga per conto. Le distinte già registrate non cambiano. Fanno lo
stesso **Contabilizza Effetti** e l'incasso fatto all'emissione dal conto, che prima usava il conto della causale **Incassi Ricevute Fiscali**:
ora quella causale dice solo in quale cassa entrano i soldi. Se la ricevuta è di un altro esercizio e non si riesce a leggerla, un avviso dice che
l'incasso è andato sul conto del cliente. In HotWin l'incasso all'emissione segue la stessa regola.

**[Le CNP in blocco dicono l'importo giusto](../adempimenti/corrispettivi-non-pagati.md).**
Se l'agenzia paga al netto, la domanda prima di emettere mostra l'importo dei documenti, senza la commissione.

**[Le statistiche contano tutti gli incassi](../adempimenti/distinte.md).**
Le distinte create da **Incassa** e dall'emissione dei documenti entrano nelle statistiche degli incassi e nel rapporto degli agenti: i
totali sono quelli dell'elenco delle distinte, e possono essere più alti di prima.

**[Incassare di nuovo una scadenza insoluta](../adempimenti/scadenze.md).**
Con la spunta **Insoluto** nella scheda, **Incassa** e le distinte registrano i soldi nuovi anche se il primo incasso è ancora in prima nota.

**[Eliminare una scadenza incassata](../adempimenti/scadenze.md).**
La conferma dice il numero del movimento che resta in prima nota. Lo dice anche chi annulla o elimina un documento dal conto.

**[L'incasso senza importi viene rifiutato](../front-office/conto-e-partenza.md).**
Se la causale degli incassi non riporta l'importo il documento non si emette, e il messaggio dice che cosa correggere nella causale.

**[Chi può modificare gli altri utenti](../configurazione/utenti.md).**
I dati di un amministratore li cambia solo un amministratore. Gli altri cambiano la propria scheda, tranne le abilitazioni.

**[Spostare su un'altra tipologia tiene il prezzo](../front-office/tableau.md).**
Prima, trascinando una prenotazione da una doppia a una tripla, lo spostamento veniva rifiutato. Ora riesce: il prezzo resta
quello della tipologia prenotata, e il totale lo leggi prima di confermare.

**[«Rileggi» quando un collega ha salvato prima di te](../front-office/prenotazione.md).**
Prima dovevi riaprire la prenotazione e riscrivere tutto. Ora premi **Rileggi**: vedi le sue modifiche e le tue restano nei
campi, da salvare. Vale anche tornando su una linguetta lasciata aperta.

**[La camera bloccata resta ferma ovunque](../front-office/prenotazione.md).**
**Blocco trasferimento camera** ora ferma anche il trascinamento nel Tableau e il cambio dalla scheda. Per cambiare camera togli
prima il blocco.

**[Gli avvisi sono in basso a destra](../introduzione/finestra-di-lavoro.md).**
Prima comparivano in alto. Non coprono pulsanti e totali, e un avviso di errore resta finché non lo chiudi.

**[Una domanda prima di attivare il primo listino](../configurazione/listini-nuovi.md).**
Dice che da quel momento HotWin non apre più la ditta. Con **Indietro** il listino resta in preparazione.

**[«Salva» aspetta la ricerca](../introduzione/finestra-di-lavoro.md).**
Se scrivi un'agenzia o un ospite e premi subito **Salva**, il programma aspetta di averlo trovato. Prima poteva registrare quello di prima,
o niente. Vale in tutte le schede e quando emetti un documento. Anche ++tab++ e ++enter++ in fretta non prendono più una voce dell'elenco vecchio.

**[Un testo non riconosciuto ferma «Salva»](../introduzione/finestra-di-lavoro.md).**
Prima un nome che non era in archivio spariva senza dirlo, e la scheda si salvava con il campo vuoto. Ora il programma dice quale testo non
ha riconosciuto: cercalo con ++f4++ o svuota il campo.

**Difetti corretti che riguardano anche l'hotel:**

- nel Tableau, chiudendo una tipologia e scorrendo, le barre potevano finire accanto alla camera sbagliata;
- nel Tableau, spostando una barra solo di riga, le date potevano andare indietro di un giorno;
- le tipologie chiuse si riaprivano dopo ogni spostamento;
- [Home](../front-office/home.md), Tableau e [Situazione del giorno](../front-office/situazione-del-giorno.md) davano numeri diversi per
  partenze e ospiti in casa: ora coincidono;
- un clic fatto mentre la schermata leggeva i dati poteva andare perso, e con lui quello che scrivevi;
- una camera senza descrizione in archivio compariva in rosso, come se fosse sbagliata.

### Nuove funzioni

**[Il manuale accanto al lavoro](finestra-di-lavoro.md#la-guida-accanto-al-lavoro).**
Premi ++f1++, o il punto interrogativo in alto: il manuale si apre a destra, già alla pagina della schermata che stai usando.

**[Prenotare una piazzola](../front-office/prenotazione-piazzola.md).**
La scheda chiede categoria, mezzo, auto, cane e tessera e mostra il conto riga per riga mentre scrivi. Il numero si può dare dopo.

**[Arrivo in piazzola](../front-office/arrivo-piazzola.md).**
Il check-in di una piazzola si fa da tutte le schermate, come per le camere, con il prezzo pattuito nella prenotazione. Chi arriva senza
prenotazione si registra con **Nuovo in piazzola**. Se l'ospite esce dopo l'ora di partenza, il programma propone l'addebito e decidi tu.

**[Contatore della corrente](../front-office/contatore-corrente.md).**
Scrivi le letture: il programma toglie i kWh compresi e mette nel conto il resto, anche con i decimali.

**[Presenze di un contratto](../front-office/contratto-presenze.md).**
Con **Entra** ed **Esce** registri chi è davvero in piazzola: schedine, imposta di soggiorno, extra e corrente seguono da soli.

**[Da una camera a una piazzola, durante il soggiorno](../front-office/trasferimento-ospiti.md).**
Gli ospiti passano da un alloggio all'altro e il conto li segue. Se il prezzo cambia scegli fra due totali.

**[Due totali quando cambiano le date](../front-office/prenotazione-piazzola-modifiche.md).**
Se il cliente del campeggio allunga o accorcia, il programma mostra il prezzo tenuto e quello rifatto, e scegli tu. Succede anche
cambiando categoria, listino o pacchetto a notti con il prezzo tenuto.

**[Assegna piazzole](../front-office/assegna-piazzole.md).**
Gli arrivi dei prossimi giorni senza numero, con la piazzola più piccola che va bene. Se non ce n'è una libera leggi chi spostare.

**[Cambiare alloggio da una data](../front-office/cambiare-alloggio.md).**
Tre notti in camera e poi in piazzola: la prenotazione si divide in due, legate fra loro. Se tieni il prezzo concordato quello resta
fermo: chi si aggiunge paga la differenza di listino, e togliendolo si torna a prima.

**[Hotel, villaggio e campeggio, insieme o uno per volta](../front-office/settori.md).**
Un comando solo in Home, Tableau, Disponibilità, Situazione del giorno, Arrivi e partenze e Prenotazioni. La scelta si ricorda.

**[Una camera e una piazzola nella stessa prenotazione](../front-office/prenotazione-piu-camere.md).**
Ogni alloggio con il suo listino, e una conferma sola con camere e piazzole in due elenchi.

**[Numero di camera libero](../configurazione/camere-e-tipologie.md).**
Il numero può avere lettere, come `12B` o `A5`, e si può cambiare: prenotazioni e conti restano collegati alla camera.

**[Categorie del campeggio](../configurazione/camere-e-tipologie.md).**
Le categorie delle piazzole hanno misure, corrente, mezzi ammessi e dotazioni. Sulla piazzola scrivi solo quello che
cambia: il resto lo prende dalla categoria, e lo leggi in grigio.

**[Creazione in blocco](../configurazione/camere-e-tipologie.md).**
Con **Crea in blocco** fai quaranta piazzole in una volta, dando il primo e l'ultimo numero.

**[Il villaggio, con nome e sigla](../configurazione/camere-e-tipologie.md).**
Gli alloggi del villaggio hanno una scheda loro e il nome che scegli tu, per esempio *Bungalow*. Dove lo spazio è poco si legge
la sigla: *B 101*. Se non la scrivi vale l'iniziale del nome.

**[Listino piazzole](../configurazione/listino-piazzole.md).**
I prezzi del campeggio si scrivono per categoria e periodo, con la formula che usi: piazzola e persone, tutto compreso, a voci.
**Quanto costa?** calcola un soggiorno mentre scrivi, e prenotazioni e arrivi in piazzola usano questi prezzi. Un pacchetto si applica solo se non costa di più.

**[Regole e offerte del campeggio](../configurazione/listino-piazzole-regole.md).**
Prezzo ACSI con le persone comprese, sconti per durata, notti gratis, pacchetti, piazzola vuota, minimo di persone, supplementi per
i mezzi lunghi. Sotto ogni regola un esempio con i tuoi prezzi.

**[Tessere, stagionali e rimessaggio](../configurazione/listino-piazzole-tessere-stagionali.md).**
Un archivio delle tessere dei clienti e i prezzi per chi resta mesi, che i contratti stagionali propongono da soli.

**[Contratti stagionali](../front-office/contratti-stagionali.md).**
Chi tiene la piazzola per mesi ha un contratto: stagionale, annuale, mensile o di rimessaggio. Si parte da una bozza; quando lo attivi la
piazzola è occupata e non si vende più. Si può cambiare piazzola da un certo giorno, disdire e tornare indietro. La stampa del
contratto non c'è ancora.

**[Rinnovo dei contratti](../front-office/rinnovo-contratti.md).**
Copia sull'anno dopo i contratti che scegli, con voci, nominativi e rate. Per ognuno vedi il prezzo di prima e quello del listino nuovo, e
decidi quale vale.

**[Il contratto annuale trova il listino](../front-office/contratto.md).**
Il prezzo si propone anche se il contratto comincia e finisce quando il campeggio è chiuso, per esempio da dicembre a dicembre.

**[Rate di un contratto](../front-office/contratto-rate.md).**
Dividi il prezzo in rate e per ognuna emetti fattura o scontrino. Ogni rata dice se è da fatturare, da incassare o pagata.

**[Rate dei contratti](../front-office/rate-contratti.md).**
Le rate da fatturare, scadute e in scadenza. Quante sono scadute lo leggi anche in Home e nella Situazione del giorno.

**[Le piazzole a contratto nel Tableau](../front-office/tableau.md).**
Hanno una barra verde petrolio; un clic apre il contratto. Se le piazzole dei contratti non si leggono, un avviso lo dice prima che tu
assegni.

**[Permesso «Struttura dell'hotel»](../configurazione/permessi.md).**
Decidi chi può cambiare camere, tipologie, tabelle, strutture, accessi e abbinamenti dei portali. Gli altri li vedono in
sola lettura. Fuori servizio dal Tableau e pulizie restano liberi.

### Miglioramenti

**[Il menu Camping non c'è più](../front-office/index.md).**
Le piazzole si gestiscono come le camere. **Trova veicoli** sta sotto *Arrivi* e **Sostituzione piazzola** sotto *Ricevimento*. Il menu
*Camping* e i suoi vecchi listini restano solo finché ci sono arrivi del vecchio camping da chiudere.

**[Il conto di una piazzola è diviso in gruppi](../front-office/conto-e-partenza.md).**
Piazzola, persone, voci, consumi ed extra, ognuno con le sue righe.

**[Il messaggio quando il listino è chiuso](../front-office/prenotazione-piazzola.md).**
Se per quelle date un listino piazzole c'è ma è **Chiuso**, ora leggi quale: *Il listino CAMP 2027 copre l'arrivo del 01/06/2027 ma è
chiuso*. Prima sembrava che mancasse.

**[Le linguette tengono quello che hai scelto](../front-office/stampe.md).**
In Sostituzione camera, Sostituzione piazzola, Trasferimento ospiti, Passanti ed escursionisti e Stampe, passando a un'altra linguetta e
tornando trovi le scelte di prima.

**[Il voucher per la piazzola](../front-office/prenotazione.md).**
Parla di campeggio e di piazzola, con categoria, mezzo e lunghezza. Il numero c'è solo se la prenotazione è bloccata.

**[Una camera e una piazzola con lo stesso numero](../front-office/tableau.md).**
La camera 2, il bungalow 2 e la piazzola 2 si distinguono: *2*, *B 2*, *P 2*. Li trovi scrivendo il numero, la sigla o il nome:
*2*, *b 2*, *b2*, *bungalow 2*. Se quello che scrivi indica due alloggi, il programma te lo dice e scegli tu.

**[Le stampe riportano il numero che leggi a video](../front-office/stampe.md).**
Elenchi, fatture e ricevute stampano *12B*, *P 2* o *B 101*; le schedine il solo numero. Gli elenchi per camera sono in
ordine di numero: 2, 2B, 10, A2.

**[I messaggi dicono «piazzola»](../front-office/arrivi-camping.md)**
quando si parla di una piazzola, non più «camera».

**[Il conto del ristorante](../front-office/conto-e-partenza.md).**
L'addebito fatto da RistoFacile porta sul tagliando il nome dell'alloggio: *Camera 101*, *Piazzola 2*. Per una piazzola il titolo è
*ADDEBITO IN PIAZZOLA*.

**[Gruppi e permessi più protetti](../configurazione/permessi.md).**
Li cambia solo un amministratore o chi ha il permesso apposito, che può dare solo i permessi che ha.

**[Schermi piccoli](../configurazione/camere-e-tipologie.md).**
In Camere e tipologie e nel Tableau comandi, intestazioni ed errori si leggono per intero anche a 1024 punti di larghezza.

### Correzioni

**[Totale del conto dopo un trasferimento](../front-office/conto-e-partenza.md).**
Dopo un cambio di alloggio durante il soggiorno, *Totale soggiorno* contava solo le notti dal cambio. Le voci erano giuste. Ora
comprende anche le notti di prima.

**[Doppio clic su Salva in prima nota](../adempimenti/prima-nota.md).**
Premendo due volte **Salva** la registrazione poteva essere scritta due volte, e così le sue scadenze. Ora si scrive una volta sola. Se
lasci le scadenze senza confermarle, un avviso lo dice.

**[«Annulla l'incasso» riapre la scadenza](../adempimenti/scadenze.md).**
Prima diceva che era fatto, ma la scadenza restava incassata e il suo documento non si poteva annullare. Il movimento di prima nota resta; se
incassi di nuovo non se ne scrive un secondo. Una scadenza chiusa con una distinta si riapre eliminando la distinta.

**[Due persone sulla stessa scadenza](../adempimenti/scadenze.md).**
Se un collega l'ha appena incassata o riaperta il programma si ferma e lo dice. Prima l'incasso poteva finire due volte in prima nota.

**[Incassi con più conti nella causale](../adempimenti/scadenze.md).**
Se la causale ha più conti in dare o in avere, l'importo va su quello del cliente o del fornitore, altrimenti sul primo, e la registrazione
torna in pari. Prima andava su tutti. Vale per **Incassa**, **Paga**, **Contabilizza Effetti** e per l'incasso di fatture e scontrini.

**[Riepilogo fatture e ricevute](../adempimenti/riepilogo.md).**
Se scrivi un cliente o un'agenzia che non è in archivio il programma lo dice e non elenca niente. Prima mostrava e stampava tutti.

**[«Salva» aspetta il ricalcolo dei totali](../adempimenti/prima-nota.md).**
In prima nota e nei documenti, premendo **Salva** subito dopo un importo si potevano registrare i totali di prima. Ora si salvano
quelli giusti; se il ricalcolo non riesce, il programma non salva e lo dice.

**[«Salva» sulla riga aspetta il prezzo](../adempimenti/documento.md).**
Premendo **Salva** subito dopo il codice dell'articolo, la riga poteva restare senza prezzo; scrivendo due codici in fretta poteva
prendere i dati dell'altro. Ora vale l'ultimo codice, il prezzo scritto a mano resta e, se i dati non arrivano, la riga non si
salva e il programma lo dice. Cambiando articolo, lotto, scadenza e numeri di serie di quello di prima non restano più.

**[«Nuovo» dopo un Salva apre una scheda vuota](finestra-di-lavoro.md).**
In documenti, prima nota, clienti, fornitori e utenti poteva ricomparire la scheda appena salvata, e il **Salva** successivo la
modificava. E chi passa ad altro mentre un salvataggio è in corso non viene più riportato indietro.

**[Piazzola al completo](../front-office/arrivi-camping.md).**
Rispondendo **Sì, procedi** a *Forzare l'inserimento in piazzola?* l'arrivo poteva non salvarsi. Ora si salva.

**[La chiusura del giorno e chi è già partito](../adempimenti/questura-e-istat.md).**
Un arrivo camping con **La partenza segue le chiusure** bloccava la chiusura anche dopo il check-out, se la piazzola era già di un altro. Ora
chi è partito non si sposta più, e per gli altri il messaggio dice che cosa fare. Vale anche per
[Aggiorna partenze](../front-office/aggiorna-partenze.md).

**[Doppio clic su Conferma](../adempimenti/documento.md).**
Premendo due volte **Conferma** su una fattura la richiesta poteva partire due volte. Ora ne parte una.

**[Listini nuovi](../configurazione/listini-nuovi.md).**
Se premevi **Salva** mentre **Quanto costa?** ricalcolava, il salvataggio poteva non partire. Ora il ricalcolo non copre più la
pagina.

**[Arrivi e Arrivi camping](../front-office/arrivi.md).**
Passando da un elenco all'altro si potevano vedere gli arrivi dell'altro. Ora ognuno mostra i suoi e si aggiorna quando ci
torni; se la lettura non riesce restano le righe di prima, con un avviso.

**[Situazione del giorno](../front-office/situazione-del-giorno.md).**
Il riquadro con i dati della camera restava sopra la schermata aperta con il doppio clic. Ora sparisce.

**[Il check-in di chi non ha ancora un nome](../front-office/arrivo.md).**
Con due persone e un solo nome il conto restava vuoto e la chiusura di tutto il giorno si fermava senza dire dove. Ora il check-in lo
dice prima di registrare, il conto si forma e la chiusura passa: un avviso nomina camera e arrivo. Finché manca la data di nascita
l'imposta di soggiorno è contata per intero, anche a un bambino.

**[La schedina a metà non si perde](../front-office/arrivo.md).**
Con una schedina incompleta, premendo **Conferma** andava perso quello che avevi scritto, per tutti gli occupanti. Ora si salva e la schedina
resta da completare. Una schedina si completa anche dopo la chiusura del giorno, che ora avvisa di quelle a metà. Se il servizio non risponde, quello che hai scritto resta a
video. Vale anche per [Arrivi camping](../front-office/arrivi-camping.md).

**[L'invio automatico aspetta la famiglia intera](../adempimenti/invii-ai-portali.md).**
Se a una persona manca il nome o un dato, l'invio automatico alla Questura non manda nessuno di quella schedina finché non è completa; le
altre partono. Le schedine che aspettano si vedono in **Invii ai portali** e in **Questura e ISTAT**: camera, arrivo, chi manca e da quando,
in rosso se l'arrivo è di oggi o di prima. A mano si può mandare lo stesso, dopo un avviso.

**[Trasferimento di chi non ha ancora un nome](../front-office/trasferimento-ospiti.md).**
Restava nella camera di prima senza che si vedesse. Ora è nell'elenco con gli altri, e la conferma dice chi resta.

**[Trasferimento nella camera di chi è già partito](../front-office/trasferimento-ospiti.md).** Se chi occupava la camera ha fatto il check-out
prima del previsto, il trasferimento si ferma e dice quale arrivo accorciare. Prima l'ospite entrava nell'arrivo già chiuso e non
compariva più fra quelli in casa.

**[Schedine dopo un cambio camera](../front-office/trasferimento-ospiti.md).**
Salvando l'arrivo nella camera nuova, una schedina già inviata poteva ripartire, e chi si spostava da solo prendeva il posto del capofamiglia.
Ora ognuno parte una volta sola e resta nella schedina della sua famiglia, anche quando entra in una camera già occupata.

**[Correzioni dopo l'invio alla Questura](../adempimenti/invii-ai-portali.md).**
Se cambi la data d'arrivo prima dell'invio, la schedina la segue per tutta la famiglia; prima partiva solo il capofamiglia, con la data vecchia.
Se la cambi dopo, o metti un'altra persona al posto di chi è già stato inviato, un avviso dice che cosa correggere sul portale e chi va
ancora inviato. Le schedine rifiutate o completate oltre il termine si vedono fra quelle ferme.

**[Schedine fuori dal registro](../adempimenti/questura-e-istat.md).**
Una schedina completata dopo la chiusura risultava **Nel registro** e non si poteva più correggere. Ora è **Fuori dal registro** e si corregge.

**[L'ospite scelto resta lui](../front-office/arrivo.md).**
Scrivendo un altro nome al posto di un ospite d'archivio, la sua anagrafica prendeva il nome e i dati del nuovo. Ora il programma
chiede se è una correzione o un'altra persona; con **Aggiungi** il primo posto è già dell'ospite scelto. E se il servizio non risponde,
premere di nuovo **Salva** non crea un secondo ospite uguale.

**[Stampa delle schedine](../front-office/arrivo.md).**
Se l'arrivo non ha schedine il programma dice *L'arrivo non ha schedine registrate*, non più un problema imprevisto. Uno dei
moduli delle schedine non si stampava: ora esce.

**[Stampa «Solo senza camera»](../front-office/arrivi-e-partenze.md).**
La stampa degli arrivi previsti con **Solo senza camera** poteva uscire vuota. Ora elenca le prenotazioni a cui manca la camera.

**[Camere che non si leggono](../front-office/prenotazione.md).**
Se manca la rete, il numero scritto nel campo **Camera** non viene accettato e un avviso te lo dice.
