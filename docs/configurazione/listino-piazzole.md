---
title: Listino piazzole
description: "I prezzi del campeggio: piazzola, persone, auto, cane, corrente, sconti e stagionali, con la prova di quanto paga un cliente."
percorso: Configurazione ▸ Listini ▸ Listino piazzole
pagina: ListinoPiazzole.vue
---

# Listino piazzole

Qui scrivi i prezzi del campeggio: la piazzola, le persone, quello che portano (auto, cane, corrente), gli sconti e i
prezzi per chi resta mesi. Mentre scrivi, **Quanto costa?** dice quanto paga un cliente.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Listino piazzole**
    - **Quando si usa:** una volta l'anno, prima di aprire la stagione; poi solo per ritocchi

---

## A cosa serve

Un campeggio si paga in tanti modi: piazzola e persone, un prezzo che comprende tutto, oppure solo le voci. Qui scegli la
tua formula e trovi già pronte le righe da riempire. Con venti numeri il programma calcola per esempio una famiglia con
il camper che arriva in bassa stagione e riparte in media, notte per notte.

| Se vuoi… | Leggi |
|---|---|
| capire la schermata e scrivere il primo listino | questa pagina |
| scrivere sconti, tessere, pacchetti e supplementi | [Regole e offerte](listino-piazzole-regole.md) |
| vedere tre listini interi con i conti fatti | [Esempi completi](listino-piazzole-esempi.md) |
| gestire le tessere e i prezzi di stagionali e rimessaggio | [Tessere e stagionali](listino-piazzole-tessere-stagionali.md) |

La voce compare nel menu quando hai almeno una piazzola o una categoria del campeggio. 

Il listino attivo fa il prezzo delle [prenotazioni](../front-office/prenotazione-piazzola.md) e degli
[arrivi in piazzola](../front-office/arrivo-piazzola.md), con mezzo, voci, tessera e notti vuote. Il *Listino camping di
HotWin* serve solo agli arrivi del vecchio camping, e si vede finché ce ne sono da chiudere.

## Prima di cominciare

- **Le categorie delle piazzole** (Standard, Comfort, Vista mare…) si creano nella scheda **Campeggio** di
  [Camere e tipologie](camere-e-tipologie.md). Il prezzo si scrive per categoria, non per ogni piazzola.
- **Le voci di addebito** sono le righe che il cliente legge sul conto e danno l'aliquota IVA. Ne servono almeno una per
  la piazzola e una per le persone; conviene averne una anche per i servizi. Si creano in
  [Voci di addebito](voci-di-addebito.md), con il loro reparto.
- **Un trattamento senza pasti**, di solo pernottamento, in [Trattamenti](trattamenti.md).
- Tieni a portata di mano il listino stampato, con le date.

!!! warning "Attivare il primo listino chiude HotWin"

    Quando attivi il primo listino, del campeggio o dell'hotel, la ditta si usa solo da Facile Hotel: HotWin non la apre
    più, **nemmeno per l'hotel**. Finché nessun listino è attivo, un avviso in alto lo ricorda. **In preparazione** non
    cambia niente: scrivi e prova con calma. Vedi [Passare da HotWin](../introduzione/passare-da-hotwin.md).

## La schermata

![Listino piazzole](../assets/img/configurazione/listino-piazzole.png)

- **In alto** i comandi, il listino aperto, il suo stato e le quattro schede.
- **Prezzi**: piazzole, persone, date e voci di addebito.
- **Voci**: auto, cane, corrente, visitatori e tutto quello che si paga in più.
- **Regole**: sconti, durata, pacchetti, piazzola vuota, minimo di persone, tessere.
- **Stagionali**: i prezzi per chi tiene la piazzola per mesi.
- **A destra** la prova **Quanto costa?**

Sotto quasi ogni regola una riga con una barra viola fa un esempio **con i tuoi prezzi**: se la cifra non ti torna, la
regola è scritta male.

### Le tre caselle

| Casella | Che cosa vuol dire |
|---|---|
| Vuota, con scritto *manca* | Il prezzo non c'è: quel soggiorno non si può calcolare |
| `0` | Gratis |
| Barrata, *chiusa* o *non c'è* | In quel periodo non si vende |

