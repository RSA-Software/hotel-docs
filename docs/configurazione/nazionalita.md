---
title: Nazionalità
description: "Nazioni e nazionalità con i codici per questura, ISTAT e fatturazione."
percorso: Configurazione ▸ Archivi ▸ Nazionalità
pagina: NazioniView.vue
---

# Nazionalità

L'elenco delle nazioni usato nelle anagrafiche, nelle schedine e nelle statistiche. È un archivio comune.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Nazionalità
    - **Quando si usa:** se manca una nazione o cambia un codice ufficiale

---

## A cosa serve

L'ISTAT richiede di contare gli arrivi per provenienza: la **Riga Istat C59** di ogni nazione dice in quale riga del modello finisce.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Nazionalità](../assets/img/configurazione/nazionalita.png)

Griglia con **Codice**, **Nazionalità**, **Nazione**, **ISO-2**, **ISO**, **UE**, **Non Attiva**; la scheda si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Codice di testo, per esempio ITA |
| **Nazionalità**, **Nazione** | Aggettivo e nome del paese |
| **ISO Alpha-2**, **Codice ISO**, **Codice UNICO** | Codifiche |
| **Nazione UE**, **Fiscalità Privilegiata**, **Non Attiva** | Opzioni |
| **Cod. Sch. PS** | Codice per la schedina di polizia |
| **Riga Istat C59** | Da 0 a 55 |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Secondo i [permessi](permessi.md) |
| **Stampa** | Stampa l'elenco |
| **Salva** ++f2++, **Annulla** | Nella finestra |

## Come si fa

### Correggere un codice per la questura

1. Fai doppio clic sulla nazione.
2. Modifica **Cod. Sch. PS** o **Riga Istat C59**.
3. Premi **Salva**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La riga Istat C59 va da 0 a 55.* | Numero fuori intervallo | Correggi |
| *In archivio esiste già un record con lo stesso codice.* | Codice già usato | Cambia codice |

## Note

Nessuna nota.

## Vedi anche

- [Questura e ISTAT](../adempimenti/questura-e-istat.md)
- [Ospiti](ospiti.md)
