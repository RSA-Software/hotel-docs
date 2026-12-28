---
title: Disponibilità
description: "Le tipologie libere per un periodo e un numero di persone, con il prezzo del listino."
percorso: Ricevimento ▸ Disponibilità
pagina: Disponibilita.vue
---

# Disponibilità

Risponde alla domanda «avete posto?»: indichi periodo e persone e vedi quali tipologie hanno camere libere per tutte le notti, con il prezzo del listino.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Disponibilità**
    - **Quando si usa:** al telefono o al banco, prima di prendere una prenotazione

---

## A cosa serve

Una famiglia chiede cinque notti dal 3 agosto, due adulti e un bambino, in mezza pensione. Imposti date e persone: le triple hanno due camere libere con il prezzo per tutto il soggiorno, le doppie sono piene ma si liberano il 6 agosto. Proponi la tripla e premi **Prenota**: la prenotazione si apre già compilata.

## Prima di cominciare

- Le camere devono esistere in [Camere e tipologie](../configurazione/camere-e-tipologie.md).
- Per vedere i prezzi serve un listino attivo: [Listini nuovi](../configurazione/listini-nuovi.md).

## La schermata

![Disponibilità](../assets/img/front-office/disponibilita.png)

- **Fascia in alto**: il periodo e i comandi.
- **Settore**: solo se ne hai più d'uno. Vale per tutte le schermate: vedi [Hotel, villaggio e campeggio insieme](settori.md).
- **Chi arriva**: persone e trattamento.
- **Risultati**: le tipologie con camere libere, poi quelle piene e quelle troppo piccole.

All'apertura sono proposti sette notti da oggi, due adulti, il trattamento abituale e il settore scelto l'ultima volta.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Periodo | Le frecce spostano di un giorno; cliccando le date si apre il calendario con le **Notti** più usate, un numero libero da 1 a 60 e la **Partenza** |
| **Adulti** | Da 1 a 6 |
| **Ragazzi**, **Bambini** | Da 0 a 6 |
| **Trattamento** | **Quello abituale** (il trattamento della ditta) o uno dei [trattamenti](../configurazione/trattamenti.md) dell'archivio |
| **Settore** | **Tutti**, **Hotel**, **Villaggio** o **Campeggio**. Con **Tutti** i risultati sono divisi per settore |
| *&lt;n&gt; libere* | Quante camere della tipologia puoi ancora vendere per **tutte** le notti. **Chi ha prenotato senza camera è già tolto**: accanto leggi *1 già prenotata senza camera*. Sotto, i numeri delle camere vuote: possono essere più di quelle da vendere |
| Numeri delle piazzole | In breve: *1–12, 14* |
| Prezzo | Totale del soggiorno, prezzo medio a notte e trattamento, calcolati come nella prenotazione. Per le piazzole è *senza mezzo e voci*. In rosso le regole del listino non rispettate, per esempio le notti minime |
| **Piene in queste date** | Tipologie senza camere libere, con la **Prima data utile** per lo stesso numero di notti entro 60 giorni |
| **Troppo piccole per &lt;n&gt; persone** | Tipologie con meno posti di quelli richiesti |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Prenota** | Apre la [prenotazione](prenotazione.md) con periodo, tipologia, persone e trattamento |
| **Prenota senza numero** | Per le piazzole, quando il posto c'è ma non sempre nella stessa |
| **Prima data utile** | Porta il periodo alla data indicata |
| **Nuova prenotazione** | Apre una prenotazione nuova |
| **Tableau** | Apre il [Tableau](tableau.md) |
| **Dettagli** (++f2++) | *Stampa della disponibilità* del periodo |

## Come si fa

### Cercare una camera e prenotare

1. Clicca le date nella fascia e scegli arrivo e notti.
2. Indica **Adulti**, **Ragazzi**, **Bambini** e **Trattamento**.
3. Leggi le tipologie disponibili.
4. Premi **Prenota** su quella scelta.
5. Scegli l'ospite e salva: la prenotazione è registrata.

### Stampare le camere libere

1. Imposta il periodo e il **Settore**.
2. Premi **Dettagli**.
3. In **Raggruppa** scegli **Per tipologia** o **Per gruppo camera**.
4. Premi **Stampa**: si apre il PDF con il numero di camere libere per tutto il periodo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna tipologia disponibile* | Nessuna camera è libera per tutte le notti, o nessuna è abbastanza grande | Prova la **Prima data utile**, meno notti o due camere |
| *Prezzi del listino per queste persone. Età, agenzia e sconti si mettono nella prenotazione.* | Nota sempre presente | Usa il prezzo come base |
| *La camera libera va a chi ha già prenotato senza camera (1)* / *Le &lt;n&gt; camere libere vanno a chi ha già prenotato senza camera (&lt;n&gt;)* | Ci sono camere vuote, ma sono già promesse | Proponi un'altra tipologia o la **Prima data utile** |
| *posto, ma spezzato* / *Ogni notte c'è posto, ma nessuna piazzola è libera per tutte le &lt;n&gt; notti: prenota senza numero, poi in «Assegna piazzole» vedi chi spostare.* | Le notti libere sono in piazzole diverse | Premi **Prenota senza numero**, poi apri [Assegna piazzole](assegna-piazzole.md) |
| *Calcolo del prezzo…* | Il prezzo sta arrivando | Attendi un momento |
| *Prezzo da definire nella prenotazione* | Il listino non ha il prezzo per tutte le notti con quella tipologia e quel trattamento | Prova un altro trattamento, completa il listino o scrivi il prezzo nella prenotazione |
| *Nel periodo non ci sono camere libere* | La stampa non ha niente da elencare | Cambia periodo o settore |
| *Piazzole dei contratti non aggiornate: controlla prima di assegnare* | Le piazzole a contratto non si sono lette: una potrebbe sembrare libera | Rileggi la schermata: l'avviso si toglie da solo quando la lettura riesce |

## Note

- Il prezzo non tiene conto dell'età dei bambini, degli sconti e delle condizioni dell'agenzia: quello valido è il prezzo della prenotazione.
- **Il numero è più basso di prima?** Dalla versione 2026.12.01 le prenotazioni senza camera si tolgono dai liberi. Prima si contavano come posti da vendere, e la stessa camera si poteva promettere due volte. Per vedere chi sono apri il [Tableau](tableau.md): stanno nella riga *Senza numero*.
- Una camera libera solo per una parte del periodo non è contata: sul [Tableau](tableau.md) si vedono i singoli giorni.
- Le camere chiuse per un [allotment](../configurazione/camere-su-allotment.md) in una notte del periodo non sono contate, nemmeno nella stampa.
- Le piazzole di un [contratto stagionale](contratti-stagionali.md) attivo non sono libere per tutto il suo periodo. Una bozza non occupa niente.

## Vedi anche

- [Tableau](tableau.md)
- [Prenotazione](prenotazione.md)
- [Prenotazione con più camere](prenotazione-piu-camere.md)
- [Listini nuovi](../configurazione/listini-nuovi.md)