Una piazzola si chiude con i tre puntini accanto alla casella, **Non si vende in questo periodo**. Scrivendo un prezzo si
riapre. Una categoria senza nemmeno un prezzo è *non in vendita* con questo listino.

### Come si scrivono i numeri

La virgola separa i decimali: `0,45`. Il punto va bene per le migliaia (`1.250`) e, se dopo non ha tre cifre, anche per i
decimali (`12.50`). ++enter++ scende alla casella sotto: puoi scrivere una colonna intera senza toccare il mouse.

### Come si compone il prezzo

Ogni notte ha il prezzo della **sua** fascia di date, non di quella dell'arrivo.

1. La **piazzola**, secondo la categoria.
2. Le **persone**, secondo l'età. Se nella piazzola ne sono comprese alcune, non pagano quelle a tariffa più alta: si paga
   chi è in più.
3. Le **voci**: mezzo, auto, cane, corrente.
4. Supplementi, sconti e importi una tantum: l'ordine preciso, con un conto completo, è in
   [Regole e offerte](listino-piazzole-regole.md).

Chi è gratis non occupa un posto fra le persone comprese. Con due comprese, fra due adulti, un ragazzo e un neonato si
paga soltanto il ragazzo.

## Campi e indicatori

### In alto

| Elemento | Descrizione |
|---|---|
| **Listino** | Nome, codice e stagione. *(da salvare)* se è appena nato |
| **Stato del listino** | **In preparazione**: lo scrivi e lo provi. **Attivo**: è in uso, e deve essere completo. **Chiuso**: è finito, resta in archivio |

### Prezzi

| Elemento | Descrizione |
|---|---|
| **+ Fascia** | Aggiunge una colonna: *Bassa*, *Media*, *Ponti*… Il nome si cambia nella casella |
| **Piazzola, a notte** | Un prezzo per categoria e fascia |
| **Quante persone sono già comprese** | Quante persone paga già la piazzola. Può cambiare da una fascia all'altra. `0` = nessuna |
| **Persone, a notte** | Un prezzo per età. Di ogni fascia scrivi fino a che età arriva: quella dopo si adatta da sola |
| **Diverso per categoria** | Apre una riga per ogni categoria. Dove la casella è vuota vale il prezzo di tutte, scritto sotto |
| **+ Fascia d'età (anziani, neonati…)** | Aggiunge una tariffa: *da* oppure *fino a* una certa età |
| **Quando valgono le fasce** | Le date di ogni fascia. **+ date** aggiunge un altro intervallo; **Scegli sul calendario** le assegna cliccando i giorni |
| **Voce di addebito della piazzola**, **Voce di addebito delle persone** | Le righe che si leggono sul conto. *voci diverse* se le età ne hanno più d'una |
| **Trattamento di solo pernottamento** | Quello che prendono le prenotazioni delle piazzole |
| **La piazzola si libera entro le** | L'ora di partenza |
| **È il listino proposto per le piazzole nelle prenotazioni nuove** | Il listino del campeggio da proporre. Si salva appena la premi, senza **Salva** |

![Date e voci di addebito](../assets/img/configurazione/listino-piazzole-date.png)

### Voci

| Elemento | Descrizione |
|---|---|
| Nome | Quello che si legge nel conto: *Auto*, *Cane* |
| Come si paga | *a notte*, *a giorno di presenza*, *una volta a soggiorno*, *a consumo*, *se si parte in ritardo*: vedi sotto |
| **sul conto:** | La voce di addebito. All'inizio è quella della piazzola: premila per cambiarla |
| **Altro** | Apre le altre scelte della voce |
| **Che cos'è** | *Mezzo (tenda, camper…)*, *Auto o moto*, *Tenda in più*, *Animale*, *Visitatore*, *Corrente*, *Partenza in ritardo*, *Altro* |
| **Quanti sono già compresi** | Con `1` la prima auto non si paga e la seconda sì |
| **Si paga per:** | Solo per un mezzo: tenda, camper, roulotte, furgone. La voce entra da sola quando il mezzo del cliente è quello |
| **Si propone da sola nella prenotazione** | La voce è già spuntata |
| **Gli sconti valgono anche su questa voce** | Senza spunta gli sconti non la toccano. È spenta all'inizio, anche per i mezzi |
| **Prezzo diverso secondo la categoria** | Una riga per categoria |
| **Non disponibile in:** | Le fasce in cui la voce non c'è, per esempio il cane in alta stagione |

