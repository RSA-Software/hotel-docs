---
title: Aliquote IVA
description: "I codici IVA con aliquota, natura, reparto di cassa e totali."
percorso: Configurazione ▸ Archivi ▸ Aliquote IVA
pagina: AliquoteIvaView.vue
---

# Aliquote IVA

I codici IVA usati da addebiti, documenti e contabilità. È un archivio comune.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Aliquote IVA
    - **Quando si usa:** nella prima configurazione e quando cambia la normativa

---

## A cosa serve

L'imposta di soggiorno va esposta come non soggetta: crei un codice con **Tipo IVA** «04 - NON SOGGETTO», la natura e il riferimento normativo.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Aliquote IVA](../assets/img/configurazione/aliquote-iva.png)

Griglia con **Codice**, **Descrizione**, **Natura**, **% Aliquota**; la scheda si apre in una finestra, con il riquadro **Totali IVA**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione** | Identificazione |
| **Tipo IVA** | 01 - IMPONIBILE, 02 - ESENTE, 03 - NON IMPONIBILE, 04 - NON SOGGETTO, 05 - RITENUTA D'ACCONTO e altri tipi |
| **Natura**, **Reparto Cassa**, **Cod. Aggancio**, **Riferimento Normativo** | Dati per fatture elettroniche e registratore |
| **Aliquota**, **Indeducibile**, **Rit. Acconto**, **Imponibile Rit. Acconto**, **Cassa Profes.** | Percentuali |
| **Codice IVA principale per l'aliquota**, **Omaggi**, **Beni non destinati alla rivendita** | Opzioni dei documenti |
| **Calcolo Enasarco**, **Sui valori dell'anno precedente** | Enasarco |
| **Escludi da Comunicazioni IVA**, **Escludi da Liquid. IVA riga VP2**, **… riga VP3** | Liquidazione e comunicazioni |
| **Totali IVA** | Per periodo (anno, trimestri, mesi): solo lettura, li scrive la [prima nota](../adempimenti/prima-nota.md) |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Secondo i [permessi](permessi.md) |
| **Stampa** | Stampa la tabella |
| **Salva** ++f2++, **Annulla** | Nella finestra |

## Come si fa

### Controllare i totali di un codice

1. Fai doppio clic sul codice.
2. In **Totali IVA** scegli il **Periodo**.
3. Leggi gli importi (beni per rivendita, altri acquisti, indetraibile, ricavi, corrispettivi, ventilato).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun totale da mostrare per questo codice IVA.* | Nessun movimento | — |
| *Il totale d'anno non coincide con la somma dei mesi* | I totali non sono coerenti | Esegui il [ricalcolo dei saldi](ricalcolo-saldi.md) |
| *In archivio esiste già un record con lo stesso codice.* | Codice già usato | Cambia codice |

## Note

Nessuna nota.

## Vedi anche

- [Liquidazione IVA](../adempimenti/liquidazione-iva.md)
- [Voci di addebito](voci-di-addebito.md)
