---
title: Stampe
description: "Le stampe del ricevimento: ospiti, partenze, sistemazioni, spostamenti, supplementi, disponibilità e allotment."
percorso: Ricevimento ▸ Stampe
pagina: Stampe.vue
---

# Stampe

Raccoglie le stampe operative del ricevimento. Scegli la stampa, imposti i filtri e ottieni il PDF.

!!! info "In sintesi"

    - **Dove si trova:** Ricevimento ▸ **Stampe**
    - **Quando si usa:** quando serve un elenco su carta che le altre schermate non danno

---

## A cosa serve

La colazione in camera è un supplemento e la cucina vuole sapere a chi portarla domani. Scegli **Analisi supplementi**, indichi il giorno e il supplemento, premi **Mostra** per controllare le camere e poi **Stampa**.

## Prima di cominciare

- *Nessun prerequisito.* Per **Analisi supplementi** e per le stampe degli allotment devono esistere i [supplementi](../configurazione/supplementi.md) e gli [allotment](../configurazione/allotment.md).

## La schermata

![Stampe](../assets/img/front-office/stampe.png)

- **Quale stampa**: l'elenco delle stampe, con la casella *Cerca una stampa…*
- **Filtri**: a destra, diversi per ogni stampa. L'asterisco segna quelli obbligatori.
- **Nota**: in basso, una spiegazione della stampa scelta.

### Le stampe disponibili

| Stampa | Contenuto |
|---|---|
| **Archivio ospiti** | Gli ospiti in archivio, per intervallo di codici o parte del nome |
| **Ospiti arrivati, hotel e villaggio** | Un rigo per ospite con l'arrivo nel periodo; chi ha solo cambiato camera non compare |
| **Ospiti arrivati, camping** | Come sopra, per il camping |
| **Partenze, hotel e villaggio** | Le partenze del periodo |
| **Partenze, camping** | Come sopra, per il camping |
| **Sistemazioni del giorno** | Le camere occupate nella notte, più chi arriva e parte nello stesso giorno |
| **Spostamenti di camera** | Chi ha cambiato camera nel periodo |
| **Analisi supplementi** | Le camere che hanno un certo supplemento in un giorno |
| **Disponibilità camere** | Lo stato di ogni camera per 31 giorni |
| **Verifica disponibilità** | Le camere libere per tipologia, giorno per giorno |
| **Verifica allotment** | Le camere impegnate per tipologia, giorno per giorno |
| **Archivio allotment** | Gli allotment con periodo, agenzia e camere riservate per tipologia |

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Dal**, **Al**, **Giorno** | Il periodo o il giorno della stampa |
| **Nome dell'ospite contiene** | Una parte del nome |
| **Dal codice**, **Al codice**, **Ordinamento** | In **Archivio ospiti**: l'intervallo (all'apertura da 1 a 100) e l'ordine, per codice o per nome |
| **Agenzia**, **Gruppo**, **Mezzo**, **Inserviente** | Limitano le righe; con **Escludi** si toglie la voce scelta invece di tenerla |
| **Schedine** | Nelle partenze: **Tutti**, **Solo con la schedina** o **Solo senza la schedina** |
| **Supplemento** | Obbligatorio in **Analisi supplementi** |
| **Dalla camera**, **Alla camera** | In **Disponibilità camere**; con 0 in **Alla camera** si arriva all'ultima |
| **Tipologia**, **Caratteristica** | In **Disponibilità camere** |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Stampa** | Prepara il PDF con i filtri scelti |
| **Mostra** | *L'elenco a video*: c'è in **Spostamenti di camera** e **Analisi supplementi** |
| **Excel** | Scarica l'elenco mostrato; si usa dopo **Mostra** |

## Come si fa

### Preparare una stampa

1. Clicca la stampa in **Quale stampa**.
2. Compila i filtri con l'asterisco e quelli che ti servono.
3. Premi **Stampa**: si apre il PDF.

### Vedere chi ha cambiato camera

1. Clicca **Spostamenti di camera**.
2. Controlla **Dal** e **Al**, che propongono l'anno intero.
3. Premi **Mostra**: compaiono ospite, camera, date e arrivi collegati.
4. Premi **Excel** per scaricare l'elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca: &lt;campo&gt;* | Un filtro obbligatorio è vuoto | Compilalo |
| *La fine del periodo è prima dell'inizio* | Le date sono invertite | Correggi **Dal** e **Al** |
| *L'ultimo codice è prima del primo* | I codici sono invertiti | Correggi l'intervallo |
| *Scegli il supplemento* | **Analisi supplementi** senza supplemento | Sceglilo dall'elenco |
| *Nessuna camera ha questo supplemento nel giorno scelto* | Non c'è niente da stampare | Controlla giorno e supplemento |
| *Nessuna camera con questi filtri* | I filtri di **Disponibilità camere** escludono tutto | Allarga l'intervallo o togli un filtro |
| *Manca il modello di stampa* | Sul server manca il modello del PDF | Avvisa l'assistenza indicando il nome del modello |

## Note

- Le stampe riportano il numero che leggi a video: *12B* per una camera, *P 2* per una piazzola, *B 101* per un bungalow. Gli elenchi in ordine di camera seguono i numeri: 2, 2B, 10, A2, A10.
- Con migliaia di ospiti la stampa intera dell'archivio è lunga: conviene un intervallo di codici o una parte del nome.
- **Verifica disponibilità** e **Verifica allotment** stampano settimane intere, da sabato a venerdì, e solo le prime 16 tipologie.
- **Mostra** in **Spostamenti di camera** elenca solo gli spostamenti dell'esercizio aperto; la stampa comprende quelli con l'arrivo nel periodo.

## Vedi anche

- [Arrivi e partenze](arrivi-e-partenze.md)
- [Disponibilità](disponibilita.md)
- [Situazione ristorante](situazione-ristorante.md)
- [Allotment](../configurazione/allotment.md)
