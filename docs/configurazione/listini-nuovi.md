---
title: Listini nuovi
description: "Il listino che calcola da solo i prezzi di prenotazioni e conti: periodi, camere, trattamenti e regole scritte come frasi."
percorso: Configurazione ▸ Listini ▸ Listini nuovi
pagina: Listini.vue
---

# Listini nuovi

Qui scrivi quanto costa dormire da te: i prezzi di una camera sola nei vari periodi, la differenza
delle altre camere e degli altri trattamenti, e le regole (bambini, sconti, soggiorni minimi). Da un
listino attivo Facile Hotel calcola da solo il prezzo di ogni prenotazione.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Listini nuovi**
    - **Quando si usa:** una volta l'anno, prima di aprire le prenotazioni della stagione; poi solo per ritocchi
    - **Se hai un campeggio** la voce del menu si chiama **Listini alloggi**: per le piazzole c'è il [Listino piazzole](listino-piazzole.md)

---

!!! tip "È il tuo primo listino?"

    Questa pagina descrive la schermata. Per imparare a costruire un listino, con i conti spiegati e sei esempi veri,
    parti da [Come funzionano i listini](guida-listini.md).

## A cosa serve

Un hotel vende la doppia in mezza pensione a 118 € a persona in agosto. La superior costa 12 € in più,
il solo pernottamento con colazione 18 € in meno, i bambini pagano metà. Con quattro numeri e una frase
il listino è pronto: quando prendi una prenotazione per due adulti e un bambino in superior, il prezzo
esce già fatto, notte per notte, anche se il soggiorno passa da un periodo all'altro.

Prima di usarlo con i clienti puoi provarlo: il riquadro **Quanto costa?** dice subito quanto paga una
famiglia e perché.

I prezzi delle piazzole si scrivono in [Listino piazzole](listino-piazzole.md).

**Dal 2027 i prezzi si scrivono qui.** [Listino prezzi](listino-prezzi.md) e
[Stagionalità](stagionalita.md) sono le schermate di prima: restano per i prezzi degli anni passati.

## Prima di cominciare

- Le tipologie di camera devono esistere: si creano in [Camere e tipologie](camere-e-tipologie.md).
- I trattamenti (solo pernottamento, colazione, mezza pensione…) si creano in [Trattamenti](trattamenti.md).
- Tieni a portata di mano il listino stampato dell'anno scorso, con le date dei periodi.

## La schermata

![Listini nuovi](../assets/img/configurazione/listini-nuovi.png)

- **Barra dei comandi**: salva, crea, duplica per l'anno dopo, elimina.
- **Testata**: il listino aperto, il suo stato, il pulsante **Quanto costa?** e i pulsanti delle viste.
- **Striscia di stato**: dice se tutti i giorni della stagione hanno un prezzo.
- **Zona di lavoro**: cambia secondo la vista.
- **Quanto costa?**: la prova di un prezzo. Nel **Foglio**, su uno schermo stretto, parte nascosto.

### Le quattro viste

Le viste mostrano e scrivono **gli stessi dati**: puoi passare dall'una all'altra in qualsiasi momento
senza perdere nulla. Il programma ricorda l'ultima che hai scelto.

| Vista | Com'è fatta | Quando conviene |
|---|---|---|
| **Unico** | Prezzi, calendario e regole nella stessa pagina | Hotel e agriturismi con più camere e più trattamenti; per i ritocchi durante l'anno |
| **Foglio** | Una riga per periodo con le date scritte (**Dal**, **Al**) e una colonna per camera | Hai già il listino stampato da ricopiare; villaggi con prezzi a settimana |
| **Calendario** | Il prezzo sotto ogni giorno; scegli i giorni e scrivi il prezzo | B&B e affittacamere; prezzi che cambiano spesso, ponti, eventi, fine settimana |
| **Domande** | Cinque domande, una per volta | È il primo listino che fai e vuoi essere guidato |

La vista **Domande** non c'è per i listini importati da HotWin.

![Vista Foglio](../assets/img/configurazione/listini-nuovi-foglio.png)

![Vista Calendario](../assets/img/configurazione/listini-nuovi-calendario.png)

![Vista Domande](../assets/img/configurazione/listini-nuovi-domande.png)

### Come si compone un prezzo

