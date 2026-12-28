---
title: Comuni
description: "I comuni italiani con CAP, provincia e codici degli enti."
percorso: Configurazione ▸ Archivi ▸ Comuni
pagina: ComuniView.vue
---

# Comuni

L'elenco dei comuni usato per nascita, residenza, documenti e indirizzi. È un archivio comune.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Comuni
    - **Quando si usa:** se manca un comune o va corretto un dato

---

## A cosa serve

Nella scheda di un ospite non trovi il comune di residenza: lo aggiungi qui.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Comuni](../assets/img/configurazione/comuni.png)

Griglia con **Codice**, **Cod. Cat.**, **Descrizione**, **CAP**, **Prov.**, **Regione**, **Codice Rifiuti**, **Uff. Registro**, **Uff. IVA**, **Cod. Istat**; la scheda si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Assegnato in automatico ai comuni nuovi |
| **Cod. Catastale**, **Descrizione**, **CAP**, **Prov.**, **Regione** | Dati del comune |
| **Codice Rifiuti**, **Ufficio Registro**, **Ufficio IVA**, **Ufficio Imposte**, **Codice Istat**, **Azienda USL** | Codici degli enti |
| **Cod. Sch. PS** | Codice per la schedina di polizia |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Secondo i [permessi](permessi.md) |
| **Scarica** | Scarica l'elenco dei comuni dal registro RENTRI e aggiorna l'archivio. Compare solo se l'assistenza ha configurato il certificato RENTRI, che a un albergo di norma non serve |
| **Stampa** | Stampa l'archivio |
| **Salva** ++f2++, **Annulla** | Nella finestra |

## Come si fa

### Aggiungere un comune

1. Premi **Aggiungi**.
2. Compila descrizione, CAP, provincia e, per la questura, **Cod. Sch. PS**.
3. Premi **Salva**: compare *I dati sono stati correttamente salvati!*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Vuoi eliminare il record selezionato? L'operazione non si può annullare.* | Conferma di **Elimina** | **Elimina** o **Annulla** |
| *In archivio esiste già un record con lo stesso codice.* | Codice già usato | Cambia codice |

## Note

Nessuna nota.

## Vedi anche

- [Nazionalità](nazionalita.md)
- [Ospiti](ospiti.md)
