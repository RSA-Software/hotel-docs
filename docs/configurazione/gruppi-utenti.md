---
title: Gruppi utenti
description: "I gruppi a cui si assegnano i permessi."
percorso: Configurazione ▸ Utenti ▸ Gruppi utenti
pagina: GruppiUtentiView.vue
---

# Gruppi utenti

Raggruppa gli utenti per mansione: i permessi si danno al gruppo, non alla singola persona.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Utenti ▸ Gruppi utenti
    - **Quando si usa:** nella prima configurazione e quando nasce una nuova mansione

---

## A cosa serve

Crei il gruppo «RICEVIMENTO», vi metti le persone alla reception e in [Permessi](permessi.md) decidi cosa possono fare.

## Prima di cominciare

- Gli [utenti](utenti.md) da inserire.
- Essere amministratore, o avere il permesso *GRUPPI UTENTE E PERMESSI*: vedi [Permessi](permessi.md).

## La schermata

![Gruppi utenti](../assets/img/configurazione/gruppi-utenti.png)

Elenco con **Codice**, **Descrizione**, **Utenti**, **Utenti del Gruppo** e ricerca. La scheda si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Assegnato dal programma |
| **Descrizione** | Fino a 30 caratteri, in maiuscolo; obbligatoria |
| **Utenti del Gruppo** | Spunta chi ne fa parte; ha la ricerca *Cerca un utente…* |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna**, **Nuovo**, **Modifica**, **Elimina** | Sull'elenco |
| **Salva** ++f2++, **Elimina**, **Annulla** | Nella finestra |

## Come si fa

### Creare un gruppo

1. Premi **Nuovo**.
2. Scrivi la **Descrizione**.
3. Spunta gli utenti.
4. Premi **Salva**: il gruppo compare nell'elenco.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La descrizione è obbligatoria.* | Descrizione vuota | Scrivila |
| *Esiste già un gruppo "&lt;descrizione&gt;".* | Nome già usato | Cambialo |
| *Il gruppo non esiste più: si rilegge l'elenco.* | Cancellato nel frattempo | Riprova |
| *Non hai il permesso di cambiare i gruppi e i permessi degli utenti. Chiedilo a chi amministra il programma.* | Ti manca il permesso *GRUPPI UTENTE E PERMESSI* | Rivolgiti a un amministratore: vedi [Permessi](permessi.md) |
| *Non puoi dare un permesso che non hai. Chiedilo a chi amministra il programma.* | Il gruppo ha permessi che tu non hai | Rivolgiti a un amministratore |
| *Non puoi modificare i dati di &lt;nome&gt;. Chiedilo a chi amministra il programma.* | Stai cambiando i gruppi di un amministratore | Rivolgiti a un amministratore |
| *Eliminare il gruppo "&lt;descrizione&gt;"? Ne fanno parte &lt;n&gt; utenti, che lo perderanno insieme ai suoi permessi.* | Conferma di eliminazione | **Elimina** o **Annulla** |

## Note

!!! warning

    Eliminando un gruppo, i suoi utenti perdono i permessi che ne derivavano.

I gruppi di un amministratore li cambia solo un amministratore.

Puoi assegnare i gruppi anche dalla scheda dell'[utente](utenti.md).

## Vedi anche

- [Utenti](utenti.md)
- [Permessi](permessi.md)
