---
title: Permessi
description: "Cosa può fare ogni gruppo in ogni schermata."
percorso: Configurazione ▸ Utenti ▸ Permessi
pagina: PermessiView.vue
---

# Permessi

Decidi, gruppo per gruppo, chi può vedere, inserire, modificare o eliminare in ogni schermata.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Utenti ▸ Permessi
    - **Quando si usa:** dopo aver creato i gruppi e quando cambiano le mansioni

---

## A cosa serve

Il ricevimento può consultare le aliquote IVA ma non modificarle: per quel gruppo accendi **Vista** e lascia spente le altre colonne.

## Prima di cominciare

- Almeno un gruppo in [Gruppi utenti](gruppi-utenti.md).
- Per cambiare i permessi devi essere amministratore, o avere la **Modifica** su *GRUPPI UTENTE E PERMESSI*: vedi le Note.

## La schermata

![Permessi](../assets/img/configurazione/permessi.png)

In alto **Gruppo Utenti** e **Cerca** (codice o descrizione della schermata); sotto la tabella delle schermate.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Gruppo Utenti** | Il gruppo di cui stai guardando i permessi |
| **Schermata** | Elenco ad albero con il codice |
| **Tutti** | Accende o spegne tutta la riga |
| **Vista**, **Inserimento**, **Modifica**, **Eliminazione** | Le operazioni permesse |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge l'elenco |
| Casella in testa alla colonna | Accende o spegne la colonna su tutte le schermate elencate |

## Come si fa

### Dare i permessi a un gruppo

1. Scegli il gruppo in **Gruppo Utenti**.
2. Cerca la schermata.
3. Spunta le operazioni: ogni spunta si salva subito.
4. Fai rientrare gli utenti del gruppo: i permessi valgono dal loro prossimo accesso.

### Abilitare chi cura camere e tabelle

1. Scegli il gruppo in **Gruppo Utenti**.
2. In **Cerca** scrivi `struttura`.
3. Sulla riga *STRUTTURA DELL'HOTEL* spunta **Modifica**. Basta questa: vale anche per inserire ed eliminare.
4. Fai uscire e rientrare gli utenti del gruppo: in [Camere e tipologie](camere-e-tipologie.md) ritrovano i comandi.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non c'è nessun gruppo utenti: creane uno in Gruppi Utenti.* | Nessun gruppo | Crealo |
| *Scegli un gruppo utenti per vederne i permessi.* | Nessun gruppo scelto | Scegline uno |
| *Nessuna schermata corrisponde alla ricerca.* | Ricerca senza risultati | Cambia testo |
| *Nessuna schermata in archivio.* | Elenco vuoto | Contatta l'assistenza |
| *Non hai il permesso di cambiare i gruppi e i permessi degli utenti. Chiedilo a chi amministra il programma.* | Non sei amministratore e non hai il permesso *GRUPPI UTENTE E PERMESSI* | Rivolgiti a un amministratore |
| *Non puoi dare un permesso che non hai. Chiedilo a chi amministra il programma.* | Stai dando a un gruppo un'operazione che tu non puoi fare | Rivolgiti a un amministratore |

## Note

### Il permesso «Struttura dell'hotel»

!!! warning "Dopo l'aggiornamento abilita chi modifica le camere"

    Il gruppo *AMMINISTRAZIONE* riceve il permesso da solo e gli amministratori non ne hanno bisogno. Tutti gli altri, anche
    chi fino a ieri modificava le camere, vedono la configurazione ma non la cambiano finché non dai al loro gruppo la
    **Modifica** su *STRUTTURA DELL'HOTEL*.