Per ogni notte il programma:

1. trova il **periodo** di quel giorno e il prezzo della **camera di partenza**;
2. aggiunge o toglie la differenza della **camera** richiesta (o usa il prezzo che hai scritto a mano);
3. aggiunge o toglie la differenza del **trattamento**;
4. se il prezzo è a settimana, lo divide per sette;
5. se il prezzo è a persona, applica a ciascuno la sua riduzione (bambini, terzo adulto…);
6. aggiunge i supplementi a notte (uso singola, soggiorno corto, ospiti oltre i primi).

Poi, sull'intero soggiorno, toglie gli **sconti** (sette notti, prenota prima…) e per ultime aggiunge
**pulizia finale** e **tessera club**, che gli sconti non riducono.

## Campi e indicatori

### Testata

| Elemento | Descrizione |
|---|---|
| **Listino** | Il listino aperto: nome e codice della stagione. *(da salvare)* se è appena nato |
| **Stato del listino** | **In preparazione**, **Attivo** o **Chiuso**: vedi la tabella qui sotto |

| Stato | Cosa comporta |
|---|---|
| **In preparazione** | Lo scrivi e lo provi con calma: le prenotazioni non lo usano |
| **Attivo** | Fa i prezzi delle prenotazioni e dei conti |
| **Chiuso** | Continua a valere per chi ha già prenotato con quella stagione, ma il programma non lo sceglie più da solo per le nuove date |

### Prezzi

| Elemento | Descrizione |
|---|---|
| Nome del periodo | *Bassa*, *Alta*, *Ferragosto*… Si può cambiare |
| **Quando** | Le date del periodo. In **Unico** si leggono soltanto: si cambiano dal calendario |
| **Dal**, **Al** | In **Foglio**, le date del periodo. Un periodo può avere più intervalli (**+ date**) |
| Colonna della camera di partenza | Il prezzo che scrivi tu |
| Colonne delle altre camere | Il prezzo calcolato con la differenza in testa alla colonna, in **€** o in **%** |
| Casella gialla | Prezzo *Scritto a mano: svuota per tornare al prezzo proposto*. Resta com'è anche se cambi il prezzo di partenza |
| **Gli altri trattamenti** | La differenza di ogni trattamento *rispetto a* quello di partenza |
| **Le altre camere** | In **Foglio** e **Calendario**, la differenza di ogni camera *rispetto a* quella di partenza |

Una differenza **0** vuol dire «stesso prezzo». Una casella **vuota** vuol dire che *questo listino non
lo vende*. Le differenze in percentuale si arrotondano all'euro.

### Regole

Ogni regola è una frase con i numeri da completare. Nel listino vedi *solo quelle che usi*; le altre si
aggiungono con **+ Aggiungi una regola…**. Fra parentesi i numeri proposti.

**Per i prezzi a persona**

| Regola | Come funziona |
|---|---|
| **I bambini da … a … anni pagano il …% in meno** (3, 11, 50) | Riduzione per età |
| **Gli infant fino a … anni pagano il …% in meno** (2, 100) | Con 100 non pagano. Senza questa regola pagano intero |
| **Dal 3° adulto in camera si paga il …% in meno** (20) | Vale dal terzo adulto in poi |
| **… adulti e … bambini pagano … quote** (2, 2, 3) | Vale solo per quella composizione esatta e prende il posto delle altre riduzioni. Gli infant non si contano (e senza una riduzione loro pagano intero); i ragazzi contano fra i bambini |
| **Doppia uso singola: … € in più a notte** (25) | Un adulto solo, senza bambini. Non vale nelle tipologie con un posto solo, a meno che la regola non indichi proprio quella tipologia |
| **Sotto le … notti, … € in più a persona a notte** (3, 6) | Chi paga metà prezzo paga metà supplemento |
| **Sconti diversi per età e posto letto** | Una tabella al posto delle frasi su bambini, infant e terzo adulto: vedi sotto |

**Per i prezzi per alloggio**

| Regola | Come funziona |
|---|---|
| **Ogni ospite oltre i primi …: … € in più a notte** (2, 20) | Gli infant non si contano |
| **Sotto le … notti, … € in più a notte** (3, 15) | Supplemento per i soggiorni corti |

**Sconti**

