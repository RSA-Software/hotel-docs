---
title: Banche
description: "Le banche della ditta, di clienti e di fornitori."
percorso: Configurazione ▸ Archivi ▸ Banche
pagina: BancheView.vue
---

# Banche

L'elenco delle banche, con coordinate e sottoconto contabile. È un archivio comune.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Banche
    - **Quando si usa:** quando serve una banca per un pagamento, un cliente, un fornitore o la ditta

---

## A cosa serve

Un fornitore comunica un nuovo IBAN: crei la banca e la scegli nella sua scheda.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Banche](../assets/img/configurazione/banche.png)

Griglia con **Codice**, **Descrizione**, **Indirizzo**, **Città**, **ABI**, **CAB**, **IBAN**; la scheda si apre in una finestra (**Nuova Banca** / **Modifica Banca**).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Obbligatori; la descrizione va in maiuscolo |
| **Indirizzo**, **Città**, **Prov.**, **CAP**, **Telefono** | Anagrafica |
| **Cod. Azienda**, **Dipendenza**, **CIN**, **ABI**, **CAB**, **Num. Conto**, **Sportello**, **IBAN**, **Swift (BIC)** | Coordinate bancarie |
| **Sottoconto** | Il conto contabile della banca |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Secondo i [permessi](permessi.md) |
| **Stampa** | Stampa da **Codice da** a **Codice a**, con **Filtro Descrizione** e **Ordinamento** |
| **Salva** ++f2++, **Annulla** | Nella finestra |

## Come si fa

### Aggiungere una banca

1. Premi **Aggiungi**.
2. Scrivi codice, descrizione e IBAN.
3. Premi **Salva**: compare *I dati sono stati correttamente salvati!*

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *L'IBAN non supera il controllo del carattere di verifica: potrebbe esserci un errore di battitura. Vuoi salvare lo stesso?* | IBAN sospetto | **Correggi** per rivederlo, **Salva** se è giusto |
| *Il codice del Sottoconto non é valido o disponibile.* | Sottoconto inesistente | Sceglilo di nuovo |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un'altra postazione ha usato il codice proposto | Niente: prendi nota del codice nuovo |
| *In archivio esiste già un record con lo stesso codice.* | Codice già usato | Cambia codice |
| *Vuoi eliminare il record selezionato? L'operazione non si può annullare.* | Conferma di **Elimina** | **Elimina** o **Annulla** |

## Note

L'IBAN non è obbligatorio.

## Vedi anche

- [Pagamenti](pagamenti.md)
- [Piano dei conti](../adempimenti/piano-dei-conti.md)