![Voci](../assets/img/configurazione/listino-piazzole-voci.png)

| Come si paga | Che cosa conta | Esempio |
|---|---|---|
| **a notte** | Le notti | Auto 4 €: 5 notti, 20 € |
| **a giorno di presenza** | I giorni in cui c'è | Visitatore 5 €: 3 giorni, 15 € |
| **una volta a soggiorno** | Una volta sola, al prezzo della fascia d'arrivo | Scelta della piazzola 10 € |
| **a consumo** | Quello che si legge sul contatore, meno i **Compresi ogni giorno**. Un prezzo unico per tutto l'anno, fino a tre decimali | 0,45 € a kWh, 3 compresi: in 5 notti si leggono 27 kWh, se ne pagano 12, 5,40 € |
| **se si parte in ritardo** | *un importo fisso*, *un tanto all'ora* (con le **Prime ore comprese**) o *una percentuale dell'ultima notte* | 2,50 € l'ora, la prima compresa: 4 ore di ritardo, 7,50 € |

### Quanto costa?

![Quanto costa?](../assets/img/configurazione/listino-piazzole-quanto-costa.png){ width="250" }

| Elemento | Descrizione |
|---|---|
| **Arrivo**, **Partenza**, **Categoria**, **Mezzo** | Il soggiorno da provare |
| **Lunghezza del mezzo (m)** | Compare se una regola la usa |
| **Adulti**, **Età dei bambini** | Le età separate da una virgola: `8, 1`. Con una tariffa per anziani si chiama **Età di bimbi e anziani** |
| **Tessera** | Quella del cliente. Una sola |
| **Prenota il** | Compare se una regola guarda quando si prenota |
| **Notti vuota** | Quante notti la piazzola resta senza nessuno. La prova usa le ultime |
| **In più:** | Le voci scelte. Per la corrente a consumo scrivi quanto si è letto, per il ritardo quante ore |
| *Usato un pacchetto.* | Con **Fai il prezzo senza** vedi il totale normale, con **Lascia decidere al listino** torna |
| *Con il pacchetto «&lt;nome&gt;» costerebbe &lt;importo&gt; in più: non è stato usato.* | Il prezzo normale conviene al cliente. **Usalo lo stesso** lo applica |
| *Da misurare alla partenza, non nel totale: …* | Corrente a consumo e partenza in ritardo, finché non scrivi quanto |

Il riquadro usa quello che hai davanti, **anche se non è salvato**, e non registra niente.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo** | Crea un listino partendo da una formula |
| **Salva** (++f2++) | Salva il listino. In preparazione si salva anche a metà |
| **Nuovo anno** | *Lo stesso listino per l'anno dopo, con i prezzi aumentati* |
| **Copia periodi** | *Prende fasce e date da un altro listino, senza i prezzi*. Va bene anche un listino dell'hotel |
| **Rileggi** | Riapre il listino com'è salvato |
| **Elimina** | Cancella il listino |
| **Quanto costa?** | Mostra o nasconde la prova |

## Come si fa

### Creare il primo listino

![Le tre formule](../assets/img/configurazione/listino-piazzole-formule.png)

1. Premi **Crea il primo listino** (se ne hai già uno, **Nuovo**).
2. Alla domanda *Come si paga nel tuo campeggio?* scegli la formula.
3. Scrivi **Nome del listino**, **Stagione** e **Codice**. Il codice resta uguale ogni anno (`CAMP`), la stagione cambia (`2027`).
4. In **Fasce di prezzo** lascia *Bassa, Media e Alta*, oppure prendi quelle di un altro listino.
5. Controlla il trattamento e le due voci di addebito. Se una manca, creala dal collegamento: quello che hai scritto resta.
6. Premi **Continua**. Si apre il listino, in preparazione, con le righe vuote.

![Listino nuovo](../assets/img/configurazione/listino-piazzole-nuovo.png)

La formula prepara soltanto le righe: dopo puoi cambiare tutto, e anche mescolare. Per esempio due persone comprese in
bassa e nessuna in agosto.