| Regola | Come funziona |
|---|---|
| **Da … notti in su, …% di sconto** (7, 5) | Sull'intero soggiorno |
| **Chi prenota entro il …, …% di sconto** (10) | Guarda la data in cui prendi la prenotazione. La data proposta è 60 giorni prima dell'inizio della stagione |
| **Le prime … camere vendute hanno il …% di sconto** (5, 15) | Conta le prenotazioni già prese; finite le camere si paga il prezzo pieno |

Con almeno due di questi sconti compare **Se valgono più sconti insieme**: *vale solo il più
conveniente* (proposto) oppure *si sommano*, cioè si applicano uno dopo l'altro.

**Importi in più**

| Regola | Come funziona |
|---|---|
| **Pulizia finale: … € a soggiorno** (50) | Una volta sola |
| **Tessera club: … € a persona a settimana** (42) | La settimana iniziata si paga intera; gli infant non pagano |

**Famiglie in più camere** — valgono nella
[prenotazione con più camere](../front-office/prenotazione-piu-camere.md) di tipo famiglia, non nel
riquadro **Quanto costa?**

| Regola | Proposta |
|---|---|
| **Una famiglia in … o più camere ha il …% di sconto** | 2, 10 |
| **Una famiglia in … o più camere paga … € in meno a soggiorno** | 2, 50 |
| **Una famiglia in … o più camere paga … € in più a soggiorno** | 2, 350 |

**Soggiorno minimo e giorno di arrivo** — sono **avvisi**: il programma li segnala, ma non impedisce di
prenotare.

| Regola | Come funziona |
|---|---|
| **Non si vendono meno di … notti** (2) | Per tutta la stagione |
| **Per chi arriva dal … al … non meno di … notti** (7) | Solo per gli arrivi in quelle date |
| **Si arriva solo di sabato** / **Si arriva solo di domenica** | Per tutta la stagione |
| **Dal … al … si arriva solo di sabato** / **…solo di domenica** | Solo in quelle date |

Le frasi con le date di arrivo si possono aggiungere più volte; tutte le altre una sola.

**La tabella per età e posto letto.** *Quanto si toglie per età e posto letto, in % · 0 = prezzo intero,
100 = gratis*: una riga per **Adulti**, **Bambini** e **Infant** (con **+ Ragazzi** anche i ragazzi), gli
anni di ogni fascia e una colonna per letto, dal 1° al 5°. Dal quinto letto in poi vale la colonna del
5°. Gli adulti cominciano dopo la fascia più alta.

### Quanto costa?

| Elemento | Descrizione |
|---|---|
| **Arrivo**, **Notti** | Le date della prova. Proposte: il primo giorno con un prezzo, 7 notti |
| **Camera**, **Trattamento** | Cosa chiede il cliente |
| **Adulti**, **Ragazzi**, **Bambini**, **Infant** | Quante persone, con gli anni di ogni fascia |
| **Prenota il** | Compare se una regola dipende dalla data di prenotazione |
| **Camere già vendute** | Compare se una regola vale per le prime camere vendute |
| Totale e righe | Il prezzo pieno, poi ogni regola applicata con il suo importo |
| Righe arancioni | Il soggiorno non rispetta il minimo di notti o il giorno di arrivo |

Il riquadro calcola mentre scrivi, con il listino che hai davanti **anche se non è salvato**, e non
registra nulla.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva il listino. È spento se non hai cambiato nulla |
| **Nuovo** | Crea un listino con le domande iniziali |
| **Nuovo anno** | *Lo stesso listino per l'anno dopo, con i prezzi aumentati*. Solo su un listino salvato |
| **Rileggi** | Riapre il listino com'è salvato |
| **Elimina** | Cancella il listino, se nessuna prenotazione lo usa |
| **Da HotWin**, **Porta qui i listini di HotWin** | Importa i listini scritti con HotWin. Ci sono solo se ne esistono |
| **Quanto costa?** | Mostra o nasconde la prova di un prezzo |
| **Unico**, **Foglio**, **Calendario**, **Domande** | Cambiano vista |
| **+ Aggiungi una camera…** | Aggiunge la colonna di un'altra tipologia |
| **Aggiungi un periodo** | In **Foglio**, una riga nuova |
| **+ date** | In **Foglio**, un altro intervallo per lo stesso periodo |
| **+ Aggiungi una regola…** | Aggiunge una frase |
| **Togli** | Elimina la regola |

