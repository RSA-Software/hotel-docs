---
title: Mastri, conti e sottoconti
description: "Gli archivi del piano dei conti: tre livelli, con i saldi dell'anno."
percorso: Contabilità ▸ Piano dei conti
pagina: MastriView.vue
---

# Mastri, conti e sottoconti

Il piano dei conti ha tre livelli: il **mastro** raggruppa i **conti**, e ogni conto i **sottoconti** su cui si registra.

!!! info "In sintesi"
    - **Dove si trova:** pagina [Contabilità](contabilita.md), riquadro **Piano dei conti** ▸ **Mastri**, **Conti**, **Sottoconti**.
    - **Quando si usa:** quando serve un conto nuovo o vuoi vedere i saldi.

---

## A cosa serve

Per esempio, per registrare a parte le spese di lavanderia crei un sottoconto sotto il conto dei costi per servizi. Clienti e fornitori hanno i loro mastri e si gestiscono dalle rispettive anagrafiche.

## Prima di cominciare

- Il mastro va creato prima del conto, il conto prima del sottoconto.
- Il mastro clienti e il mastro fornitori si indicano sulla [ditta](../configurazione/ditte.md).

## La schermata

![Mastri](../assets/img/adempimenti/piano-dei-conti.png)

Ognuna delle tre voci è un elenco con **Cerca** e le colonne **Dare**, **Avere** e **Saldo** dell'anno. La scheda si apre in una finestra, con i **Saldi per sezione**.

## Campi e indicatori

| Scheda | Campi |
|---|---|
| Mastro | **Codice**, **Descrizione** (obbligatori), **Iva Esente**. |
| Conto | **Mastro**, **Codice**, **Descrizione** (obbligatori). |
| Sottoconto | **Mastro**, **Conto**, **Codice**, **Descrizione** (obbligatori); **Tipo** (attività, passività, costi, ricavi, transitori); centri di costo e commesse **Obbligatori in registrazione**, **Centro di Costo Pref.**; **Codice per Trasferimento**; **Riclassificazione**. |

Il **Tipo** del sottoconto serve al bilancio di verifica per classificarlo; i transitori ne restano fuori.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi** | Nuova voce. |
| **Modifica** | Apre la voce scelta. |
| **Elimina** | Cancella, dopo conferma. |
| **Stampa** | Stampa la tabella. Per i mastri scegli intervallo di codici, filtro e ordinamento. |
| **Salva** (++f2++), **Annulla** | Nella finestra della scheda. |

## Come si fa

### Creare un sottoconto

1. Apri **Sottoconti** e premi **Aggiungi**.
2. Scegli **Mastro** e **Conto**.
3. Scrivi **Codice** e **Descrizione** e scegli il **Tipo**.
4. Premi **Salva**: la riga compare in elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *È necessario selezionare una riga!* | **Elimina** senza selezione. | Clicca una riga. |
| *Vuoi eliminare il record selezionato? L'operazione non si può annullare.* | Conferma di cancellazione. | Conferma solo se sei sicuro. |
| *Non è possibile eliminare il record.* | La voce è usata: ha conti o sottoconti sotto di sé, movimenti, saldi, causali o altri collegamenti. | Lasciala in archivio. |
| *In archivio esiste già un record con lo stesso codice.* | Codice duplicato. | Usa un altro codice. |
| *Il codice del Mastro non é valido o disponibile.* | Mastro o conto superiore inesistente. | Crea prima il livello superiore. |
| *Non si possono inserire conti sul Mastro Clienti o sul Mastro Fornitori* | Sotto quei mastri i codici sono riservati. | Usa un altro mastro. |

## Note

Gli importi dell'elenco riguardano l'anno di esercizio. Se non tornano, vedi [Ricalcolo saldi contabili](../configurazione/ricalcolo-saldi.md).

## Vedi anche

- [Stampa piano dei conti](stampa-piano-dei-conti.md)
- [Causali contabili](causali-contabili.md)