| Il listino stampato dice… | Formula |
|---|---|
| «Piazzola 25 €, adulto 10 €, bambino 6 €» | **Piazzola + persone** |
| «Piazzola con 2 persone 34 €, persona in più 9 €» | **Tutto compreso** |
| «Adulto 9 €, tenda 11 €, camper 18 €, auto 4 €» | **A voci** |

### Piazzola + persone

1. In **Piazzola, a notte** scrivi i prezzi di ogni categoria: Standard `20`, `25`, `30`; Comfort `24`, `30`, `38`.
2. In **Quante persone sono già comprese** scrivi `2` in *Bassa* e lascia `0` nelle altre.
3. In **Persone, a notte** scrivi Adulti `8`, `10`, `12`; Ragazzi `5`, `6`, `8`; Bimbi `0` ovunque.
4. In **Quando valgono le fasce** scrivi le date: Bassa 1/4 – 14/6 e, con **+ date**, 8/9 – 15/10; Media 15/6 – 19/7 e 25/8 – 7/9; Alta 20/7 – 24/8.
5. Nella scheda **Voci** scrivi Auto `3`, `4`, `5`; Cane `2`, `3`, `4`; Corrente `3`, `3`, `4`; Visitatore `4`, `5`, `6`. In **Altro** dell'auto spunta **Si propone da sola nella prenotazione**.
6. Prova in **Quanto costa?** dal 12 al 18 giugno, Standard, 2 adulti, età `8, 1`, con l'auto: deve uscire **249,00 €**.
7. Premi **Salva**.

Il conto: tre notti in Bassa a 20 + 5 + 3 = 28 € e tre in Media a 25 + 20 + 6 + 4 = 55 €.

### Tutto compreso

1. In **Quante persone sono già comprese** scrivi `2` e premi **Continua**.
2. In **Piazzola, a notte** scrivi i prezzi che comprendono le due persone: Standard `26`, `34`, `46`; Grande `32`, `42`, `56`.
3. In **Persone, a notte** scrivi quanto paga chi è in più: Adulti `7`, `9`, `12`; Ragazzi `4`, `5`, `7`; Bimbi `0`.
4. Scrivi le date.
5. Nella scheda **Voci** trovi Seconda auto, Cane e Visitatore. La prima auto è già nel prezzo: non va scritta. Metti Cane `2`, `3`, `4`.
6. Prova dal 10 al 15 luglio, Grande, 2 adulti, età `9`, con il cane: 42 + 5 + 3 = 50 € per 5 notti, **250,00 €**.
7. Premi **Salva**.

### A voci

1. Nella scheda **Prezzi** la piazzola è già a `0`: *La piazzola qui costa 0: si pagano le persone e quello che portano, nella scheda Voci.* Lasciala così.
2. Scrivi le persone: Adulti `7`, `9`, `12`; Ragazzi `4`, `6`, `8`; Bimbi `0`. Poi le date.
3. Nella scheda **Voci** scrivi i mezzi: Tenda `8`, `11`, `15`; Camper o furgone `14`, `18`, `25`; Roulotte `13`, `17`, `23`.
4. Se gli sconti devono valere anche sul mezzo, in **Altro** di ognuno spunta **Gli sconti valgono anche su questa voce**.
5. Scrivi le altre voci e togli con il cestino quelle che non usi.
6. Prova dal 13 al 17 giugno, con il camper e 2 adulti: due notti a 14 + 14 = 28 € e due a 18 + 18 = 36 €, **128,00 €**.
7. Premi **Salva**.

!!! tip "In un listino a voci il mezzo è quasi metà del prezzo"

    Senza la spunta del passo 4, «10% su tutto» toglie qualcosa solo alle persone.

### Attivare il listino

1. Controlla la striscia in alto: *I prezzi ci sono tutti e ogni giorno ha la sua fascia.*, oppure i giorni scoperti sono quelli in cui sei chiuso.
2. Rifai in **Quanto costa?** qualche conto vero dell'anno scorso.
3. In **Stato del listino** scegli **Attivo** e premi **Salva**.
4. Se è il primo listino attivo leggi bene la domanda *Attivare il primo listino?*: con **Attiva** HotWin non apre più la ditta. Se non sei pronto premi **Indietro** e rimetti **In preparazione**.
5. Compare *&lt;listino&gt; salvato*.