Quando nel calendario scegli dei giorni compare una barra:

| Comando | Effetto |
|---|---|
| *tutti i giorni* / *solo venerdì e sabato* / *solo sabato* / *solo da domenica a giovedì* | A quali giorni, fra quelli scelti, si applica il prezzo |
| Casella *prezzo* e **Applica** | Dà quel prezzo ai giorni scelti |
| Pulsanti colorati | Assegnano ai giorni un periodo che c'è già |
| **Chiuso** | Toglie il prezzo: quei giorni non si vendono. Solo con *tutti i giorni* |
| X | *Annulla la scelta* |

## Come si fa

### Creare il primo listino

1. Premi **Crea il primo listino** (se ne hai già uno, **Nuovo**).
2. Alla domanda *Che struttura hai?* scegli **Villaggio**, **Hotel**, **B&B** o **Agriturismo**. Serve solo a partire con la vista più adatta. Per l'agriturismo rispondi anche a *Fai anche da mangiare?*
3. Scrivi il **Nome del listino**, la **Stagione** e il **Codice**. *Il codice resta uguale da un anno all'altro, la stagione cambia: per esempio codice HOT, stagione 2027.*
4. Scegli **La camera che vendi di più** e **Il trattamento più richiesto**: scriverai i prezzi solo di questi, gli altri si calcolano con la differenza.
5. Controlla **Il prezzo è** (a persona o per alloggio) e **Per ogni** (notte o settimana).
6. Premi **Continua**. Si apre il listino vuoto, in preparazione.

!!! warning "Scegli bene camera, trattamento e tipo di prezzo"

    La camera e il trattamento di partenza, *a persona / per alloggio* e *notte / settimana* si scelgono
    solo qui. Se sbagli, elimina il listino e rifallo: prima di averlo riempito costa un minuto.

### Esempio 1: un B&B con il Calendario

Prezzo **per alloggio a notte**, camera di partenza *doppia*, trattamento *colazione*. Bassa stagione
70 €, luglio e agosto 90 €, Ferragosto 120 €.

1. Crea il listino scegliendo **B&B**: si apre la vista **Calendario**.
2. Clicca il 1° maggio, poi il 30 giugno. Sopra il calendario compare la barra dei giorni scelti.
3. Scrivi `70` e premi **Applica**. Sotto ogni giorno compare 70.
4. Fai lo stesso dal 1° al 30 settembre con `70`: il programma riconosce il prezzo e usa lo stesso periodo.
5. Dal 1° luglio al 31 agosto scrivi `90`.
6. Dall'8 al 20 agosto scrivi `120`: questi giorni prendono il prezzo nuovo, gli altri restano a 90.
7. In **Le altre camere** scrivi la differenza: superior `25`, family `40`.
8. In **Gli altri trattamenti** scrivi `-8` per il solo pernottamento.
9. Da **+ Aggiungi una regola…** scegli **Ogni ospite oltre i primi …** e lascia 2 ospiti, 20 €.
10. Controlla con **Quanto costa?**: devono uscire i conti della tabella.
11. Premi **Salva**.

| Prova | Conto | Totale |
|---|---|---|
| 6 agosto, 3 notti, doppia, 2 adulti | 90 + 90 + 120 | **300,00 €** |
| 6 agosto, 3 notti, superior, 3 adulti | 115 + 115 + 145, più 3 × 20 per il terzo ospite | **435,00 €** |
| 29 giugno, 4 notti, family, solo pernottamento, 2 adulti e 2 bambini | 102 + 102 + 122 + 122, più 4 × 2 × 20 per i due ospiti in più | **608,00 €** |

Aggiungendo **Sotto le 3 notti, 15 € in più a notte**, due notti in doppia dal 1° luglio fanno
(90 + 15) × 2 = **210,00 €**.

### Esempio 2: un hotel con la vista Unico

Prezzo **a persona a notte**, camera di partenza *doppia*, trattamento *mezza pensione*.

| Periodo | Date | Prezzo |
|---|---|---|
| Bassa | 1/5 – 11/6 e 12/9 – 30/9 | 62 € |
| Media | 12/6 – 9/7 e 1/9 – 11/9 | 74 € |
| Alta | 10/7 – 6/8 e 22/8 – 31/8 | 92 € |
| Altissima | 7/8 – 21/8 | 118 € |

