---
title: Supplementi
description: "Gli importi in più che scegli a mano in una prenotazione o in un arrivo: culla, animale, vista mare."
percorso: Configurazione ▸ Listini ▸ Supplementi
pagina: Tabelle.vue
---

# Supplementi

Gli importi in più da aggiungere a una prenotazione o a un arrivo, a importo fisso o in percentuale.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Listini ▸ **Supplementi**
    - **Quando si usa:** alla prima configurazione, o quando nasce un extra nuovo

---

## A cosa serve

La culla costa 8 € al giorno, il cane 10 € al giorno, il late check-out 30 € una volta sola. Crei ogni supplemento
qui; poi, nella prenotazione o nell'arrivo, ne scegli fino a quattro e l'importo entra nel conto da solo.

Un supplemento che si applica **sempre**, secondo una regola (uso singola, soggiorno corto, pulizia finale), si
scrive invece nelle regole dei [Listini nuovi](listini-nuovi.md).

## Prima di cominciare

- Serve la voce del conto su cui addebitarlo: si crea in [Voci di addebito](voci-di-addebito.md).
- Per modificare serve il permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, la schermata si guarda soltanto.

## La schermata

![Supplementi](../assets/img/configurazione/supplementi.png)

A sinistra l'elenco, con la ricerca per codice o nome; a destra la scheda del supplemento scelto.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Fino a 4 caratteri. Si scrive solo alla creazione |
| **Descrizione** | Fino a 30 caratteri |
| **Voce di addebito** | La riga del conto. Obbligatoria |
| **Si calcola per** | **Persona** o **Alloggio** |
| **Ogni quanti giorni** | `1` = ogni giorno, `7` = ogni settimana, `0` = una volta sola, il giorno dell'arrivo |
| **Importo fisso** | In euro |
| **+ % del prezzo della voce** | Si aggiunge all'importo fisso |
| **+ % del prezzo di listino** | Come sopra, sul prezzo di listino del primo adulto |
| *Quanto paga ciascuno, in % del supplemento* | **Adulti**, **Ragazzi**, **Bambini**, **Infant**. Vale solo **per persona** |
| **Si paga per periodi interi** | 5 notti a periodi di 2 giorni fanno 3 periodi |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Salva tutte le voci modificate |
| **Nuovo supplemento** | Apre una scheda vuota |
| **Duplica** | *Una nuova voce uguale a quella scelta*, senza codice |
| **Elimina** | Cancella il supplemento, se non è usato |
| **Annulla modifiche** | Rilegge le voci come sono salvate |
| **Stampa** | Stampa l'archivio |

## Come si fa

### Creare il supplemento culla

1. Premi **Nuovo supplemento**.
2. Scrivi **Codice** (`CUL`) e **Descrizione** (`CULLA`).
3. Scegli la **Voce di addebito**.
4. In **Si calcola per** scegli **Alloggio**.
5. Lascia **Ogni quanti giorni** a `1` e scrivi `8` in **Importo fisso**.
6. Premi **Salva**. Il supplemento si può scegliere nelle prenotazioni e negli arrivi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indica la voce di addebito del supplemento* | Manca la voce del conto | Sceglila |
| *Manca il codice* / *Manca la descrizione* | Campo vuoto | Compilalo |
| *Il codice &lt;codice&gt; c'è già* | Codice già usato | Scegline un altro |
| *Non si può eliminare &lt;codice&gt;: compare in &lt;n&gt; &lt;documenti&gt;* | Usato da prenotazioni o arrivi | Lascialo in archivio |

## Note

*Con 0 giorni il supplemento si addebita una volta sola, il giorno dell'arrivo.*

## Vedi anche

- [Voci di addebito](voci-di-addebito.md)
- [Sconti](sconti.md)
- [Listini nuovi](listini-nuovi.md)