### Preparare l'anno dopo

1. Salva le modifiche in sospeso e premi **Nuovo anno**.
2. Controlla **Nome** e **Stagione** e scrivi l'**Aumento %** (`0` = stessi prezzi).
3. Premi **Crea**. Si apre il listino nuovo, in preparazione, con le stesse date un anno dopo.
4. Nella scheda **Regole** aggiorna gli importi di sconti, tessere e supplementi: l'aumento non li tocca.
5. Ricontrolla le date che devono cadere in un certo giorno della settimana, e i pacchetti che finiscono a fine febbraio.

Dopo **Crea** leggi gli eventuali avvisi: dicono, per esempio, se un pacchetto non ci sta più perché febbraio ha un giorno in meno.

L'aumento si arrotonda al centesimo e vale per piazzole, persone, voci, prezzi per durata, pacchetti e stagionali.

## Controlli e messaggi

### Striscia in alto

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *I prezzi ci sono tutti e ogni giorno ha la sua fascia.* | Il listino è completo | Niente |
| *Manca un prezzo: &lt;riga&gt; in &lt;fascia&gt;.* / *Mancano &lt;n&gt; prezzi, il primo è &lt;riga&gt; in &lt;fascia&gt;.* | Caselle vuote nella scheda **Prezzi** | Scrivi il prezzo, `0` se è gratis, o chiudi la piazzola in quella fascia |
| *Nella scheda Voci manca un prezzo: &lt;voce&gt;.* / *Nella scheda Voci mancano &lt;n&gt; prezzi: &lt;voce&gt;.* | Caselle vuote nella scheda **Voci** | Scrivili, o togli la voce che non usi |
| *Aggiungi una fascia di prezzo: Bassa, Alta…* | Non c'è nessuna colonna | Premi **+ Fascia** |
| *I prezzi ci sono: ora scrivi qui sotto quando valgono le fasce.* | Mancano le date | Compila **Quando valgono le fasce** |
| *&lt;n&gt; giorni senza fascia, il primo è il &lt;gg/mm&gt;. Se siete chiusi va bene così.* | Un buco fra le date | Se sei aperto, assegna quei giorni a una fascia |
| *&lt;Fascia&gt; e &lt;Fascia&gt; hanno giorni in comune, dal &lt;gg/mm&gt; al &lt;gg/mm&gt;: correggi le date prima di salvare.* | Lo stesso giorno sta in due fasce | Correggi le date |

### Creazione

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Prima servono le categorie delle piazzole* | Non c'è nessuna categoria del campeggio | Premi **Vai a Camere e tipologie** e creane una |
| *Scrivi un nome per il listino.* / *Servono il codice e la stagione.* | Campo vuoto | Compilalo |
| *Il codice &lt;codice&gt; è già di un listino degli alloggi: scegline un altro.* | Un codice vale solo per l'hotel o solo per il campeggio, in tutte le stagioni | Scrivi un altro codice, per esempio `CAMP` |
| *Il listino &lt;codice&gt; &lt;stagione&gt; esiste già: cambia il codice o la stagione.* | C'è già un listino uguale | Cambia uno dei due |
| *Scrivi quante persone sono già comprese.* | Formula **Tutto compreso** senza il numero | Scrivilo, da 1 a 20 |
| *Scegli il trattamento di solo pernottamento.* | Manca il trattamento | Sceglilo, o crealo in [Trattamenti](trattamenti.md) |
| *Scegli la voce di addebito della piazzola e quella delle persone.* | Manca una delle due voci | Sceglila, o creala in [Voci di addebito](voci-di-addebito.md) |

