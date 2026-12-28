---
title: Causali contabili
description: "I modelli che preparano le registrazioni di prima nota."
percorso: Contabilità ▸ Causali contabili
pagina: CausaliContabiliView.vue
---

# Causali contabili

Ogni causale dice a quale registro va una registrazione, se riguarda un cliente o un fornitore e quali righe contabili preparare.

!!! info "In sintesi"
    - **Dove si trova:** pagina [Contabilità](contabilita.md), riquadro **Piano dei conti** ▸ **Causali contabili**.
    - **Quando si usa:** all'avvio e quando serve un nuovo tipo di registrazione.

---

## A cosa serve

Per esempio, la causale "fattura acquisto" va nel registro acquisti, è in relazione con i fornitori e ha già le righe del costo, dell'IVA e del debito: in prima nota restano da scrivere solo i dati del documento.

## Prima di cominciare

- Il [piano dei conti](piano-dei-conti.md).

## La schermata

![Causali contabili](../assets/img/adempimenti/causali-contabili.png)

L'elenco mostra **Codice**, **Descrizione** e **Registro**. La scheda si apre in una finestra grande: in alto la causale, sotto la griglia **Righe contabili**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Obbligatori. |
| **Cod. Aggancio** | Facoltativo. |
| **Registro Fiscale** | 1 solo libro giornale, 2 acquisti, 3 fatture emesse, 4 corrispettivi, 5 fatture in sospensione, 6 acquisti CEE, 7 fatture emesse CEE. |
| **Relazione** | Cliente, fornitore o nessuno. |
| **Sezione** | Facoltativa. |
| **Tipo Documento** | Per esempio fattura o nota di credito. |
| **Centro di Costo**, **Commessa**, **Dettagli** | Se in registrazione sono nascosti, facoltativi o obbligatori. |
| **Opzioni** | **Causale Libera**, **Causale IVA**, **Bene Dest.to Rivendita**, **Nota Variazione**, **Richiesta Allegati su Registrazione**, **Iva di Cassa D.L. 185/2008**, **Iva di Cassa D.L. 83/2012**, **Inc./Pag. con Esigibilita' IVA**, **Split Payment - IVA versata dal committente art. 17-ter D.P.R. 633/72**, **Disabilita Gestione Scadenze**. |
| Righe: **N.**, **Mastro**, **Conto**, **Sottoconto**, **Descrizione**, **Imputazione**, **D/A** | Le righe che la prima nota preparerà; **Imputazione** dice quale importo mettere nella riga. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Gestione delle causali. |
| **Stampa** | Stampa le causali. |
| **Salva** (++f2++), **Annulla** | Nella finestra della scheda. |

## Come si fa

### Creare una causale

1. Premi **Aggiungi**.
2. Scrivi **Codice** e **Descrizione**.
3. Scegli **Registro Fiscale** e **Relazione** e spunta le opzioni.
4. Compila le righe con conto, **Imputazione** e **D/A**. Sui mastri clienti e fornitori conto e sottoconto non si indicano: li mette la registrazione.
5. Premi **Salva**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non e' possibile selezionare piu' di un'opzione per l'IVA per Cassa!* | Spuntate entrambe le opzioni. | Lasciane una. |
| *Riga &lt;numero&gt;: manca il conto.* / *manca il sottoconto.* | Riga incompleta. | Completa il conto. |
| *Riga &lt;numero&gt;: manca l'imputazione.* / *manca Dare / Avere.* | Riga incompleta. | Scegli i valori. |
| *Non è possibile eliminare il record.* | Causale già usata in registrazioni o documenti, o proposta per clienti o fornitori. | Lasciala in archivio. |
| *In archivio esiste già un record con lo stesso codice.* | Codice duplicato. | Cambia codice. |

## Note

Se **Codice** o **Descrizione** sono vuoti, **Salva** porta il cursore sul campo mancante.

## Vedi anche

- [Prima nota](prima-nota.md)
- [Mastri, conti e sottoconti](piano-dei-conti.md)
