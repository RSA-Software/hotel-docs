---
title: Stampa piano dei conti
description: "Stampa la struttura del piano dei conti, con o senza clienti e fornitori."
percorso: Contabilità ▸ Stampa piano dei conti
pagina: StampaPianoConti.vue
---

# Stampa piano dei conti

Stampa l'elenco dei mastri, dei conti e dei sottoconti.

!!! info "In sintesi"
    - **Dove si trova:** pagina [Contabilità](contabilita.md), riquadro **Piano dei conti** ▸ **Stampa piano dei conti**.
    - **Quando si usa:** per avere una copia del piano dei conti, per esempio da dare al consulente.

---

## A cosa serve

Scegli quanto dettaglio stampare: solo la struttura principale oppure tutto, compresi clienti e fornitori. In fondo alla schermata una frase dice cosa uscirà.

## Prima di cominciare

- Il mastro clienti e il mastro fornitori impostati sulla [ditta](../configurazione/ditte.md).

## La schermata

![Stampa piano dei conti](../assets/img/adempimenti/stampa-piano-dei-conti.png)

Il riquadro **Contenuto della stampa** con tre caselle e il comando **Stampa**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Solo Mastri** | Non stampa conti e sottoconti (in partenza spento). |
| **Includi Clienti** | Aggiunge i clienti sotto il loro mastro (in partenza acceso). |
| **Includi Fornitori** | Aggiunge i fornitori sotto il loro mastro (in partenza acceso). |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Apre la stampa. |

## Come si fa

### Stampare il piano dei conti

1. Spunta le caselle che ti servono.
2. Leggi la frase *Verranno stampati: &lt;elenco&gt;.*
3. Premi **Stampa**: si apre il PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Mastro clienti non impostato nei parametri della ditta* | Manca l'impostazione. | Completa i dati della ditta. |
| *Mastro fornitori non impostato nei parametri della ditta* | Manca l'impostazione. | Completa i dati della ditta. |

## Note

Per stampare solo i mastri togli anche le spunte di clienti e fornitori.

## Vedi anche

- [Mastri, conti e sottoconti](piano-dei-conti.md)