1. Crea il listino scegliendo **Hotel**: si apre la vista **Unico**.
2. Nel calendario clicca il primo e l'ultimo giorno di ogni intervallo, scrivi il prezzo e premi **Applica**.
3. Nella tabella dei prezzi cambia i nomi *Periodo 1*, *Periodo 2*… in *Bassa*, *Media*, *Alta*, *Altissima*.
4. Aggiungi le altre camere con **+ Aggiungi una camera…** e scrivi la differenza in testa alla colonna: superior `12` in €, family `20` in %.
5. In **Gli altri trattamenti** scrivi `-18` per la camera e colazione e `9` per la pensione completa.
6. Aggiungi le regole: bambini da 3 a 11 anni 50% in meno; dal 3° adulto 20% in meno; 2 adulti e 2 bambini pagano 3 quote; doppia uso singola 25 €; da 7 notti in su 5% di sconto.
7. Controlla con **Quanto costa?**, poi premi **Salva**.

| Prova | Conto | Totale |
|---|---|---|
| 12 agosto, 7 notti, doppia, mezza pensione, 2 adulti e 2 bambini | 118 × 3 quote × 7 = 2.478, meno 5% | **2.354,10 €** |
| Lo stesso con 2 adulti e 1 bambino | 118 × 3 × 7 = 2.478, meno 413 del bambino, meno 5% | **1.961,75 €** |
| 12 agosto, 3 notti, superior, colazione, 1 adulto | (118 + 12 − 18 + 25) × 3 | **411,00 €** |

**Se valgono più sconti insieme.** Aggiungi **Chi prenota entro il 31/03/2027, 10% di sconto**. Due
adulti in doppia, sette notti dal 12 agosto, prenotando il 1° marzo: il prezzo pieno è 1.652 €. Con
*vale solo il più conveniente* si toglie il 10% e restano **1.486,80 €**; con *si sommano* si toglie il
10% e poi il 5%, e restano **1.412,46 €**.

### Esempio 3: un villaggio con il Foglio

Prezzo **a persona a settimana**, camera di partenza *doppia*, trattamento *pensione completa*, stesse
date dell'esempio 2 con prezzi 420, 560, 735 e 945 €.

1. Crea il listino scegliendo **Villaggio**: si apre il **Foglio**, con la tabella per età e posto letto già pronta.
2. Per ogni periodo scrivi nome, **Dal**, **Al** e prezzo. Per il secondo intervallo premi **+ date**. ++enter++ scende alla casella sotto.
3. Scrivi le differenze: superior `10` in %, family `15` in %; mezza pensione `-28`, all inclusive `105`.
4. Compila la tabella: adulti 0, 0, 20, 25, 25; bambini 50, 50, 60, 50, 50; infant 100 in tutte le caselle.
5. Aggiungi **Chi prenota entro il 31/03/2027, 10% di sconto** e **Tessera club: 42 € a persona a settimana**.
6. Controlla con **Quanto costa?**, poi premi **Salva**.

| Prova | Conto | Totale |
|---|---|---|
| 12 agosto, 7 notti, doppia, pensione completa, 2 adulti e 2 bambini | 945 × (1 + 1 + 0,40 + 0,50) = 2.740,50, più 4 tessere da 42 | **2.908,50 €** |
| 1° giugno, 7 notti, 2 adulti e 3 bambini, prenotato il 1° marzo | 420 × 3,40 = 1.428, meno 10%, più 5 tessere | **1.495,20 €** |

Il terzo letto occupato da un bambino paga il 40% (sconto 60), il quarto e il quinto il 50%. La tessera si
aggiunge dopo lo sconto: il 10% non la tocca.

### Seguire le Domande

1. Premi **Domande**.
2. Scrivi periodi e prezzi della camera di partenza, poi premi **Avanti**.
3. Alla domanda *In quali giorni?* clicca il primo e l'ultimo giorno, poi il periodo. I giorni bianchi restano chiusi.
4. Scrivi *Quanto cambiano le altre camere e gli altri trattamenti?*
5. Premi **Usa** accanto alle regole che ti servono e correggi i numeri.
6. Rileggi il riepilogo *Ecco il tuo listino. Ti torna?* e premi **Salva il listino**.

