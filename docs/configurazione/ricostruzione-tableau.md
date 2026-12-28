---
title: Ricostruzione tableau
description: "Confronta il tableau con prenotazioni, arrivi e chiusure e rimette a posto le notti che non tornano."
percorso: Configurazione ▸ Utility ▸ Ricostruzione tableau
pagina: RicostruzioneTableau.vue
---

# Ricostruzione tableau

Controlla che il tableau corrisponda ai movimenti e, se serve, lo riscrive.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Utility ▸ Ricostruzione tableau
    - **Quando si usa:** quando sul tableau vedi camere occupate o libere che non ti risultano

---

## A cosa serve

Una camera appare prenotata ma la prenotazione non c'è: premi **Verifica**, controlli l'elenco delle differenze e poi ricostruisci. Il confronto parte dal 1° gennaio dell'esercizio e considera prenotazioni, arrivi, camping e chiusure.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Ricostruzione tableau](../assets/img/configurazione/ricostruzione-tableau.png)

All'apertura il confronto parte da solo, senza scrivere nulla. Vedi il riepilogo, la frase di esito, l'elenco **Cosa non torna** e il pulsante **Ricostruisci il tableau**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Movimenti letti** | Con il numero di notti di camere e senza camera |
| **Notti di camere**, **Notti senza camera**, **Notti di allotment** | Differenze da correggere |
| **Due sulla stessa camera** | Sovrapposizioni: vanno risolte a mano, spostando un movimento |
| **Tipologia diversa** | Movimenti con una tipologia diversa da quella della camera |
| Colonne dell'elenco | **Che cosa**, **Camera**, **Notte**, **Nel tableau**, **Dai movimenti** |
| **Metti sui movimenti la tipologia della loro camera** | Corregge anche le tipologie |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Verifica** | Ripete il confronto senza scrivere |
| **Excel** | Esporta l'elenco delle differenze |
| **Ricostruisci il tableau** | Riscrive le notti che non tornano (attivo solo se c'è qualcosa da fare) |

## Come si fa

### Ricostruire il tableau

1. Apri la schermata e leggi le differenze.
2. Fai doppio clic su una riga per aprire la prenotazione o l'arrivo, se vuoi controllare.
3. Spunta **Metti sui movimenti la tipologia della loro camera** se vuoi allineare anche le tipologie.
4. Premi **Ricostruisci il tableau** e conferma con **Ricostruisci**: compare *Tableau ricostruito* e il confronto si ripete.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *&lt;n&gt; notti del tableau non tornano con i movimenti.* | Differenze trovate | Ricostruisci |
| *Il tableau torna con i movimenti.* | Nessuna differenza | — |
| *Tutto torna.* | Elenco vuoto dopo il controllo | — |
| *Premi Verifica per confrontare.* | Non ancora confrontato | Premi **Verifica** |
| *Niente da ricostruire* | Pulsante spento | — |

## Note

Le notti degli esercizi precedenti non si toccano. Le sovrapposizioni non vengono risolte in automatico.

## Vedi anche

- [Tableau](../front-office/tableau.md)
- [Prenotazioni](../front-office/prenotazioni.md)
- [Arrivi](../front-office/arrivi.md)
