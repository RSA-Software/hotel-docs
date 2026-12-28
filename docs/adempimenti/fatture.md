---
title: Fatture
description: "Elenco delle fatture e delle note di credito: cercarle, stamparle, spedirle e correggerle."
percorso: Doc. Fiscali ▸ Fatture
pagina: GestioneFattureView.vue
---

# Fatture

La schermata **Gestione Fatture** elenca le fatture e le note di credito e raccoglie i comandi per lavorarci.

!!! info "In sintesi"

    - **Dove si trova:** Doc. Fiscali ▸ Fatture
    - **Quando si usa:** per ritrovare una fattura, ristamparla, spedirla, stornarla o inviarla in formato elettronico.

---

## A cosa serve

Un cliente richiede copia della fattura del mese scorso: apri **Filtri**, indichi il periodo e il suo nome, selezioni la riga e premi **Email** o **Stampa**.

## Prima di cominciare

- I [clienti](../configurazione/clienti.md) e i [pagamenti](../configurazione/pagamenti.md) devono essere registrati.
- Le fatture dei soggiorni nascono di norma da [Conto e partenza](../front-office/conto-e-partenza.md).

## La schermata

![Fatture](../assets/img/adempimenti/fatture.png)

- In alto: i comandi (quelli che non ci stanno finiscono nel menu **⋮**) e il pulsante a imbuto **Filtri**.
- Le scelte del **Periodo** e del **Registro**, e i pulsanti di stato con il numero dei documenti.
- La griglia dei documenti.
- In basso: **Documenti estratti** e **Totale**, calcolati su tutti i documenti estratti e non solo sulla pagina a video. Le note di credito si sottraggono.

All'apertura il periodo parte da 30 giorni indietro.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Periodo**, **Registro** | L'intervallo di tempo e il registro dei documenti mostrati. |
| **TUTTE**, **SALVATE**, **STAMPATE**, **ANNULLATE**, **CONTABILIZZATE**, **INVIATE** | Mostrano solo i documenti in quello stato. **INVIATE** sono quelli già mandati a DigitHub. |
| Finestra **Filtri** | **Dal**, **Al**, **Contiene** (testo cercato nelle righe) e, sotto **Anagrafiche**, intestatario, agente, operatore e causale di magazzino. I pulsanti sono **Azzera** e **Applica**. I filtri attivi compaiono come etichette, con il collegamento **Azzera**. |
| Colonne | Numero, Anno, Data, Cliente, Rag. Sociale, Totale, Tot. da Pagare, Incassi, Agente, Operatore, Split P., Stato, Sync. Alcune compaiono solo sugli schermi larghi. |
| **Incassi** | La descrizione del pagamento e l'icona calendario **Mostra le scadenze della fattura**. |
| **Stato** | SALVATA, STAMPATA, ANNULLATA, CONTABILIZZATA, PARZIAL. EVASA, ORDINE WEB. |
| **Sync** | L'icona a nuvola dice se il documento è *Sincronizzato il ...* o *Non ancora sincronizzato*. |
| Righe in rosso | Note di credito, con gli importi negativi. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova** | Apre la [scheda di un documento](documento.md) nuovo. |
| **Modifica** (o doppio clic) | Apre la scheda del documento. |
| **Nota Credito** | Crea una nota di credito a partire dal documento selezionato. |
| **Duplica** | Crea un documento nuovo copiando quello selezionato. |
| **Stampa** | Produce il PDF del documento. |
| **Email** | Spedisce il PDF. Si attiva solo per documenti stampati o contabilizzati. |
| **Elimina** | Cancella il documento selezionato. |
| **Mod. Cliente** | Apre la scheda del cliente del documento. |
| **Esp. Excel** | Esporta i documenti in un foglio Excel. |
| **Forza Invio** | Rimanda il documento alla prossima sincronizzazione. |
| **Dashboard Fat. El.** | Apre DigitHub in una nuova finestra. |

## Come si fa

### Emettere una nota di credito

