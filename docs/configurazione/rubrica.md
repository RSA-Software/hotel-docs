---
title: Rubrica
description: "Recapiti di persone e aziende, anche importati da clienti, fornitori e agenti."
percorso: Configurazione ▸ Archivi ▸ Rubrica
pagina: RubricaView.vue
---

# Rubrica

L'agenda dei contatti dell'albergo: idraulico, taxi, fornitori, clienti.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Rubrica
    - **Quando si usa:** quando cerchi un numero o registri un nuovo contatto

---

## A cosa serve

Alle due di notte si rompe l'ascensore: cerchi «ascensore» nella rubrica e trovi il cellulare del tecnico.

## Prima di cominciare

- Almeno una categoria in [Categorie rubrica](categorie-rubrica.md).

## La schermata

![Rubrica](../assets/img/configurazione/rubrica.png)

La griglia con **Codice**, **Descrizione**, **Categoria**, **Indirizzo**, **Città**, **Prov.**, **Telefono**, **Cellulare**, **Email**. La scheda del contatto si apre in una finestra.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Descrizione**, **Categoria** | Obbligatori |
| **Indirizzo**, **Città**, **Prov.**, **CAP**, **Nazione**, **Partita IVA**, **Codice Fiscale** | Anagrafica |
| **Telefono 1-4**, **Cellulare 1-4**, **Fax 1-2** | Ogni numero ha anche una descrizione |
| **Email** | Più indirizzi |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Secondo i [permessi](permessi.md) |
| **Importa** | Copia in rubrica clienti, fornitori e agenti |
| **Stampa** | Stampa la rubrica |
| **Salva** ++f2++, **Annulla** | Nella finestra del contatto |

## Come si fa

### Importare i contatti

1. Premi **Importa**.
2. Alla domanda *Vuoi importare i dati della rubrica dai Clienti, Fornitori e Agenti?* premi **Importa**.
3. Compare *Importazione completata* (o *Rubrica già aggiornata*) con il conteggio dei contatti inseriti e aggiornati e di quelli saltati perché senza descrizione.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare la categoria.* | Contatto senza categoria | Sceglila |
| *I dati sono stati correttamente salvati!* | Salvataggio riuscito | Nessuna azione |
| *Vuoi eliminare il record selezionato? L'operazione non si può annullare.* | Conferma di **Elimina** | **Elimina** o **Annulla** |

## Note

Senza **Codice** o **Descrizione** il salvataggio non avviene e il cursore va sul campo mancante.

## Vedi anche

- [Categorie rubrica](categorie-rubrica.md)
