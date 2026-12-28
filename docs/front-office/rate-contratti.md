---
title: Rate dei contratti
description: "Le rate dei contratti stagionali da fatturare, scadute e in scadenza, con i contratti che non hanno ancora il piano."
percorso: Prenotazioni ▸ Rate dei contratti
pagina: RateScadenza.vue
---

# Rate dei contratti

Le rate ancora da fatturare di tutti i [contratti stagionali](contratti-stagionali.md), in ordine di scadenza.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ **Rate dei contratti**, solo se hai un campeggio
    - **Quando si usa:** ogni settimana, o quando la [Home](home.md) segnala delle rate scadute

---

## A cosa serve

È il primo del mese: apri l'elenco, vedi quattro rate scadute e due in arrivo. Fai doppio clic sulla prima, emetti la fattura dal contratto e torni all'elenco.

## Prima di cominciare

- I contratti devono avere il [piano delle rate](contratto-rate.md).

## La schermata

![Rate dei contratti](../assets/img/front-office/rate-contratti.png)

In alto la data fino a cui guardare e quante rate sono scadute; al centro l'elenco; in basso il totale da fatturare. La striscia gialla nomina i contratti attivi senza rate: clicca un nome per aprirlo.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Fino al** | Le rate che scadono entro quel giorno. All'apertura sono i prossimi 30 giorni; le scadute ci sono sempre |
| **Scadenza**, **Quando** | La data, e quanto manca o quanto è passato |
| **Titolare**, **Contratto**, **Rata** | Di chi è, e quale rata |
| **Piazzola** | Quella dove il contratto sta oggi |
| **Importo**, *Da fatturare* | L'importo della rata e il totale dell'elenco |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge l'elenco |
| **Apri**, o doppio clic sulla riga | Apre il [contratto](contratto.md), da cui emetti il documento |
| **Contratti** | Apre i [Contratti stagionali](contratti-stagionali.md) |

## Come si fa

### Fatturare le rate scadute

1. Fai doppio clic sulla prima rata.
2. Nel contratto premi **Emetti documento** sulla rata: vedi [Rate di un contratto](contratto-rate.md).
3. Torna su **Rate dei contratti** e premi **Aggiorna**: la rata non c'è più.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna rata da fatturare fino a questa data.* | È tutto fatturato, o le rate scadono dopo | Sposta avanti **Fino al** |
| *Un contratto attivo non ha il piano delle rate, e qui non compare: …* (o *&lt;n&gt; contratti attivi non hanno il piano delle rate, e qui non compaiono: …*) | Quei soldi non si vedono in nessuna scadenza | Apri il contratto e premi **Fai il piano** |
| *il documento non c’è più* | Il documento della rata è stato eliminato da HotWin: la rata è di nuovo da fatturare | Apri il contratto e controlla |

## Note

- Qui ci sono le rate **senza documento**. Quelle già fatturate e non ancora incassate si vedono nel contratto, nella colonna **Stato**.
- Un contratto disdetto compare solo per le rate scadute prima della disdetta.

## Vedi anche

- [Rate di un contratto](contratto-rate.md)
- [Contratti stagionali](contratti-stagionali.md)
- [Home](home.md)
