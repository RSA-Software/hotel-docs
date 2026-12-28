---
title: Stagionalità
description: "I periodi dell'anno (bassa, media, alta stagione) usati dal listino prezzi di prima."
percorso: Configurazione ▸ Listini ▸ Stagionalità
pagina: Stagionalita.vue
---

# Stagionalità

Divide l'anno in periodi: a ogni periodo corrisponde un prezzo del [Listino prezzi](listino-prezzi.md).

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Stagionalità**
    - **Quando si usa:** per i prezzi degli anni fino al 2026

---

## A cosa serve

È una schermata **di prima**, come il Listino prezzi: dal 2027 le date dei periodi si scrivono direttamente in
[Listini nuovi](listini-nuovi.md).

Una stagionalità è un elenco di periodi (*A*, *B*, *C*…) e di ognuno si indica solo **quando finisce**: il
successivo comincia il giorno dopo. Se *A* finisce l'11 giugno e *B* il 9 luglio, *B* va dal 12 giugno al 9
luglio. Il primo periodo comincia un anno prima, il giorno dopo la fine dell'ultimo.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Stagionalità](../assets/img/configurazione/stagionalita.png)

- **In alto** la stagionalità aperta, quella con cui la confronti e una barra colorata per ciascuna. Trascina il confine fra due periodi per spostare la data.
- **In basso** la tabella dei periodi, con le differenze rispetto alla stagionalità di confronto.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Stagionalità** | Quella che modifichi. Per una nuova, il codice (4 caratteri) |
| **Descrizione** | Fino a 30 caratteri |
| **Confrontata con** | Un'altra stagionalità, di solito quella dell'anno prima, o *Nessun confronto* |
| *usata da &lt;n&gt; listini* | I listini che hanno prezzi su questa stagionalità; *nessun listino* se non ce ne sono |
| **Nome** | Il nome del periodo, di solito una lettera |
| **Finisce il** | L'ultimo giorno del periodo, con il giorno della settimana |
| **Dal → al**, **Notti** | Calcolati dalle date di fine |
| **Rispetto a &lt;stagionalità&gt;** | *stessa data*, oppure quanti giorni prima o dopo |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva la stagionalità |
| **Nuovo anno** | Crea la stagionalità dell'anno dopo partendo da questa, con i prezzi dei listini |
| **Nuova** | Crea una stagionalità vuota |
| **Elimina** | Cancella la stagionalità e i suoi prezzi |
| **Aggiungi un periodo** | Aggiunge un periodo in fondo, 30 giorni dopo l'ultimo. Al massimo 14 |
| X sull'ultima riga | *Togli l'ultimo periodo* |

## Come si fa

### Spostare la fine di un periodo

1. Scegli la **Stagionalità**.
2. Cambia la data in **Finisce il**, oppure trascina il confine nella barra. Il periodo dopo si adegua da solo.
3. Premi **Salva**. Compare *Stagionalità &lt;codice&gt; salvata*.

### Creare la stagionalità dell'anno dopo

1. Apri quella di partenza e premi **Nuovo anno**.
2. Controlla **Codice** e **Descrizione**.
3. In *Come sposto le date?* scegli **Stesso giorno della settimana** (i cambi restano di sabato o di domenica) o **Stessa data**.
4. Ritocca le date trascinando i confini.
5. In *E i prezzi?* scegli **Copia anche i listini** o **Solo le date**.
6. Premi **Crea &lt;codice&gt;**. Si apre la stagionalità nuova, confrontata con quella di partenza.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessuna stagionalità in archivio: creane una nuova.* | Archivio vuoto | Premi **Nuova** |
| *Manca il codice* / *Manca la descrizione* / *Serve almeno un periodo* | Dati incompleti | Completa |
| *Manca il nome del &lt;n&gt;° periodo* / *Manca la data di fine del periodo &lt;nome&gt;* | Riga incompleta | Completa la riga |
| *Il periodo &lt;nome&gt; deve finire dopo il periodo &lt;nome&gt;* | Date non in ordine | Correggi le date |
| *La stagionalità &lt;codice&gt; esiste già* | Codice già usato | Scegli un altro codice |
| *Niente da salvare* | Non hai cambiato nulla | Niente |
| *Scegli prima la stagionalità di partenza* | **Nuovo anno** da una stagionalità non salvata | Salvala prima |
| *Ci sono modifiche non salvate* / *Le modifiche a &lt;stagionalità&gt; andranno perse.* | Stai cambiando stagionalità o chiudendo la linguetta | **Lascia** per perderle |
| *Togliere il periodo &lt;nome&gt;?* | Ci sono listini con prezzi su quel periodo: non si vedranno più | **Togli** solo se sei sicuro |
| *Eliminare &lt;descrizione&gt;?* | Conferma: la stagionalità *non si potrà recuperare* | **Elimina** solo se sei sicuro |
| *&lt;descrizione&gt; è usata da prenotazioni, arrivi o soggiorni: non si può eliminare* | È già stata usata | Lasciala in archivio |

## Note

- I prezzi del listino restano legati al periodo, non alle date: se sposti la fine del periodo *C*, i suoi prezzi
  valgono per le nuove date.
- Eliminando una stagionalità si cancellano anche i suoi prezzi in tutti i listini.
- Si può togliere solo l'ultimo periodo.

## Vedi anche

- [Listini nuovi](listini-nuovi.md)
- [Listino prezzi](listino-prezzi.md)
