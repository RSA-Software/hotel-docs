---
title: "Listino piazzole: regole e offerte"
description: "Sconti, tessere, durata, pacchetti, piazzola vuota, supplementi: quando si usa ogni regola, come si scrive e quanto fa."
---

# Listino piazzole: regole e offerte

Le regole si scrivono nella scheda **Regole** del [Listino piazzole](listino-piazzole.md). Sono frasi con i numeri da
completare: usi solo quelle che ti servono.

![Regole](../assets/img/configurazione/listino-piazzole-regole.png)

| Se il tuo listino dice… | Vai a |
|---|---|
| «Con ACSI 20 € a notte, 2 persone» · «Soci club −10%» | [Tessere](#tessere) |
| «Da 7 notti −10%» · «14 notti, ne paghi 12» · «Prenota prima» | [Sconti](#sconti) |
| «Sotto le 3 notti +5 €» · «Mezzi oltre 8 metri +10%» · «Commissione 10 €» | [Supplementi](#supplementi) |
| «In agosto minimo 7 notti» · «Arrivo solo di sabato» | [Arrivi e durata](#arrivi-e-durata) |
| «Da 14 notti la piazzola costa 22 €» | [Prezzo diverso per chi resta a lungo](#prezzo-diverso-per-chi-resta-a-lungo) |
| «Settimana di giugno 154 €» | [Pacchetti di notti](#pacchetti-di-notti) |
| «Piazzola vuota 12 € al giorno» | [Piazzola vuota](#piazzola-vuota) |
| «Minimo 3 persone paganti» | [Quante persone si pagano comunque](#quante-persone-si-pagano-comunque) |

**Gli esempi** usano il listino di partenza di [Listino piazzole](listino-piazzole.md), senza altre regole. Se non è detto
altro: piazzola Standard, 2 adulti, in luglio prima del 20, cioè in *Media*: 25 + 10 + 10 = **45 € a notte**.

## Come si aggiunge una regola

1. Apri la scheda **Regole**. Nel riquadro **Sconti, supplementi, giorni di arrivo** apri **+ Aggiungi una regola…** e scegli la frase.
2. Completa i numeri. L'importo parte vuoto, con scritto *manca*: finché manca il listino non si salva.
3. Con **Vale per** scegli una categoria, oppure lascia *tutte le categorie*.
4. Leggi l'esempio sotto la frase.
5. Prova un soggiorno in **Quanto costa?** e premi **Salva**.

Le altre regole stanno nei riquadri sotto, che si aprono con un clic: a destra c'è scritto se sono in uso o *non usato*.

## In che ordine si applicano

L'ordine è sempre lo stesso. Conta quando si incontrano percentuali e importi in euro.

**Per ogni notte**

1. **Piazzola vuota?** Si paga il prezzo della vuota, più le voci che restano. Le altre regole non la toccano.
2. **Pacchetto?** Se le notti ci stanno, il suo prezzo prende il posto della piazzola.
3. **Piazzola**, al prezzo della durata.
4. **Persone**: prima si tolgono i gratis, poi si arriva al minimo da pagare, poi si tolgono le comprese.
5. **Voci** a notte.
6. **Supplementi** a notte.

**Sul soggiorno**

7. **Sconti e tessere.**
8. **Quello che gli sconti non toccano**: importi a soggiorno e a settimana, corrente a consumo, partenza in ritardo.
9. **Arrotondamento** al centesimo, una volta sola.

### Un conto completo

Una famiglia con un camper di 8 metri: 2 adulti, un ragazzo di 8 anni e un bimbo di 1, con l'auto. Piazzola Standard dal
25 agosto all'8 settembre: 14 notti, tutte in *Media*. Le ultime due la piazzola resta vuota.

Il listino ha queste regole: da 14 notti la piazzola costa 22 €; mezzi da 8 metri in su, 3 € in più a notte; da 14
notti 10% di sconto su tutto; vuota 12 €; commissione 10 € a soggiorno; corrente 0,50 € a kWh, 2 compresi al giorno.

| Passo | Conto | Importo |
|---|---|---|
| Piazzola, al prezzo da 14 notti | 12 notti × 22 | 264,00 |
| Persone | 12 notti × (10 + 10 + 6); il bimbo è gratis | 312,00 |
| Supplemento per il mezzo lungo | 12 notti × 3 | 36,00 |
| **Totale su cui si fa lo sconto** | | **612,00** |
| Sconto del 10% | 612 × 10% | −61,20 |
| Piazzola vuota | 2 notti × 12 | 24,00 |
| Auto, anche nelle notti vuote | 14 notti × 4 | 56,00 |
| Commissione | una volta | 10,00 |
| Corrente | 30 kWh letti − 24 compresi = 6 × 0,50 | 3,00 |
| **Da pagare** | | **643,80 €** |

Tre cose da notare:

- le notti vuote **contano per la durata**: senza, le notti sarebbero 12 e non ci sarebbero né i 22 € né il 10%;
- i kWh compresi si contano **solo per le notti in cui c'è qualcuno**: 12 × 2 = 24;
- l'auto resta fuori dallo sconto perché la sua voce non ha la spunta **Gli sconti valgono anche su questa voce**.

### Che cosa entra negli sconti

| Entra | Resta fuori |
|---|---|
| Piazzola | Notti con la piazzola vuota |
| Persone | Voci senza la spunta **Gli sconti valgono anche su questa voce** (all'inizio tutte, anche il mezzo) |
| Supplementi a notte | Importi a settimana e a soggiorno |
| Voci con la spunta | Corrente a consumo e partenza in ritardo |

Con *su tutto* lo sconto tocca la colonna di sinistra. Con *solo sulla piazzola* o *solo sulle persone* tocca quella parte
e basta. La tessera a prezzo fisso fa eccezione: comprende il mezzo anche se la sua voce non ha la spunta.

### Notte per notte, o guardando l'arrivo

| Si guarda notte per notte | Si guarda il giorno di arrivo |
|---|---|
| Sconti in percentuale | Sconti in euro a settimana o a soggiorno |
| Prezzo fisso con la tessera | Notti gratis |
| Sconti in euro a notte | Supplementi a settimana o a soggiorno |
| Supplementi a notte | Notti minime e giorno di arrivo |

Se uno sconto del 10% vale fino al 14 giugno, chi sta dal 12 al 18 lo ha su tre notti. Se le notti gratis valgono fino al 14
giugno, basta arrivare entro quel giorno.

### Se un cliente ha diritto a più sconti

Con almeno due sconti compare **Se un cliente ha diritto a più sconti**:

- *vale solo il più conveniente*: si applica quello che toglie di più **sull'intero soggiorno**;
- *si sommano*: si applicano uno dopo l'altro, ognuno su quello che resta.

Sette notti costano 315 €. Con 10% per la durata e 5% per chi prenota prima, il più conveniente dà **283,50 €**; se si
sommano, 315 − 10% = 283,50 e poi − 5% = **269,33 €**.

Anche le tessere sono sconti e partecipano alla scelta. I bambini gratis, il prezzo per durata e il minimo di persone
invece fanno parte del prezzo: valgono sempre.

## Tessere

Prima si scrive la tessera in **Tessere dei clienti**, in fondo alla scheda: vedi
[Tessere e stagionali](listino-piazzole-tessere-stagionali.md). In un soggiorno il cliente ne usa una sola.

### Con la tessera … la notte costa … €, …

**Quando si usa:** ACSI e le altre convenzioni con un prezzo tutto compreso.

**Come si scrive:** la tessera, il prezzo e quante persone comprende: da 1 a 6, *tutte le persone comprese* o *persone
escluse*, cioè la sola piazzola.

Il prezzo comprende **piazzola, mezzo e le persone indicate**. Restano a parte persone in più, auto, cane, supplementi e
corrente, ai prezzi di listino. Con *persone escluse* resta a parte anche il mezzo.

| Esempio, tessera a 22 € con 2 persone | Conto | A notte |
|---|---|---|
| Senza tessera: 3 adulti e l'auto | 25 + 30 + 4 | 59 € |
| Con la tessera | 22 + 10 per il terzo adulto + 4 per l'auto | **36 €** |

Cinque notti costano 180 € invece di 295.

- **Se il listino costa già meno**, la tessera non toglie niente: il cliente paga il listino.
- **Prezzi diversi secondo il periodo:** premi **solo in certe date** e poi **+ altre date**. Con 18 € fino al 14 giugno e
  24 € dal 15, chi sta dal 13 al 17 giugno paga 2 × 18 + 2 × 24 = **84,00 €**.

### Chi ha la tessera … ha il …% di sconto …

**Quando si usa:** soci di un club, clienti abituali.

**Esempio:** ADAC, 10% *solo sulla piazzola*, 7 notti: 315 − 10% di 175 = 315 − 17,50 = **297,50 €**.

### Dal … al …, chi ha la tessera … ha il …% di sconto …

È la frase di prima, già con le date. Conta quali notti cadono dentro.

### Chi ha la tessera … ha … € di sconto …

**Come si scrive:** l'importo e se è *a notte*, *a settimana* o *a soggiorno*. È per piazzola, non per persona.

| Esempio | Conto | Totale |
|---|---|---|
| 2 € a notte, 7 notti | 315 − 7 × 2 | **301,00 €** |
| 10 € a settimana, 8 notti | 360 − 2 × 10: la settimana iniziata conta intera | **340,00 €** |

## Sconti

### Chi resta almeno … notti ha il …% di sconto …

**Quando si usa:** «da 7 notti −10%». Vale su **tutte** le notti.

**Esempio:** 7 notti: 315 − 31,50 = **283,50 €**. Solo sulle persone: 315 − 10% di 140 = **301,00 €**.

Per due gradini, 7 notti −10% e 14 notti −15%, scrivi due frasi e lascia *vale solo il più conveniente*. La frase
**Dal … al …, chi resta almeno … notti…** è uguale, solo in certe date.

### Dalla notte numero … in poi c'è il …% di sconto …

**Quando si usa:** le prime notti a prezzo pieno, poi si scende.

**Esempio:** dalla notte 8 il 20%, 10 notti: 7 × 45 + 3 × 36 = **423,00 €**.

### Dalla notte numero … alla notte … c'è il …% di sconto …

**Quando si usa:** «la seconda settimana a metà prezzo».

**Esempio:** dalla notte 8 alla 14 il 20%, 16 notti dal 29 giugno: 9 × 45 + 7 × 36 = **657,00 €**. Dalla notte 15 si torna
a prezzo pieno.

### Chi resta almeno … notti ne ha … gratis

**Quando si usa:** «14 = 12».

Sono gratis le notti che costano **meno**. Le voci senza la spunta degli sconti si pagano anche in quelle.

**Esempio:** 14 notti dall'11 giugno, 2 gratis. Le prime quattro sono in *Bassa*, a 20 €: 4 × 20 + 10 × 45 = 530 − 2 × 20 =
**490,00 €**.

### Chi prenota entro il … ha il …% di sconto …

Guarda la data della prenotazione. **Esempio:** entro il 31 marzo il 15%, 7 notti prenotate il 1° marzo: **267,75 €**. Per
«almeno 60 giorni prima» usa invece [Altre condizioni](#altre-condizioni).

### In ogni piazzola non pagano i primi … della fascia …

**Quando si usa:** «il primo bambino gratis».

**Esempio:** il primo dei Ragazzi. Con 2 adulti e due ragazzi se ne paga uno: 25 + 20 + 6 = 51 € a notte, 7 notti
**357,00 €** invece di 399.

Se sono gratis **tutti** i bambini di quell'età non serve la regola: scrivi `0` nel loro prezzo.

## Supplementi

I supplementi *a notte* entrano negli sconti; quelli a settimana e a soggiorno no.

| Frase | Quando si usa | Esempio |
|---|---|---|
| **Chi resta meno di … notti paga … € in più a notte** | Soggiorni corti | Meno di 3 notti, 5 €: 2 notti × (45 + 5) = **100,00 €** |
| **Dal … al … si pagano … € in più a notte** | Ferragosto, ponti, eventi | 6 € dal 10 al 20 agosto. Dal 19 al 23 agosto (54 € a notte): 4 × 54 + 2 × 6 = **228,00 €** |
| **Una volta a soggiorno si pagano … €** | Commissione, pulizia della piazzola | 10 €, che si resti una notte o quindici |
| **Si pagano … € in più … per …** | Tessera club, braccialetto | 2 € *a settimana* per *ogni persona, tranne Bimbi*. 8 notti, 2 adulti, un ragazzo e un bimbo: 408 + 3 persone × 2 settimane × 2 = **420,00 €** |
| **Dal … al … si pagano … € in più … per …** | Animazione solo in estate | Come sopra, solo in certe date |
| **Si paga il …% in più …** | Piazzola fronte mare, mezzi lunghi | 10% *solo sulla piazzola*, 5 notti: 5 × (45 + 2,50) = **237,50 €** |
| **Dal … al … si paga il …% in più …** | Fiere, raduni | Come sopra, solo in certe date |

*Ogni persona* non conta la fascia fino a 2 anni: la frase lo dice. Per farla pagare scegli quella fascia.

## Arrivi e durata

Sono **avvisi**: il programma li mostra, ma il prezzo si calcola lo stesso e decidi tu.

| Frase | Esempio |
|---|---|
| **Si resta almeno … notti** | Con 3, chi ne chiede 2 riceve l'avviso |
| **Chi arriva dal … al … resta almeno … notti** | 7 notti per chi arriva dal 1° al 25 agosto. Conta l'arrivo: chi arriva il 30 luglio non è avvisato |
| **Si arriva solo di sabato** / **Si arriva solo di domenica** | Per tutta la stagione |
| **Dal … al … si arriva solo di sabato** / **…solo di domenica** | Solo in quelle date |

## Altre condizioni

Ogni regola ha **Altre condizioni**. Valgono tutte insieme; vuota o senza spunta = non conta.

| Condizione | Esempio |
|---|---|
| **Almeno … persone che pagano** | «Da 4 persone −5%». I gratis non si contano |
| **Prenotando almeno … giorni prima dell'arrivo** | «60 giorni prima −15%» |
| **Mezzo lungo almeno … metri** | «Oltre 8 metri +10%» |
| **Solo per:** | Tenda, camper, roulotte, furgone |
| **solo in certe date**, **+ altre date** (sconti e tessere) | La stessa offerta in più periodi, ognuno con il suo valore |
| **Si somma sempre alle altre offerte** (sconti e tessere) | Resta fuori dalla scelta del più conveniente e si toglie dopo |

**Si somma sempre**, in cifre: *vale solo il più conveniente*, con 10% per la durata e 5% *prenota prima* che si somma sempre.
Sette notti: 315 − 10% = 283,50, poi − 5% = **269,33 €**.

Se la regola chiede il mezzo o la lunghezza e tu non li indichi, la regola **non vale** e compare *Indica il mezzo* o *Indica la
lunghezza del mezzo*.

## Prezzo diverso per chi resta a lungo

**Quando si usa:** «da 14 notti la piazzola costa 17 e 22 €».

1. Apri il riquadro e premi **+ Prezzo da un certo numero di notti**.
2. Scrivi da quante notti, scegli la categoria e scrivi il prezzo di ogni fascia. Dove è vuota resta il prezzo di prima, scritto sotto.
3. In **Persone già comprese** scrivi un numero solo se con quella durata cambia.

Il prezzo vale per **tutte** le notti, dalla prima, e solo per la piazzola: le persone restano al loro.

| Esempio, 22 € da 14 notti | Conto | Totale |
|---|---|---|
| 13 notti | 13 × (25 + 20) | **585,00 €** |
| 14 notti | 14 × (22 + 20) | **588,00 €** |

Una notte in più costa 3 €: succede spesso vicino al gradino. Se non lo vuoi, usa lo sconto **Dalla notte numero … in poi**.

Un prezzo per durata e uno sconto per durata **si applicano tutti e due**: scegline uno.

## Pacchetti di notti

![Pacchetti e tessere](../assets/img/configurazione/listino-piazzole-pacchetti.png)

**Quando si usa:** «settimana di giugno, 2 persone, 154 €».

1. Premi **+ Pacchetto** e scrivi nome, categoria, notti e prezzo.
2. Scrivi quanto costa **ogni notte in più**, oppure premi **a listino normale**.
3. Scrivi le persone comprese e le date.
4. Se con il pacchetto valgono anche gli sconti, spunta **valgono anche sconti e tessere**.
5. Spunta **vale se l'arrivo è nel periodo** se basta arrivare in quelle date. Senza spunta **tutte** le notti del pacchetto devono starci dentro.

| Esempio: Comfort dal 5 al 14 giugno, 9 notti, 2 adulti | Conto | Totale |
|---|---|---|
| Senza pacchetto | 9 × 24 | 216,00 € |
| Pacchetto, notte in più a 22 € | 154 + 2 × 22 | **198,00 €** |
| Pacchetto, notte in più a listino normale | 154 + 2 × 24 | **202,00 €** |

- Le persone oltre le comprese, le voci e i supplementi si pagano a parte, per tutte le notti.
- Il minimo di persone non vale nelle notti del pacchetto e in quelle in più a prezzo scritto.
- Il pacchetto parte dalla prima notte in cui c'è qualcuno. Se ce n'è più d'uno, si usa il **più lungo** che ci sta.

!!! tip "Il pacchetto si usa solo se non costa di più"

    Il programma lo confronta con il prezzo normale. Con lo stesso soggiorno, 3 adulti e una tessera che toglie il 10% dalla
    piazzola: con il pacchetto si pagano 270 €, senza 266,40 €, perché il pacchetto esclude la tessera. Il prezzo è 266,40 € e
    leggi *Con il pacchetto «Settimana di giugno» costerebbe 3,60 € in più: non è stato usato.* Se il cliente lo vuole premi
    **Usalo lo stesso**.

## Piazzola vuota

**Quando si usa:** il cliente lascia la roulotte, torna a casa per qualche giorno e poi rientra.

1. Apri **Prezzo quando la piazzola resta vuota**.
2. Scrivi il prezzo a notte per ogni fascia; con **Prezzo diverso secondo la categoria** lo cambi per ognuna.

| Esempio: 10 notti con l'auto, 4 vuote | Conto | Totale |
|---|---|---|
| Nessun prezzo scritto: si paga la piazzola senza persone | 6 × 49 + 4 × (25 + 4) | **410,00 €** |
| Vuota a 12 € | 6 × 49 + 4 × (12 + 4) | **358,00 €** |

- **Il mezzo.** Se scrivi un prezzo della vuota, il mezzo è compreso. Se non lo scrivi si paga la piazzola **più** il mezzo.
- Auto, cane e corrente rimasti in piazzola si pagano.
- Sconti, tessere e supplementi non valgono in quelle notti, ma le notti contano per la durata.

## Quante persone si pagano comunque

**Quando si usa:** «in agosto minimo 3 persone paganti».

Scrivi il numero nella fascia; `0` = si paga chi c'è. Chi manca paga la tariffa degli adulti.

| Esempio: minimo 3 in *Alta*, 7 notti | A notte | Totale |
|---|---|---|
| 2 adulti | 30 + 3 × 12 = 66 | **462,00 €** |
| 2 adulti e un ragazzo | 30 + 12 + 12 + 8 = 62 | **434,00 €** |

Come vedi, due adulti da soli pagano **più** di due adulti con un ragazzo: il ragazzo raggiunge il minimo con la sua
tariffa, più bassa. Chi è gratis non conta per il minimo.

Se nella fascia ci sono persone comprese, si tolgono **dopo** il minimo: con minimo 3 e 2 comprese, un adulto solo paga la
piazzola e una persona.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nella scheda Regole scrivi l'importo di «&lt;regola&gt;»* | Una regola aggiunta e non completata. Ferma il salvataggio anche in preparazione | Scrivi l'importo, o premi **Togli** |
| *Così la regola non avrebbe senso: controlla i numeri e le date* | Per esempio uno sconto oltre il 100%, o più notti gratis di quelle da fare | Correggi i numeri |
| *Prima scrivi la tessera qui sotto, in «Tessere dei clienti»* | Non c'è ancora nessuna tessera | Creala con **+ Tessera** |
| *Prima aggiungi la fascia d'età dei bambini, nella scheda Prezzi* | Vuoi dare bambini gratis ma ci sono solo gli adulti | Aggiungi la fascia d'età |
| *La seconda data viene prima della prima, o due periodi hanno giorni in comune* | Le date di un'offerta non vanno bene | Correggile |
| *Le date scritte prendono già tutta la stagione: prima accorciane una* | **+ altre date** non trova giorni liberi | Accorcia un periodo |
| *Nelle stesse date si arriva solo di sabato e solo di domenica: così non arriva nessuno* | Due regole si contraddicono | Togline una |
| *&lt;categoria&gt; ha già un prezzo da &lt;n&gt; notti* | Due prezzi per la stessa durata | Cambia le notti, o usa quello che c'è |
| *Scrivi il prezzo del pacchetto «&lt;nome&gt;»* | Pacchetto senza prezzo | Scrivilo, o togli il pacchetto |
| *Pacchetto «&lt;nome&gt;»: scrivi quanto costa ogni notte in più, o scegli «a listino normale»* | Manca il prezzo della notte in più | Fai una delle due cose |
| *Pacchetto «&lt;nome&gt;»: scrivi il prezzo, 0 non va bene* / *Pacchetto «&lt;nome&gt;»: la notte in più non può costare 0. Scrivi il prezzo, o scegli «a listino normale»* | Stai attivando il listino con uno zero nel pacchetto | Scrivi il prezzo |
| *Pacchetto «&lt;nome&gt;»: la seconda data viene prima della prima* | Date rovesciate | Correggile |
| *Pacchetto «&lt;nome&gt;»: è di &lt;n&gt; notti, ma nelle sue date ce ne stanno &lt;n&gt;. Allunga il periodo o togli delle notti* | Non potrebbe mai entrare | Allunga le date, o spunta **vale se l'arrivo è nel periodo** |
| *Togliere il pacchetto?* | Hai premuto il cestino | **Togli**, o torna indietro |
| *Ha qualcosa che questa schermata non sa cambiare. Vale com'è scritta: da qui si può solo togliere.* | Una regola che nessuna frase sa dire | Lasciala, oppure toglila e riscrivila con le frasi |
| *Un'altra regola ha lo stesso nome e giorni in comune: il servizio le conta come una offerta sola e in quei giorni le somma.* | Due regole uguali | Togli quella di troppo |
| *Togliere la regola?* / *«&lt;regola&gt;» non si potrà riscrivere da qui.* | Stai togliendo una di quelle regole | **Togli** solo se sei sicuro |

## Vedi anche

- [Listino piazzole](listino-piazzole.md)
- [Listino piazzole: esempi completi](listino-piazzole-esempi.md)
- [Listino piazzole: tessere e stagionali](listino-piazzole-tessere-stagionali.md)
