---
title: Scheda conto
description: "I movimenti di un qualsiasi conto del piano dei conti."
percorso: Contabilità ▸ Scheda conto
pagina: SchedaContoView.vue
---

# Scheda conto

Mostra i movimenti di un sottoconto del piano dei conti (cassa, banca, ricavi, costi…), oppure di un cliente o fornitore partendo dal suo mastro.

!!! info "In sintesi"
    - **Dove si trova:** pagina [Contabilità](contabilita.md), riquadro **Schede** ▸ **Scheda conto**.
    - **Quando si usa:** per controllare un conto, per esempio la banca contro l'estratto conto.

---

## A cosa serve

Per esempio, per la riconciliazione di fine mese scegli mastro, conto e sottoconto della banca, imposta il mese e confronti le righe con l'estratto conto.

## Prima di cominciare

- Il [piano dei conti](piano-dei-conti.md).

## La schermata

![Scheda conto](../assets/img/adempimenti/scheda-conto.png)

Come le schede cliente e fornitore: comandi, filtri, movimenti e totali. Le righe dei fornitori sono in rosso, quelle senza intestatario in verde.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Mastro**, **Conto** | Si scelgono in cascata. |
| **Sottoconto** / **Cliente** / **Fornitore** | Il terzo codice cambia nome secondo il mastro scelto. |
| **Data Iniziale**, **Data Finale** | Periodo; la data finale è obbligatoria. |
| **Sezione** | Restringe a una sezione. |
| **Calcola Saldo Iniziale**, **Aggiornamento Automatico** | Come nella [Scheda cliente](scheda-cliente.md). |

Un codice che non esiste torna a zero.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Filtra** | Rilegge i movimenti. |
| **Modifica** | Apre la registrazione della riga. |
| **Stampa**, **Esp. Excel** | Stampa o esporta le righe spuntate. |
| **Seleziona**, **Deseleziona** | Spunta o toglie la spunta a tutte le righe. |

## Come si fa

### Consultare un conto

1. Scegli **Mastro**, **Conto** e **Sottoconto**.
2. Indica il periodo.
3. Premi **Filtra**: compaiono i movimenti con il saldo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare il mastro.* / *Indicare il conto.* / *Indicare il sottoconto.* | Conto incompleto. | Completa i tre codici. |
| *Indicare mastro, conto e sottoconto.* | Stampa senza conto. | Scegli il conto. |
| *Indicare la data iniziale.* / *Indicare la data finale.* | Data mancante. | Compilala. |
| *La data finale è precedente alla data iniziale.* | Date invertite. | Correggile. |
| *Nessun movimento nel periodo indicato.* | Niente da mostrare. | Allarga il periodo. |
| *Selezionare almeno una riga da stampare.* | Nessuna riga spuntata. | Premi **Seleziona**. |
| *Il report non ha prodotto alcun risultato.* | La stampa è vuota. | Controlla i filtri. |

## Note

Per stampare molti conti insieme usa la [Stampa delle schede](stampa-schede.md).

## Vedi anche

- [Stampa delle schede](stampa-schede.md)
- [Registri e stampe contabili](stampe-contabili.md)
