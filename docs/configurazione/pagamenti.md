---
title: Pagamenti
description: "Le condizioni di pagamento: tipo, rate, scadenze e spese."
percorso: Configurazione ▸ Archivi ▸ Pagamenti
pagina: PagamentiView.vue
---

# Pagamenti

Le condizioni di pagamento usate nei documenti e nelle anagrafiche. È un archivio comune.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Pagamenti
    - **Quando si usa:** nella prima configurazione o per un accordo di pagamento nuovo

---

## A cosa serve

Con l'azienda convenzionata concordi il bonifico a 30 e 60 giorni fine mese: crei il pagamento con due rate e lo assegni al cliente.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Pagamenti](../assets/img/configurazione/pagamenti.png)

Griglia con **Codice**, **Descrizione**, **Tipo Pagamento**, **Tipo Scadenza**, **Rate**, **Giorni Inizio Scad.**, **Periodicità**; la scheda si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **Cod. Aggancio** | Identificazione |
| **Tipo Pagamento** | Rimessa diretta, RI.BA., RID, assegno, contanti, bonifico, carta di pagamento, SEPA, PagoPA e altri |
| **Tipo Scadenza** | **DATA FATTURA**, **FINE MESE**, **DATA DIVERSA** |
| **N° Rate**, **Inizio Scadenza**, **Periodicità** | Numero delle rate e loro distanza |
| **1°/2°/3° Mese Escluso** | Mesi in cui non far cadere le scadenze (**NESSUNO** per non escludere) |
| **Tratta IVA** | **No Tratta**, **Si Tratta**, **Prima Rata** |
| **Nota "Assolve agli obblighi di cui all'art. 62 co. 1 D.L. 24/1/2012 n. 1, convertito con..."** | Stampa la nota sui documenti |
| **Spese Bolli**, **Commissioni Bancarie** | Importo e **Addebita in fattura** |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Secondo i [permessi](permessi.md) |
| **Stampa** | Stampa la tabella, con limiti di codice, filtro e ordinamento |
| **Salva** ++f2++, **Annulla** | Nella finestra |

## Come si fa

### Creare un pagamento

1. Premi **Aggiungi**.
2. Scrivi la descrizione e scegli **Tipo Pagamento** e **Tipo Scadenza**.
3. Indica rate, inizio e periodicità.
4. Premi **Salva**: compare *I dati sono stati correttamente salvati!*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il codice del Tipo di Pagamento non è valido o disponibile.* | Il pagamento scelto in un'anagrafica non esiste | Sceglilo di nuovo |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un'altra postazione ha usato il codice proposto | Niente: prendi nota del codice nuovo |
| *In archivio esiste già un record con lo stesso codice.* | Codice già usato | Cambia codice |
| *Vuoi eliminare il record selezionato? L'operazione non si può annullare.* | Conferma di **Elimina** | **Elimina** o **Annulla** |

## Note

Nessuna nota.

## Vedi anche

- [Banche](banche.md)
- [Clienti](clienti.md)
- [Scadenze](../adempimenti/scadenze.md)
