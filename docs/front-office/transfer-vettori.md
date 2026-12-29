---
title: Riepilogo vettori
description: "Quanto chiedono taxi e NCC per le corse di un periodo, quanto hanno pagato i clienti e quanto resta."
percorso: Transfer ▸ Riepilogo vettori
pagina: transfer/Vettori.vue
---

# Riepilogo vettori

Le corse fatte da taxi e NCC in un periodo, con il costo, il ricavo e il margine. Serve a controllare le loro fatture.

!!! info "In sintesi"

    - **Dove si trova:** Transfer ▸ **Riepilogo vettori**
    - **Quando si usa:** a fine mese, quando arriva la fattura del vettore

---

## A cosa serve

L'NCC ti fattura venti corse. Metti il mese, scegli il suo nome e confronti riga per riga.

## Prima di cominciare

- Serve il permesso *COSTI E MARGINI DEI TRANSFER* in [Permessi](../configurazione/permessi.md): senza, la voce non compare nel menu.

## La schermata

![Riepilogo vettori](../assets/img/front-office/transfer-vettori.png)

A sinistra il periodo, il vettore e i totali; a destra le corse. Il margine negativo è in rosso.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Dal**, **Al** | Il periodo |
| **Vettore** | Uno solo, o *Tutti* |
| **Costo** | Quanto chiede il vettore, dal suo listino o scritto a mano nella corsa |
| **Ricavo** | Quanto pagano i clienti della corsa |
| **Margine** | Il ricavo meno il costo |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa il riepilogo** | Il PDF delle corse mostrate |
| **Excel** | Le stesse corse in un foglio di calcolo |
| **Aggiorna** | Rilegge le corse |

## Come si fa

### Controllare la fattura di un vettore

1. Scrivi **Dal** e **Al**.
2. Scegli il **Vettore**.
3. Confronta le corse e il totale con la sua fattura.
4. Se un costo manca, apri la corsa in [Corse del giorno](transfer-corse.md) e scrivilo in **Costo a mano €**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non hai il permesso di vedere i costi dei vettori. Chiedilo a chi amministra il programma.* | Manca *COSTI E MARGINI DEI TRANSFER* | Chiedilo a chi gestisce i permessi |

## Note

- Un costo che manca non vale zero: la corsa si vede e il programma ti dice che il totale non è completo.
- Il riepilogo non registra niente in contabilità.

## Vedi anche

- [Corse del giorno](transfer-corse.md)
- [Transfer: luoghi, mezzi e autisti](../configurazione/transfer.md)
