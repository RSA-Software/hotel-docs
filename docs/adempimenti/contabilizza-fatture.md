---
title: Contabilizza fatture
description: "Registra in Prima Nota le fatture emesse."
percorso: Doc. Fiscali ▸ Contabilizza fatture
pagina: ContabilizzaFatture.vue
---

# Contabilizza fatture

La schermata **Contabilizza Fatture** crea in blocco le registrazioni di prima nota delle fatture emesse.

!!! info "In sintesi"

    - **Dove si trova:** Doc. Fiscali ▸ Contabilizza fatture
    - **Quando si usa:** a fine giornata o a fine periodo.

---

## A cosa serve

A fine settimana indichi il registro e il periodo e contabilizzi in una volta sola tutte le fatture emesse.

## Prima di cominciare

- Le fatture devono essere emesse.
- Controlla i conti impostati sulla [ditta](../configurazione/ditte.md).

## La schermata

![Contabilizza fatture](../assets/img/adempimenti/contabilizza-fatture.png)

Tre riquadri: **Documenti da Contabilizzare**, **Registrazione** e **Imputazioni Contabili**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Registro** | Il registro dei documenti. |
| **Da Numero**, **A Numero** | Intervallo dei numeri, di sola lettura. |
| **Da Data**, **A Data** | Periodo dei documenti. |
| **Data Contabilizzazione** | In bianco vale la data di ogni documento. |
| **Imputazioni Contabili** | Mastro, conto e sottoconto di Bolli, Spese Accessorie, Abbuoni, Acconti, Omaggi, Ritenuta d'Acconto. Barra spaziatrice o doppio clic aprono la ricerca. |

!!! note

    I conti arrivano dalla ditta e ci tornano: se li cambi qui, la prossima contabilizzazione parte da questi.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge i dati. |
| **Azzera** | Riporta i conti a quelli impostati sulla ditta. |
| **Contabilizza** | Crea le registrazioni. |

## Come si fa

### Contabilizzare un periodo

1. Scegli il **Registro**.
2. Indica **Da Data** e **A Data**.
3. Controlla le imputazioni.
4. Premi **Contabilizza**.
5. Conferma con **Contabilizza**: compare il numero dei documenti contabilizzati.

La registrazione di una fattura è intestata al cliente, con il suo pagamento.

Salvate, annullate e già contabilizzate restano fuori.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nel registro &lt;registro&gt; non ci sono fatture dell'anno &lt;anno&gt;: non c'è niente da contabilizzare.* | Registro senza documenti. | Cambia registro. |
| *Il numero finale deve essere maggiore o uguale a quello iniziale.* | Intervallo errato. | Controlla i numeri. |
| *Indicare la data iniziale.* / *La data finale deve essere maggiore o uguale a quella iniziale.* | Periodo errato. | Correggi le date. |
| *La data di contabilizzazione non appartiene all'esercizio in corso.* | Data fuori esercizio. | Cambiala o lasciala vuota. |
| *&lt;voce&gt;: indicare il conto.* / *&lt;voce&gt;: indicare il sottoconto.* | Imputazione incompleta. | Completa la riga. |
| *Il mastro fornitori non si può usare per queste imputazioni.* | Conto non ammesso. | Scegline un altro. |
| *Verranno create le registrazioni di prima nota per le fatture emesse dal numero &lt;numero&gt; al &lt;numero&gt; del registro &lt;registro&gt;. Vuoi continuare?* | Conferma. | Premi **Contabilizza**. |
| *Nessuna fattura contabilizzata.* | Niente da fare. | Controlla il periodo. |
| *Contabilizzate &lt;n&gt; fatture su &lt;n&gt; esaminate.* | Esito. | Leggi gli eventuali avvisi. |
| *Documento N. &lt;numero&gt;/&lt;registro&gt;: &lt;motivo&gt;* | Un documento è stato saltato. | Correggilo e ripeti. |
| *Il documento non ha una causale contabile: non e' possibile contabilizzarlo.* | Manca la causale sul documento. | Indicala nella [scheda](documento.md). |

## Note

Nessuna nota.

## Vedi anche

- [Fatture](fatture.md)
- [Prima nota](prima-nota.md)