### Mentre scrivi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *«&lt;testo&gt;» non è un numero* / *Scrivi un numero da &lt;min&gt; a &lt;max&gt;* / *Qui serve un numero intero* | Il valore non va bene: è tornato quello di prima | Riscrivilo |
| *Questa casella non può restare vuota: è tornato il valore di prima* | Hai svuotato una casella che vuole un valore | Scrivi il valore, o `0` |
| *La data non è valida o manca: è tornata quella di prima* | Data incompleta | Riscrivila |
| *Intendi 1,234 o 1234? Riscrivilo con la virgola per i decimali, o senza punto* | Un prezzo a consumo scritto con il punto si può leggere in due modi | Riscrivilo con la virgola |
| *Sono più di due anni: controlla le date* / *La seconda data viene prima della prima* | Date sbagliate | Correggile |
| *Con questi anni una fascia d'età resterebbe vuota: controlla le altre* | L'età scritta scavalca la fascia accanto | Cambia prima l'altra fascia |
| *Una fascia d'età comincia o finisce già a quegli anni* | La tariffa che aggiungi non trova posto | Cambia gli anni |
| *Togliere &lt;fascia&gt;?* / *Si perdono le sue date e tutti i suoi prezzi.* | Hai premuto la x di una fascia di date | **Togli**, o torna indietro |
| *Togliere &lt;età&gt;?* / *Si perdono i suoi prezzi. Chi ha quell'età pagherà come la fascia sopra.* | Hai premuto la x di una fascia d'età | **Togli**, o torna indietro |
| *Togliere &lt;voce&gt;?* / *Si perdono i suoi prezzi, e chi l'ha già nella prenotazione non si potrà ricalcolare.* | Hai premuto il cestino di una voce | **Togli** solo se non serve più |
| *Cambiare come si paga &lt;voce&gt;?* / *I prezzi scritti valevano per il modo di prima: vanno riscritti.* | Passi, per esempio, da *a notte* ad *a consumo* | **Cambia**, poi scrivi il prezzo nuovo |

