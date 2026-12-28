---
title: Tabelle
description: "Le tabelle semplici dell'albergo: caratteristiche, reparti, listini, lingue, documenti, casse e altre."
percorso: Configurazione ▸ Archivi ▸ Tabelle
pagina: Tabelle.vue
---

# Tabelle

Le liste di voci che compaiono nelle tendine del programma. Si modificano direttamente nelle righe.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Tabelle
    - **Quando si usa:** nella prima configurazione e quando serve una voce nuova

---

## A cosa serve

Arriva un tipo di documento che non hai: scegli **Tipi di documento**, aggiungi la riga con la descrizione e il codice della questura e salvi.

## Prima di cominciare

- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, le voci si leggono soltanto. I **Tipi di listino** restano liberi.

## La schermata

![Tabelle](../assets/img/configurazione/tabelle.png)

A sinistra l'indice, con il numero di voci accanto a ogni tabella; a destra le righe della tabella scelta, la ricerca *Cerca per codice o nome* e i comandi.

| Gruppo | Tabelle e colonne |
|---|---|
| Camere | **Caratteristiche camere** (Descrizione); **Tipi di disposizione** (Descrizione, Sigla); **Reparti** (Descrizione, Codice gestionale, Reparto cassa, Reparto cassa 2, Non fiscale) |
| Prezzi e addebiti | **Tipi di listino** (Descrizione) |
| Ospiti e questura | **Lingue**; **Motivi di viaggio**; **Professioni**; **Mezzi di trasporto** (Descrizione, Tipo, Ora di arrivo, Luogo di arrivo); **Tipi di documento** (Descrizione, Codice questura) |
| Cassa | **Casse** (Descrizione, con il numero di **Movimenti**) |

Trattamenti, supplementi, sconti, convenzioni, voci di addebito e trattamenti camping hanno schermate proprie: vedi [Trattamenti](trattamenti.md), [Supplementi](supplementi.md), [Sconti](sconti.md), [Voci di addebito](voci-di-addebito.md), [Convenzioni](convenzioni.md), [Trattamenti camping](trattamenti-camping.md).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Codice | Fino a 4 caratteri, in maiuscolo; per Reparti, Motivi di viaggio, Professioni e Tipi di documento è numerico e si assegna da solo. Si scrive solo sulle righe nuove |
| **Tipo** (mezzi di trasporto) | Altro, Auto, Moto, Treno, Aereo |
| **&lt;n&gt; righe da salvare** | Modifiche non ancora registrate |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** ++f2++ | Salva le righe modificate |
| **Nuova riga** | Aggiunge una voce |
| **Duplica** | Copia la voce scelta |
| **Elimina** | Cancella la voce scelta, se non è usata |
| **Annulla modifiche** | Rilegge le voci salvate |
| **Stampa** | Stampa la tabella (non disponibile per Reparti e Tipi di documento) |

## Come si fa

### Aggiungere una voce

1. Scegli la tabella a sinistra.
2. Scrivi il codice nell'ultima riga (**Nuova riga: scrivi il codice**; nelle tabelle numeriche scrivi la descrizione).
3. Compila le altre colonne.
4. Premi **Salva**: compare *Voce salvata*.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il codice* / *Manca la descrizione* | Campo vuoto | Compilalo |
| *&lt;campo&gt;: scrivi l’ora come 08:30* | Ora scritta male | Usa hh:mm |
| *Niente da salvare* | Nessuna modifica | — |
| *&lt;n&gt; voci non salvate: guarda le righe in rosso* | Alcune righe sono state rifiutate | Correggi le righe in rosso |
| *Il codice è di 4 caratteri al massimo* / *Il codice deve essere un numero* / *Il codice &lt;codice&gt; c'è già* | Codice non valido | Cambialo |
| *Tipo di mezzo non valido* | Tipo errato | Sceglilo dall'elenco |
| *La voce è stata modificata da un'altra postazione: rileggila prima di salvare* | Salvataggio concorrente | **Annulla modifiche** e riprova |
| *La voce è stata cancellata da un'altra postazione* / *La voce è già stata cancellata* | Voce non più presente | Rileggi |
| *Scegli prima la voce da duplicare* / *Scegli prima la voce da eliminare* | Nessuna riga scelta | Clicca una riga |
| *&lt;desc&gt; sarà tolto da &lt;tabella&gt;.* | Conferma di eliminazione | **Elimina** per procedere |
| *Non si può eliminare &lt;codice&gt;: compare in &lt;elenco&gt;* | La voce è usata (camere, arrivi, prenotazioni, addebiti, prezzi, agenzie, soggiorni, ospiti, schedine, cassa) | Non si cancella |
| *Una voce modificata andrà persa.* / *&lt;n&gt; voci modificate andranno perse.* | Cambi tabella o chiudi la linguetta con modifiche in sospeso | **Lascia** per perderle |
| *Si rileggono le voci come sono salvate.* | Conferma di **Annulla modifiche** | Conferma se vuoi scartare |
| *Nessuna voce contiene “&lt;testo&gt;”.* | Ricerca senza risultati | Cambia testo |

## Note

Per le casse che hanno già movimenti il cestino non compare.

## Vedi anche

- [Camere e tipologie](camere-e-tipologie.md)
- [Ospiti](ospiti.md)