### Dare un prezzo al fine settimana o a un ponte

1. Nel calendario clicca il primo e l'ultimo giorno.
2. Scegli *solo venerdì e sabato*.
3. Scrivi il prezzo e premi **Applica**. Solo quei giorni cambiano: un prezzo per certi giorni della settimana prevale su quello del periodo.

### Attivare il listino

1. Controlla la striscia di stato: *Tutti i giorni hanno un prezzo.*, oppure i giorni senza prezzo sono quelli in cui sei chiuso.
2. Prova due o tre soggiorni veri dell'anno scorso con **Quanto costa?**
3. In **Stato del listino** scegli **Attivo**.
4. Premi **Salva**. Se è il primo listino attivo, contando anche quelli delle piazzole, compare *Attivare il primo listino?*
5. Leggi bene e premi **Attiva**; se non sei pronto premi **Indietro** e rimetti **In preparazione**. Compare *&lt;listino&gt; salvato* e da quel momento le prenotazioni usano questi prezzi.

!!! warning "Dopo l'attivazione HotWin non apre più la ditta"

    Con il primo listino attivo la ditta si usa solo da Facile Hotel: il programma desktop HotWin si
    rifiuta di aprirla e di importarci dati. Attiva il listino quando tutte le postazioni sono pronte a
    lavorare con Facile Hotel. Vedi [Passare da HotWin](../introduzione/passare-da-hotwin.md).

### Preparare l'anno dopo

1. Apri il listino di quest'anno e, se hai modifiche in sospeso, salvalo.
2. Premi **Nuovo anno**.
3. Controlla **Nome** e **Stagione**, scrivi l'**Aumento %** (proposto 3; negativo per ribassare).
4. Premi **Crea**. Si apre il listino nuovo, in preparazione, con le stesse date un anno dopo.
5. Ricontrolla le date che devono cadere di sabato o di domenica: si spostano le date, non i giorni della settimana.
6. Aggiorna a mano gli importi in euro delle regole (pulizia, tessera, uso singola…): l'aumento non li tocca.
7. Quando è pronto, attivalo.

### Portare qui i listini di HotWin

1. Premi **Da HotWin** o, se non c'è ancora nessun listino, **Porta qui i listini di HotWin**.
2. Alla domanda *Portare qui i listini di HotWin?* premi **Importa**.
3. Leggi il riepilogo: elenca i listini non toccati, i prezzi a zero e i punti da controllare.
4. Apri ogni listino, provalo con **Quanto costa?** e, quando è giusto, portalo ad **Attivo**.

L'importazione si può ripetere: i listini attivi, chiusi o modificati qui non si toccano.

## Controlli e messaggi

### Striscia di stato

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Tutti i giorni hanno un prezzo.* | Il listino copre tutta la stagione | Niente |
| *&lt;n&gt; giorni senza prezzo, il primo è il &lt;gg/mm&gt;. Se siete chiusi va bene così.* | Ci sono giorni bianchi nel calendario | Se sei aperto, assegna un prezzo a quei giorni |
| *Scegli i primi giorni nel calendario e scrivi il prezzo.* | Il listino è vuoto | Comincia dal calendario |
| *Aggiungi un periodo, le sue date e il prezzo.* | Il listino è vuoto, vista **Foglio** | Premi **Aggiungi un periodo** |
| *&lt;Periodo&gt; e &lt;Periodo&gt; hanno giorni in comune, dal &lt;gg/mm&gt; al &lt;gg/mm&gt;: correggi le date prima di salvare.* | Lo stesso giorno sta in due periodi | Correggi **Dal** e **Al** |

### Creazione

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Servono almeno una camera e un trattamento negli archivi.* | Mancano tipologie o trattamenti | Creali, poi torna qui |
| *Scrivi un nome per il listino.* / *Servono il codice e la stagione.* | Campo vuoto | Compilalo |
| *Il listino &lt;codice&gt; &lt;stagione&gt; esiste già: cambia il codice o la stagione.* | C'è già un listino uguale | Cambia uno dei due |
| *Il codice &lt;codice&gt; è già di un listino piazzole: per gli alloggi scegli un altro codice* | Un codice vale solo per le camere o solo per il campeggio, in tutte le stagioni | Scrivi un altro **Codice** |

