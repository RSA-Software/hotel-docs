---
title: Listino prezzi
description: "Il listino di prima, con i prezzi per persona, periodo e letto: serve per gli anni fino al 2026."
percorso: Configurazione ▸ Listini ▸ Listino prezzi
pagina: ListinoPrezzi.vue
---

# Listino prezzi

I prezzi a persona per notte come li teneva HotWin: per ogni listino, stagionalità, camera e trattamento.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Listino prezzi**
    - **Quando si usa:** per consultare o correggere i prezzi degli anni fino al 2026

---

## A cosa serve

È la schermata **di prima**. Dal 2027 i prezzi si scrivono in [Listini nuovi](listini-nuovi.md), dove bastano
i prezzi di una camera e le differenze delle altre. Qui, invece, ogni combinazione di camera e trattamento ha i
suoi prezzi, periodo per periodo e letto per letto.

Ti serve, per esempio, per rivedere quanto costava la matrimoniale in mezza pensione nell'agosto scorso, o per
correggere un prezzo della stagione in corso.

## Prima di cominciare

- I periodi dell'anno si definiscono in [Stagionalità](stagionalita.md).
- Servono almeno una tipologia in [Camere e tipologie](camere-e-tipologie.md) e un trattamento in [Trattamenti](trattamenti.md).

## La schermata

![Listino prezzi](../assets/img/configurazione/listino-prezzi.png)

- **In alto** le quattro scelte: **Listino**, **Stagionalità**, **Camera**, **Trattamento**.
- **Al centro** il periodo scelto, con date, numero di notti e i prezzi a persona per notte.
- **Chi dorme in ogni letto**: il prezzo di ciascun letto, meno il suo sconto.
- **Durante l'anno**: una barra per periodo con il prezzo dell'adulto. Clicca una barra per vedere quel periodo.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Listino** | Il listino (per esempio *Ufficiale*, *Agenzie*) |
| **Stagionalità** | L'anno, con i suoi periodi |
| **Camera** | La tipologia, con i posti |
| **Trattamento** | Solo pernottamento, mezza pensione… |
| **Adulti**, **Ragazzi**, **Bambini**, **Infant** | Il prezzo a persona per notte. *gratis* se è zero |
| Sconto % dei letti | Quanto si toglie a chi dorme in quel letto, per età. *prezzo pieno* se non c'è sconto |

I prezzi valgono per il periodo scelto e per i letti che hanno lo stesso prezzo del I; gli sconti per tutti i periodi.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva tutte le combinazioni cambiate. Fra parentesi quante sono |
| **Imposta i prezzi** | Procedura guidata: prezzo adulto, ragazzi e bambini, letti aggiunti |
| **Nuovo listino** | Crea un listino vuoto o copiato da un altro |
| **Aumenta %** | Aumenta o ribassa tutto il listino in percentuale |
| **Copia listino** (++f7++) | Copia i prezzi su un altro listino o un'altra stagionalità |
| **Stagionalità** | Apre la [Stagionalità](stagionalita.md) |
| **Modifica i prezzi** / **Fine modifica** | Apre e chiude le caselle del periodo scelto |

## Come si fa

### Correggere il prezzo di un periodo

1. Scegli **Listino**, **Stagionalità**, **Camera** e **Trattamento**.
2. In **Durante l'anno** clicca il periodo.
3. Premi **Modifica i prezzi** e scrivi i prezzi nuovi.
4. Premi **Salva**. Compare *Listino salvato: &lt;n&gt; combinazioni*.

### Usare la procedura guidata

1. Premi **Imposta i prezzi**.
2. Scegli camera e trattamento.
3. Scrivi il prezzo dell'adulto per ogni periodo.
4. Per ragazzi e bambini scegli **Una parte dell'adulto**, **Non paga** o **Come ora**.
5. Per i letti aggiunti scegli **Come il I letto** o **Prezzo proprio**, con l'eventuale sconto.
6. Nel riepilogo puoi usare gli stessi prezzi anche per altre camere, con una variazione in percentuale.
7. Premi **Salva i prezzi**: i prezzi sono registrati subito.

### Aumentare tutto il listino

1. Premi **Aumenta %**.
2. Scrivi la percentuale (proposta 5; negativa per ribassare).
3. Premi **Applica**. I prezzi di tutte le tipologie e di tutti i trattamenti cambiano, arrotondati a 0,50 €.
4. Premi **Salva** per renderli definitivi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Per i prezzi servono un listino, una stagionalità con i suoi periodi, una camera e un trattamento.* | Manca uno degli archivi | Crea quello che manca |
| *Niente da salvare* | Non hai cambiato nulla | Niente |
| *Il listino &lt;codice&gt; esiste già* | Codice già usato | Scegli un altro codice |
| *Listino &lt;codice&gt; creato: salva per renderlo definitivo* | Listino copiato, non ancora registrato | Premi **Salva** |
| *Non ci sono altri listini o stagionalità su cui copiare* | C'è una sola combinazione | Crea prima il listino o la stagionalità |
| *Le due stagionalità hanno periodi diversi: copia fra listini della stessa stagionalità* | I periodi non corrispondono | Scegli una destinazione con gli stessi periodi |
| *Ci sono modifiche non salvate* / *I prezzi cambiati andranno persi.* | Stai chiudendo la schermata prima di salvare | **Lascia** per perderli, altrimenti **Indietro** e salva |
| *Prezzi copiati su &lt;destinazione&gt;: salva per renderli definitivi* | Copia fatta, non ancora registrata | Premi **Salva** |

## Note

- Con **Copia listino** i prezzi della destinazione vengono sostituiti.
- **Aumenta %** cambia i prezzi di tutte le età, infant compresi.
- Le modifiche restano in sospeso mentre cambi listino, camera o periodo. Se chiudi la linguetta o il browser prima di
  salvare, il programma ti avvisa.
- Un **Nuovo listino** nasce per la stagionalità scelta; le altre si riempiono con **Copia listino**.

## Vedi anche

- [Listini nuovi](listini-nuovi.md)
- [Stagionalità](stagionalita.md)
- [Trattamenti](trattamenti.md)