| Serve il permesso per modificare | Resta libero |
|---|---|
| [Camere, tipologie e caratteristiche](camere-e-tipologie.md), creazione in blocco, nome e sigla del villaggio | Mettere una camera fuori servizio o rimetterla in servizio dal [Tableau](../front-office/tableau.md) |
| [Strutture, CIN e accessi ai portali](strutture-e-accessi.md) | Segnare una camera pulita o da pulire |
| [Tabelle](tabelle.md), tranne i **Tipi di listino**, e le casse | [Listini nuovi](listini-nuovi.md), [Listino prezzi](listino-prezzi.md), [Stagionalità](stagionalita.md) e [Listino camping](listino-camping.md) |
| [Tessere dei clienti](listino-piazzole-tessere-stagionali.md) e listino proposto per le piazzole | Prezzi, voci, regole e stagionali del [Listino piazzole](listino-piazzole.md) |
| [Trattamenti](trattamenti.md), [Trattamenti camping](trattamenti-camping.md), [Supplementi](supplementi.md), [Sconti](sconti.md), [Voci di addebito](voci-di-addebito.md), [Convenzioni](convenzioni.md), [Risorse prenotabili](risorse.md) e i loro [prezzi](risorse-tariffe.md) | [Agenzie](agenzie.md), [Ospiti](ospiti.md), [Gruppi](gruppi.md) e [Allotment](allotment.md) |
| Collegamento e abbinamenti in [Portali](../front-office/portali.md) | Prenotazioni, invii e prezzi dei [Portali](../front-office/portali.md) |

Chi non ha il permesso apre queste schermate e legge i dati; in alto trova *Solo lettura: serve il permesso Struttura dell'hotel*.

### Il permesso «Risorse prenotabili»

Riguarda ombrelloni, campi, sale e le altre [risorse](risorse.md). Gli amministratori non ne hanno bisogno.

| Operazione | Che cosa permette |
|---|---|
| **Vista** | Aprire [mappa](../front-office/risorse-mappa.md), [planning](../front-office/risorse-planning.md) ed [elenco](../front-office/risorse-prenotazioni.md) e stampare il foglio del giorno. Basta al bagnino |
| **Inserimento** | Prenotare |
| **Modifica** | Cambiare, spostare e annullare una prenotazione, far pagare gli esterni e mettere fuori servizio una risorsa |

Creare le risorse, disegnare la mappa e scrivere i prezzi dipende invece da *STRUTTURA DELL'HOTEL*.

### I permessi «Transfer» e «Costi e margini dei transfer»

Riguardano le [corse](../front-office/transfer-corse.md) da e per aeroporti, stazioni e porti. Gli amministratori non ne hanno bisogno.

| Operazione su *TRANSFER* | Che cosa permette |
|---|---|
| **Vista** | Vedere le corse e preparare il foglio per chi guida |
| **Inserimento** | Aggiungere una corsa |
| **Modifica** | Cambiarla, assegnarla, annullarla e far pagare gli esterni |

Senza *COSTI E MARGINI DEI TRANSFER* nessuna schermata mostra quanto chiedono taxi e NCC, e il [Riepilogo vettori](../front-office/transfer-vettori.md) non compare.
Luoghi, mezzi e autisti dipendono da *STRUTTURA DELL'HOTEL*.

### Chi può dare i permessi

- L'utente *ADMIN* e chi ha **Abilita Amministrazione Web** nella scheda [utente](utenti.md) possono tutto.
- Gli altri devono avere, su *GRUPPI UTENTE E PERMESSI*, la **Modifica** per cambiare i permessi e i gruppi di un utente, l'**Inserimento** per creare un gruppo, l'**Eliminazione** per toglierlo. Possono dare solo i permessi che hanno loro.
- Per cambiare i dati e la password degli altri utenti serve la **Modifica** su *GESTIONE UTENTI*, e avere tutto quello che ha quell'utente: vedi [Utenti](utenti.md).

### Altre note

Un utente riceve i permessi di tutti i gruppi a cui appartiene. La casella in testa a una colonna agisce su tutte le righe mostrate: controlla la ricerca prima di usarla.

## Vedi anche

- [Gruppi utenti](gruppi-utenti.md)
- [Utenti](utenti.md)
