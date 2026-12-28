---
title: Proposta fatturazione
description: "Il prospetto da mandare all'agenzia con le prenotazioni di un gruppo, la commissione e l'all inclusive."
percorso: Prenotazioni ▸ Proposta fatturazione
pagina: PropostaFatturazione.vue
---

# Proposta fatturazione

Prepara per un'agenzia il prospetto delle prenotazioni di un gruppo, con la commissione già tolta. Calcola e stampa: non registra documenti.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ Proposta fatturazione
    - **Quando si usa:** prima di fatturare un gruppo, per far approvare gli importi all'agenzia

---

## A cosa serve

Un'agenzia ha portato un gruppo di venti camere e vuole vedere il conto prima della fattura. Scegli il gruppo e l'agenzia: per ogni prenotazione vedi quanto deve pagare l'agenzia, quanto resta tolta la commissione e quanto si aggiunge per l'all inclusive.

Con **Transfert** ottieni invece il prospetto dei soli trasferimenti.

## Prima di cominciare

- Il gruppo, con le sue prenotazioni collegate: [Gruppi](../configurazione/gruppi.md)
- L'agenzia, con commissione e quote all inclusive: [Agenzie](../configurazione/agenzie.md)
- L'aliquota IVA dei clienti nei parametri della ditta: [Ditte](../configurazione/ditte.md)

## La schermata

![Proposta fatturazione](../assets/img/front-office/proposta-fatturazione.png)

- **Scelte:** il tipo di prospetto e i dati da compilare.
- **Riepilogo:** i totali e il pulsante **Stampa la proposta**.
- **Prenotazioni del gruppo:** una riga per prenotazione, escluse le annullate.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Soggiorno**, **Transfert** | Il prospetto delle quote di soggiorno o quello dei trasferimenti |
| **Numero**, **Data** | Obbligatori: il numero e la data della proposta. Sono proposti 1 e oggi |
| **Gruppo** | Obbligatorio: il gruppo da conteggiare |
| **Agenzia** | Obbligatoria: a chi è rivolta. Sceglierla compila le condizioni qui sotto, che puoi cambiare |
| **Commissione %** | La percentuale dell'agenzia |
| **Sull'intero importo** | Calcola la commissione sull'importo con l'IVA; altrimenti si calcola su quello senza IVA |
| **All inclusive adulto**, **Ragazzo**, **Bambino**, **Infant** | La quota a persona per ogni notte |
| **Importo** | La quota agenzia della prenotazione |
| **Netto** | L'importo meno la commissione |
| **All incl.** | Notti per persone per quota |
| **Totale** | Netto più all inclusive; con **Transfert**, la somma dei trasferimenti |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge le prenotazioni del gruppo |
| **Excel** | Salva l'elenco in un file |
| **Stampa la proposta** | Stampa il prospetto. È fermo finché mancano le prenotazioni o l'agenzia |

Il doppio clic su una riga apre la [scheda della prenotazione](prenotazione.md).

## Come si fa

### Preparare la proposta per un gruppo

1. Scegli **Soggiorno** o **Transfert**.
2. Scrivi **Numero** e **Data**.
3. Scegli **Gruppo**: compaiono le sue prenotazioni.
4. Scegli **Agenzia** e controlla commissione e quote all inclusive.
5. Verifica i totali nel riepilogo.
6. Premi **Stampa la proposta**: il prospetto si apre pronto da stampare.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegli il gruppo: qui compaiono le sue prenotazioni.* | Non hai ancora scelto il gruppo | Sceglilo |
| *Questo gruppo non ha prenotazioni.* | Nessuna prenotazione è collegata al gruppo, o sono tutte annullate | Indica il gruppo nella scheda delle prenotazioni |
| *Nessuna prenotazione del gruppo ha un transfert.* | Mancano gli importi dei trasferimenti | Compilali nella scheda delle prenotazioni |
| *Scegli l'agenzia* | L'agenzia manca e la stampa è ferma | Sceglila |
| *Manca il numero* | **Numero** è vuoto | Scrivilo |
| *Manca la data* | **Data** è vuota | Scrivila |
| *Nei parametri della ditta manca l'aliquota IVA dei clienti* | Senza aliquota la commissione non si può calcolare | Indicala in [Ditte](../configurazione/ditte.md) |

## Note

- La proposta non viene conservata e il numero non avanza da solo: tieni tu il conto di quelli usati.
- L'importo è la **quota agenzia**: una prenotazione in cui paga tutto il cliente vale zero.

## Vedi anche

- [Prenotazioni](prenotazioni.md)
- [Gruppi](../configurazione/gruppi.md)
- [Agenzie](../configurazione/agenzie.md)
- [Fatture](../adempimenti/fatture.md)