### Quanto costa? e prenotazioni

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scrivi un prezzo per qualche giorno: qui vedrai subito quanto paga un cliente.* | Il listino è vuoto | Scrivi il primo prezzo |
| *Una notte chiusa o senza prezzo: &lt;data&gt;* | Il soggiorno tocca un giorno bianco | Dai un prezzo a quel giorno |
| *&lt;n&gt; notti chiuse o senza prezzo, la prima è il &lt;data&gt;* | Come sopra, per più notti. Esempio: sette notti dal 27 settembre con il listino che finisce il 30 | Dai un prezzo ai giorni o accorcia il soggiorno |
| *La camera &lt;codice&gt; non è nel listino* | La differenza di quella camera è vuota | Scrivi la differenza (0 se costa uguale) |
| *Il trattamento &lt;codice&gt; non è nel listino* | La differenza di quel trattamento è vuota | Come sopra |
| *Il prezzo non si può calcolare. &lt;motivo&gt;. Scrivi a mano il prezzo delle notti che mancano, oppure usa «Conto manuale»* | Nella prenotazione, per uno dei motivi qui sopra | Correggi il listino o scrivi il prezzo a mano |
| *Il listino &lt;codice&gt; &lt;stagione&gt; è ancora in preparazione e non dà prezzi: attivalo da Listini* | Nel [ricalcolo delle prenotazioni](../front-office/ricalcolo-prenotazioni.md) | Attiva il listino |

### Modifica e salvataggio

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Niente da salvare* | Non hai cambiato nulla | Niente |
| *Sono più di due anni: controlla le date* / *La seconda data viene prima della prima* | Date scritte male | Correggile |
| *Così la regola non varrebbe mai: controlla i numeri* | Numeri impossibili in una frase | Correggi la frase |
| *Due età hanno anni in comune: correggile prima di salvare* | Fasce d'età sovrapposte | Correggi gli anni |
| *Le età di &lt;fascia&gt; e &lt;fascia&gt; hanno anni in comune* | Come sopra | Come sopra |
| *Nelle stesse date si arriva solo di sabato e solo di domenica: così non arriva nessuno* | Due regole si contraddicono | Togline una |
| *In &lt;periodo&gt; il prezzo di &lt;camera e trattamento&gt; non arriva sopra lo zero: controlla le differenze* | Le differenze in meno superano il prezzo | Riduci la differenza o scrivi il prezzo a mano |
| *Un prezzo non può essere sotto zero* | Prezzo negativo | Correggilo |
| *&lt;periodo&gt; e &lt;periodo&gt; hanno giorni in comune* | Date sovrapposte | Correggi le date |
| *&lt;periodo&gt;: le date non sono in ordine* | **Al** viene prima di **Dal** | Correggi le date |
| *La tipologia di camera &lt;codice&gt; non esiste più* / *Il trattamento &lt;codice&gt; non esiste più* | Eliminati dagli archivi | Togli la voce dal listino o ricreala. Nel listino la vedi come *(non è più in archivio)* |
| *I codici del listino hanno da 1 a 4 caratteri* | Codice o stagione troppo lunghi | Accorciali |
| *Un numero o una data del listino non è valido: ricontrolla quello che hai scritto* | Valore non riconosciuto | Ricontrolla le ultime modifiche |
| *Il listino è stato modificato da un altro utente: premi Rileggi e riscrivi le tue modifiche* | Due persone sullo stesso listino | Premi **Rileggi** |
| *Il listino non c'è più: è stato eliminato da un altro utente* | Cancellato da un'altra postazione | Scegline un altro |
| *Ci sono modifiche non salvate* / *Le modifiche a &lt;listino&gt; andranno perse.* | Stai lasciando un listino modificato | **Lascia** per perderle, altrimenti torna indietro e salva |
| *Togliere &lt;periodo&gt;?* / *I suoi giorni restano senza prezzo.* | Cestino di un periodo con date | Conferma o torna indietro |
| *Togliere &lt;camera&gt; dal listino?* / *Si perdono anche i suoi prezzi scritti a mano.* | Hai svuotato la differenza di una camera con prezzi a mano | Conferma o torna indietro |
| *Togliere la regola?* / *«&lt;regola&gt;» non si potrà riscrivere da qui.* | Regola importata che le frasi non sanno scrivere | Toglila solo se sei sicuro |
| *Attivare il primo listino?* / *Da ora la ditta si usa solo da Facile Hotel: HotWin non la aprirà più, nemmeno per l'hotel. Se non sei pronto, premi Indietro e lascia il listino in preparazione.* | Nessun altro listino è attivo, né delle camere né delle piazzole | **Attiva** solo se tutti lavorano già con Facile Hotel |

