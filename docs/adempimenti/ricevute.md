---
title: Ricevute e scontrini
description: "Elenco delle ricevute fiscali: cercarle, ristamparle e correggerle."
percorso: Doc. Fiscali ▸ Ricevute e scontrini
pagina: GestioneRicevuteFiscaliView.vue
---

# Ricevute e scontrini

La schermata **Gestione Ricevute Fiscali** elenca le ricevute emesse e permette di lavorarci.

!!! info "In sintesi"

    - **Dove si trova:** Doc. Fiscali ▸ Ricevute e scontrini
    - **Quando si usa:** per ritrovare o ristampare una ricevuta.

---

## A cosa serve

Un ospite ha smarrito la ricevuta: cerchi la data, selezioni la riga e premi **Stampa**.

## Prima di cominciare

- Le ricevute dei soggiorni si emettono di norma da [Conto e partenza](../front-office/conto-e-partenza.md).

## La schermata

![Ricevute e scontrini](../assets/img/adempimenti/ricevute.png)

Comandi e filtri, poi i pulsanti di stato, la griglia e in basso il numero dei documenti e il totale. I filtri funzionano come nelle [fatture](fatture.md).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Stati | **TUTTE**, **SALVATE**, **STAMPATE**, **ANNULLATE**, **CONTABILIZZATE**. |
| Colonne | Numero, Anno, Data, Cliente, Rag. Sociale, Tot. da Pagare, Totale, Pagamento, Agente, Operatore, Stato, Sync. |
| *(senza intestatario)* | La ricevuta non ha un cliente. |
| Righe in rosso | Ricevute per corrispettivo non pagato (CNP). |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo** | Apre la [scheda](documento.md) di una ricevuta nuova. |
| **Modifica** (o doppio clic) | Apre la scheda. |
| **Duplica** | Copia la ricevuta selezionata in una nuova. |
| **Stampa** | Produce il PDF. |
| **Elimina** | Cancella la ricevuta selezionata. |
| **Mod. Cliente** | Apre la scheda del cliente. |
| **Esp. Excel** | Esporta in Excel. |
| **Forza Invio** | Rimanda la ricevuta alla prossima sincronizzazione. |

## Come si fa

### Ristampare una ricevuta

1. Scegli il periodo.
2. Clicca la ricevuta.
3. Premi **Stampa**: compare il PDF.

### Eliminare una ricevuta

1. Clicca la ricevuta e premi **Elimina**.
2. Premi **Elimina** nella conferma.
3. Se la ricevuta ha incassi registrati compare una seconda domanda con l'importo.

!!! warning

    L'eliminazione non si può annullare.

Eliminando la ricevuta, gli addebiti tornano disponibili; per una CNP anche la prenotazione torna senza ricevuta.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *È necessario selezionare una riga!* | Nessuna riga scelta. | Clicca la ricevuta. |
| *La ricevuta fiscale selezionata non ha un cliente intestatario.* | **Mod. Cliente** su una ricevuta senza cliente. | Non c'è una scheda da aprire. |
| *Vuoi rimandare la ricevuta fiscale n. &lt;numero&gt; alla prossima sincronizzazione?* | Conferma di **Forza Invio**. | Conferma se va inviata di nuovo. |
| *Documento con incassi* — *Per il documento risultano già incassi per &lt;importo&gt; Euro. Se continui con l' operazione devi correggere manualmente lo scadenzario. Vuoi eliminare comunque il documento?* | Il documento ha scadenze già incassate. | **Annulla** per lasciarlo; **Elimina comunque** solo se poi sistemi gli incassi. |
| *La ricevuta CNP è già in una fattura all'agenzia: elimina prima la fattura.* | La CNP è già fatturata. | Elimina prima la [fattura](fatture.md). |

## Note

Nessuna nota.

## Vedi anche

- [Corrispettivi non pagati](corrispettivi-non-pagati.md)
- [Riepilogo fatture e ricevute](riepilogo.md)
- [Contabilizza ricevute](contabilizza-ricevute.md)
