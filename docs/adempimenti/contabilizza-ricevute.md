---
title: Contabilizza ricevute
description: "Registra in Prima Nota le ricevute fiscali emesse."
percorso: Doc. Fiscali ▸ Contabilizza ricevute
pagina: ContabilizzaFatture.vue
---

# Contabilizza ricevute

La schermata **Contabilizza Ricevute Fiscali** crea in blocco le registrazioni di prima nota delle ricevute fiscali emesse.

!!! info "In sintesi"

    - **Dove si trova:** Doc. Fiscali ▸ Contabilizza ricevute
    - **Quando si usa:** a fine giornata o a fine periodo.

---

## A cosa serve

A fine settimana indichi il registro e il periodo e contabilizzi in una volta sola tutte le ricevute fiscali emesse.

## Prima di cominciare

- Le ricevute fiscali devono essere emesse.
- Controlla i conti impostati sulla [ditta](../configurazione/ditte.md).

## La schermata

![Contabilizza ricevute](../assets/img/adempimenti/contabilizza-ricevute.png)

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

La registrazione di una ricevuta porta il nome del cliente o, se manca, dell'ospite. Una ricevuta per corrispettivo non pagato senza cliente si contabilizza solo se ha l'agenzia.

Salvate, annullate e già contabilizzate restano fuori.

Un documento con il totale negativo si registra al contrario di uno positivo: quello che andrebbe in dare va in avere, e viceversa. Vale anche quando è negativa una sola aliquota.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nel registro &lt;registro&gt; non ci sono ricevute fiscali dell'anno &lt;anno&gt;: non c'è niente da contabilizzare.* | Registro senza documenti. | Cambia registro. |
| *Il numero finale deve essere maggiore o uguale a quello iniziale.* | Intervallo errato. | Controlla i numeri. |
| *Indicare la data iniziale.* / *La data finale deve essere maggiore o uguale a quella iniziale.* | Periodo errato. | Correggi le date. |
| *La data di contabilizzazione non appartiene all'esercizio in corso.* | Data fuori esercizio. | Cambiala o lasciala vuota. |
| *&lt;voce&gt;: indicare il conto.* / *&lt;voce&gt;: indicare il sottoconto.* | Imputazione incompleta. | Completa la riga. |
| *Il mastro fornitori non si può usare per queste imputazioni.* | Conto non ammesso. | Scegline un altro. |
| *Verranno create le registrazioni di prima nota per le ricevute fiscali emesse dal numero &lt;numero&gt; al &lt;numero&gt; del registro &lt;registro&gt;. Vuoi continuare?* | Conferma. | Premi **Contabilizza**. |
| *Nessuna ricevuta fiscale contabilizzata.* | Niente da fare. | Controlla il periodo. |
| *Contabilizzate &lt;n&gt; ricevute fiscali su &lt;n&gt; esaminate.* | Esito. | Leggi gli eventuali avvisi. |
| *Documento N. &lt;numero&gt;/&lt;registro&gt;: &lt;motivo&gt;* | Un documento è stato saltato. | Correggilo e ripeti. |
| *Il documento non ha una causale contabile: non e' possibile contabilizzarlo.* | Manca la causale sul documento. | Indicala nella [scheda](documento.md). |
| *La Ricevuta Fiscale di Corr. non Pagato non ha assegnato il Cliente o l'Agenzia.* | CNP senza cliente né agenzia. | Completa la ricevuta. |

## Note

Nessuna nota.

## Vedi anche

- [Ricevute e scontrini](ricevute.md)
- [Prima nota](prima-nota.md)