### Nuovo anno ed eliminazione

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Salva prima le modifiche: il nuovo anno parte dal listino salvato* | Modifiche in sospeso | Salva, poi ripeti |
| *Il listino &lt;codice&gt; &lt;stagione&gt; esiste già: scegli un altro codice* | L'anno dopo c'è già | Aprilo, oppure cambia la stagione |
| *Portare qui i listini di HotWin?* / *Arrivano in preparazione, da controllare prima di attivarli. Quelli già attivi, chiusi o modificati qui non si toccano.* | Hai premuto **Da HotWin** | **Importa** per procedere |
| *Salva prima le modifiche al listino aperto* | Hai modifiche in sospeso | Premi **Salva** e ripeti |
| *Non toccato, &lt;listino&gt;: è stato modificato con il programma web, per rifarlo va prima eliminato* | Dopo l'importazione: quel listino lo hai già cambiato | Niente, oppure eliminalo e importa di nuovo |
| *Eliminare &lt;listino&gt;?* / *Il listino non si potrà recuperare.* | Hai premuto **Elimina** | Conferma solo se sei sicuro |
| *Il listino è usato da prenotazioni o arrivi: si può chiudere, non eliminare* | Qualcuno ha già prenotato | Porta lo stato a **Chiuso** |
| *Un altro listino prende i prezzi da questo: non si può eliminare* | Listini collegati | Elimina prima l'altro |

## Note

- **Cambiare il listino non cambia chi ha già prenotato.** La prenotazione conserva il prezzo di ogni
  notte pattuito quel giorno. Si rifà solo se cambi il soggiorno o chiedi il ricalcolo.
- **Un prezzo che manca non diventa mai zero**: il programma dice che non si può calcolare e perché.
- **Soggiorno a cavallo di due stagioni**: le notti fuori dal listino usano l'altro listino con lo stesso
  codice che copre quei giorni, se non è in preparazione. Per questo conviene tenere lo stesso codice
  ogni anno. Un buco dentro la stagione, invece, resta un giorno non venduto.
- **Supplementi e sconti scelti a mano** nella prenotazione ([Supplementi](supplementi.md),
  [Sconti](sconti.md)) si aggiungono al prezzo del listino.
- **Nuovo anno** aumenta i prezzi dei periodi, quelli scritti a mano e le differenze in euro, arrotondati
  all'euro. Non aumenta le differenze in percentuale né gli importi in euro delle regole.
- Dopo **Nuovo anno** ricontrolla le frasi con una data, come **Chi prenota entro il …**: la data si sposta
  di un anno, ma il testo che compare nel conto resta quello vecchio finché non ritocchi la frase.
- Se cambi pagina del programma le modifiche non salvate restano; se chiudi la scheda del browser te ne
  viene chiesta conferma.
- **Listini importati da HotWin**: nascono in preparazione, con il prezzo dell'adulto nel 1° letto, la
  scelta del **Trattamento** e, per ogni prezzo, la tabella *Prezzi per età e posto letto*. Non hanno la
  vista **Domande** né le differenze, e hanno meno regole a frasi.


## Vedi anche

- [Come funzionano i listini](guida-listini.md)
- [Casi svolti](listini-casi.md)
- [Quando il prezzo non torna](listini-problemi.md)
- [Camere e tipologie](camere-e-tipologie.md)
- [Trattamenti](trattamenti.md)
- [Scheda della prenotazione](../front-office/prenotazione.md)
- [Prenotazione con più camere](../front-office/prenotazione-piu-camere.md)
- [Ricalcolo prenotazioni](../front-office/ricalcolo-prenotazioni.md)
- [Portali](../front-office/portali.md)
- [Passare da HotWin](../introduzione/passare-da-hotwin.md)