### Salvataggio e attivazione

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Niente da salvare* | Non hai cambiato nulla | Niente |
| *&lt;Voce&gt;: indica per quale mezzo si paga* | Una voce di tipo mezzo senza spunte in **Si paga per:** | Spunta almeno un mezzo |
| *Per attivare il listino manca un prezzo: … Scrivi 0 se è gratis* / *Per attivare il listino mancano &lt;n&gt; prezzi: … Scrivi 0 se è gratis, o togli la voce se non la usi* | Il listino non è completo | Scrivi i prezzi, o togli la voce |
| *Per attivare il listino scegli la voce di addebito della piazzola, in fondo alla scheda Prezzi* (o di un'età, di una voce, di uno stagionale) | Senza voce di addebito non si sa l'IVA | Sceglila dove dice il messaggio |
| *Per attivare il listino scrivi quando valgono le fasce di prezzo* | Mancano le date | Scrivile |
| *Per attivare il listino scrivi il prezzo di almeno una piazzola* | Nessuna categoria ha un prezzo | Scrivine una |
| *Attivare il primo listino?* / *Da ora la ditta si usa solo da Facile Hotel: HotWin non la aprirà più, nemmeno per l'hotel. Se non sei pronto, premi Indietro e lascia il listino in preparazione.* | Nessun altro listino è attivo | **Attiva** solo se tutti lavorano già con Facile Hotel |
| *Ci sono due voci «&lt;nome&gt;»: cambia il nome a una* | Due voci uguali in un listino da attivare | Cambia un nome |
| *&lt;dove&gt;: la categoria &lt;codice&gt; non è del campeggio. Toglila dal listino, o scegli il settore Campeggio nella sua scheda* | La categoria ha cambiato settore | Correggi la scheda in [Camere e tipologie](camere-e-tipologie.md) |
| *&lt;dove&gt;: la voce di addebito &lt;codice&gt; non esiste più. Scegline un'altra* | È stata eliminata nel frattempo | Scegline un'altra |
| *Il listino è stato modificato da un altro utente: premi Rileggi e riscrivi le tue modifiche* | Due persone sullo stesso listino | Annota le tue modifiche, premi **Rileggi** e riscrivile |
| *Ci sono modifiche non salvate* / *Le modifiche a &lt;listino&gt; andranno perse.* | Stai lasciando un listino modificato | **Lascia** per perderle, altrimenti torna indietro e salva |

### Nuovo anno, periodi, eliminazione

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Salva prima le modifiche: il nuovo anno parte dal listino salvato* | Modifiche in sospeso | Salva e ripeti |
| *Il listino &lt;codice&gt; &lt;stagione&gt; esiste già: scegli un altro codice* | L'anno dopo c'è già | Aprilo, o scrivi un'altra **Stagione** |
| *Sostituire le fasce di prezzo?* / *Nel listino scelto non c'è &lt;fascia&gt;: i prezzi scritti lì si perdono.* | **Copia periodi** toglie una fascia con dei prezzi | **Sostituisci**, oppure prima dai alla fascia lo stesso nome |
| *Periodi copiati: controllali e salva* | Copia riuscita | Controlla le date e salva |
| *Quel listino non ha fasce di prezzo* | Il listino scelto è vuoto | Scegline un altro |
| *Eliminare &lt;listino&gt;?* / *Il listino non si potrà recuperare.* | Hai premuto **Elimina** | Conferma solo se sei sicuro |
| *Il listino &lt;codice&gt; è quello proposto per le piazzole: prima proponine un altro o togli la spunta* | È l'unica stagione del listino proposto | Togli la spunta nella scheda **Prezzi**, poi elimina |
| *Il listino è usato da prenotazioni o arrivi: si può chiudere, non eliminare* | Qualcuno ha già prenotato | Porta lo stato a **Chiuso** |

### Quanto costa?

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scrivi quando valgono le fasce di prezzo: qui vedrai subito quanto paga un cliente.* | Mancano le date | Scrivile |
| *La partenza deve essere dopo l'arrivo.* / *Al massimo un anno.* | Date della prova sbagliate | Correggile |
| *Manca il prezzo di &lt;riga&gt; per &lt;fascia&gt;* | Il soggiorno passa da una casella vuota | Scrivi il prezzo |
| *Una notte chiusa o senza prezzo: &lt;data&gt;* / *&lt;n&gt; notti chiuse o senza prezzo, la prima è il &lt;data&gt;* | Quei giorni sono fuori dalle date del listino, o manca il prezzo della piazzola | Aggiungi le date o il prezzo |
| *La categoria &lt;codice&gt; non si vende dal &lt;data&gt; al &lt;data&gt;* | La categoria è chiusa in quella fascia | Prova un'altra categoria, o riaprila |
| *&lt;Voce&gt; non è disponibile dal &lt;data&gt; al &lt;data&gt;* | La voce ha la spunta **Non disponibile in:** | Togli la voce dalla prova |
| *Indica il mezzo* / *Indica la lunghezza del mezzo* | Una voce o una regola ne ha bisogno: finché manca non si applica | Compila il campo |
| *Nel listino non c'è una voce per il mezzo «&lt;mezzo&gt;»* | Gli altri mezzi hanno un prezzo, questo no | Aggiungi la voce, o spuntalo in **Si paga per:** di una che c'è |

## Note

- Chiunque veda la schermata può cambiare i prezzi. Tessere e listino proposto vogliono il permesso
  **Struttura dell'hotel**: vedi [Permessi](permessi.md).
- In **Quanto costa?** chi ha più anni dell'ultima fascia dei ragazzi paga da adulto, anche se lo scrivi fra le età dei
  bambini.
- In **Quanto costa?** una voce vale per tutto il soggiorno. Un visitatore che viene un giorno solo lì paga ogni giorno: per
  provarne uno, accorcia le date.
- Se una voce non serve, toglila: a prezzo vuoto ferma l'attivazione.
- Corrente a consumo e partenza in ritardo hanno un prezzo solo per tutto l'anno.
- **Copia periodi** copia nomi e date. Una fascia con lo stesso nome tiene i prezzi che hai già scritto.
- Il listino delle piazzole non vale per le camere, e quello delle camere non vale per le piazzole.
- Se cambi pagina del programma le modifiche non salvate restano; tornando, le categorie e le voci di addebito appena
  create si trovano già negli elenchi.

## Vedi anche

- [Listino piazzole: regole e offerte](listino-piazzole-regole.md)
- [Listino piazzole: esempi completi](listino-piazzole-esempi.md)
- [Listino piazzole: tessere e stagionali](listino-piazzole-tessere-stagionali.md)
- [Camere e tipologie](camere-e-tipologie.md)
- [Voci di addebito](voci-di-addebito.md)
- [Prenotare una piazzola](../front-office/prenotazione-piazzola.md)
- [Listino camping](listino-camping.md)