1. Clicca la fattura da stornare.
2. Premi **Nota Credito**: si apre la finestra **Emissione Nota Credito**, con il **Documento di Riferimento**.
3. Nel riquadro **Nota di Credito** indica **Numero**, **Registro** e, se serve, **Deposito**.
4. Premi **Emetti Nota di Credito**.

### Duplicare una fattura

1. Clicca la fattura e premi **Duplica**.
2. Indica numero, registro e deposito del nuovo documento. Con **Numero** a 0 lo sceglie il programma: il primo libero del registro.
3. Se non vuoi il collegamento all'originale, spunta **Rimuovi Documento di Riferimento**.
4. Premi **Duplica**.

### Controllare le scadenze di una fattura

1. Premi l'icona calendario nella colonna **Incassi**.
2. Si apre la finestra **Scadenze** con rata, data, pagamento, banca, stato (*Pagata* o *Da pagare*; per le note di credito *Stornata* o *Da stornare*) e importo.
3. Premi **Chiudi**. La finestra è di sola lettura: per incassare usa lo [scadenzario](scadenze.md).

### Spedire una fattura per email

1. Clicca la fattura e premi **Email**.
2. Controlla la finestra **Invia Fattura**: destinatario (l'email del cliente), oggetto e PDF allegato sono già compilati.
3. Spedisci. Il programma registra la data e l'ora dell'invio.

### Esportare in Excel

1. Premi **Esp. Excel**.
2. Indica **Data Inizio**, **Data Fine** e, se vuoi, **Cliente**, **Gruppo Clienti**, **Servizio**, **Pagate / Non Pagate**, **Split Payment**.
3. Premi il pulsante di esportazione (++f2++).

### Eliminare una fattura

1. Clicca la riga e premi **Elimina**.
2. Alla domanda di conferma premi **Elimina**.
3. Se il documento ha incassi registrati compare una seconda domanda con l'importo: premi **Elimina comunque** solo se poi correggi a mano le scadenze.

!!! warning

    L'eliminazione non si può annullare.

Eliminando il documento, gli addebiti del soggiorno tornano disponibili per un nuovo conto. Una fattura all'agenzia eliminata rimette da fatturare le sue ricevute per [corrispettivi non pagati](corrispettivi-non-pagati.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *È necessario selezionare una riga!* | Hai premuto un comando senza scegliere il documento. | Clicca la riga. |
| *Il documento non è ancora stato stampato o contabilizzato: non può essere inviato per email.* | Il documento è ancora solo salvato. | Confermalo dalla sua scheda, poi spediscilo. |
| *Vuoi rimandare la Fattura n. &lt;numero&gt; alla prossima sincronizzazione?* | Conferma di **Forza Invio**. | Conferma solo se va inviata di nuovo. |
| *Vuoi eliminare il record selezionato? L'operazione non si può annullare.* | Conferma di **Elimina**. | Premi **Elimina** solo se sei sicuro. |
| *Documento con incassi* — *Per il documento risultano già incassi per &lt;importo&gt; Euro. Se continui con l' operazione devi correggere manualmente lo scadenzario. Vuoi eliminare comunque il documento?* | Il documento ha scadenze già incassate. | **Annulla** per lasciarlo; **Elimina comunque** solo se poi sistemi gli incassi. |
| *Impostare la Causale di Magazzino dei resi da cliente nei parametri della Ditta (scheda Magazzino, "Resi da Cliente").* | Manca un parametro per le note di credito. | Impostalo nella [ditta](../configurazione/ditte.md). |
| *Impostare la Causale Contabile delle note di credito nei parametri della Ditta (scheda Contabilita', "Note Credito Clienti").* | Manca un parametro per le note di credito. | Impostalo nella [ditta](../configurazione/ditte.md). |

## Note

L'elenco mostra il periodo scelto: se non trovi un documento, allarga il periodo e controlla il registro.

## Vedi anche

- [Scheda di un documento](documento.md)
- [Cruscotto fatture elettroniche](cruscotto-fatture.md)
- [Contabilizza fatture](contabilizza-fatture.md)
