---
title: Invio massivo fatture elettroniche
description: "Trasmettere in una volta sola più fatture elettroniche al Sistema di Interscambio."
percorso: Doc. Fiscali ▸ Invio massivo fatture elettroniche
pagina: InvioMassivoFattureView.vue
---

# Invio massivo fatture elettroniche

Trasmette al Sistema di Interscambio (SdI) tutte le fatture che spunti, una dopo l'altra.

!!! info "In sintesi"
    - **Dove si trova:** Doc. Fiscali ▸ Invio massivo fatture elettroniche.
    - **Quando si usa:** a fine giornata o a fine settimana, per inviare insieme le fatture emesse.

---

## A cosa serve

Per esempio, il lunedì spunti le fatture del fine settimana e premi **Invia allo SdI**: il programma le controlla, le trasmette e si ferma solo se una ha bisogno di una tua decisione.

## Prima di cominciare

- La [ditta](../configurazione/ditte.md) deve avere partita IVA e codice di abilitazione all'invio delle fatture elettroniche.
- Serve credito per l'invio: si legge nel [Cruscotto fatture elettroniche](cruscotto-fatture.md).
- Le fatture devono essere stampate o contabilizzate.
- Il cliente deve avere codice destinatario, codice IPA o PEC.

## La schermata

![Invio massivo fatture elettroniche](../assets/img/adempimenti/invio-massivo-fatture.png)

In alto comandi, periodo, registro e stato; al centro le fatture; in fondo la legenda dei colori, quante sono quelle selezionate e il loro totale. Durante l'invio in fondo compare l'avanzamento, con completate, saltate ed errori.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Visualizza anche quelle inviate** | Mostra anche le fatture già trasmesse. |
| **Esito** | Da trasmettere, file generato, trasmessa, oppure cliente senza recapito elettronico. Passa il mouse sull'icona per leggerlo. |
| **Termini** | Verde: nei termini, o inviata in tempo. Giallo: mancano 3 giorni o meno. Rosso: termine superato, o inviata in ritardo. Azzurro: trasmessa, in attesa dell'esito. |
| Riga blu | File generato, non trasmesso. |
| Riga rossa | Trasmessa. |
| Riga rossa in corsivo | Cliente senza destinatario elettronico. |
| Sfondo rosa | Nota di credito: nel totale si sottrae. |

Il termine è di 12 giorni dalla data del documento; per una fattura scartata, 5 giorni dallo scarto.

## Pulsanti e comandi

Se lo spazio non basta, parte dei comandi sta nel menu **⋮**.

| Comando | Effetto |
|---|---|
| **Invia allo SdI** | Trasmette le fatture selezionate. |
| **Esporta XML** | Genera e scarica i file delle fatture selezionate, senza inviarli. |
| **Seleziona Tutte** / **Deseleziona Tutte** | Spunta tutte le fatture dell'elenco / toglie la selezione. |
| **Modifica Documento** | Apre la fattura scelta. |
| **Modifica Cliente** | Apre il cliente, per esempio per indicare codice destinatario o PEC. |
| **Email** | Manda al cliente il PDF della fattura scelta. |
| **Dashboard Fat. El.** | Apre il sito di verifica delle fatture elettroniche. |

## Come si fa

### Inviare le fatture

1. Scegli il periodo e, se serve, il registro.
2. Spunta le fatture da inviare, o premi **Seleziona Tutte**.
3. Premi **Invia allo SdI**. L'invio parte subito, senza altre conferme.
4. Se compare una domanda, scegli come continuare: riguarda solo la fattura indicata.
5. Alla fine l'elenco si aggiorna: le fatture trasmesse sono rosse.

!!! warning "L'invio non si annulla"
    Una fattura trasmessa non si può ritirare: per correggerla serve una nota di credito. Controlla la selezione prima di premere **Invia allo SdI**.

### Sistemare un cliente senza destinatario

1. Spunta la fattura in corsivo rosso.
2. Premi **Modifica Cliente** e indica codice destinatario o PEC.
3. Salva, torna qui e invia la fattura.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Codice abilitazione per l'invio e il controllo esiti delle Fatture PA non impostato.* | La ditta non è abilitata all'invio. | Contatta la R.S.A. |
| *È necessario selezionare almeno una riga!* | Nessuna fattura spuntata. | Spunta le fatture. |
| *La fattura è già stata inviata e l'esito non è ancora arrivato: un nuovo invio sarà quasi certamente scartato come duplicato.* | Fattura già trasmessa. | **Salta** e attendi l'esito. |
| *La fattura risulta già consegnata: un nuovo invio sarà scartato come duplicato. Per correggerla emetti una nota di credito.* | Fattura già arrivata al cliente. | **Salta**. |
| *Bisogna stampare il documento &lt;numero&gt; prima di procedere all'invio!* | Fattura solo salvata. | Stampala, poi riprova. |
| *Il documento &lt;numero&gt; risulta annullato e non può essere inviato!* | Fattura annullata. | Toglila dalla selezione. |
| *Vuoi continuare con gli altri documenti?* | Un documento è stato fermato. | **Continua** passa al successivo; **Annulla** ferma tutto. |
| *È stato riscontrato 1 errore:* / *Sono stati riscontrati &lt;numero&gt; errori:* | I dati della fattura non superano i controlli. | **Salta** e correggi. **Forza Invio** trasmette lo stesso, con il rischio di uno scarto. **Abbandona** chiede se proseguire con le altre. |
| *Errori di Comunicazione Fattura n. &lt;numero&gt;* | Il collegamento non è riuscito o il credito è finito. | Leggi il dettaglio e riprova. |
| *Registro Fatture PA non impostato sulla Ditta!* e avvisi simili | Fattura a un ente pubblico con registro, causale o sezione da controllare. | Completa la [ditta](../configurazione/ditte.md) o conferma. |

## Note

Per sapere se le fatture sono state consegnate usa il [Cruscotto fatture elettroniche](cruscotto-fatture.md).

## Vedi anche

- [Fatture](fatture.md)
- [Cruscotto fatture elettroniche](cruscotto-fatture.md)
- [Fatture elettroniche attive](fatture-attive.md)
