---
title: Ospiti
description: "L'anagrafica degli ospiti: dati, documento per la schedina, preferenze e storico dei soggiorni."
percorso: Configurazione ▸ Archivi ▸ Ospiti
pagina: OspitiView.vue
---

# Ospiti

L'archivio di tutte le persone che soggiornano. Dalla scheda di un ospite completi i dati che servono alla questura e all'ISTAT e vedi i suoi soggiorni.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Ospiti
    - **Quando si usa:** quando registri un ospite nuovo, correggi un'anagrafica o vuoi sapere cosa ha fatto un cliente nei soggiorni passati

---

## A cosa serve

Un ospite abituale telefona: cerchi il cognome, apri la scheda, nella sezione **Soggiorni** vedi in quale camera stava e con quale trattamento, poi premi **Prenota**.

## Prima di cominciare

- Per le tendine della scheda servono le voci di [Tabelle](tabelle.md) (documenti, professioni, motivi di viaggio, mezzi di trasporto), [Nazionalità](nazionalita.md), [Comuni](comuni.md) e [Categorie economiche](categorie-economiche.md).

## La schermata

![Ospiti](../assets/img/configurazione/ospiti.png)

**Elenco.** In alto i comandi **Aggiorna**, **Nuovo** e **Modifica** e la casella di ricerca; sotto, la tabella con le colonne **Codice**, **Cognome**, **Nome**, **Nato il**, **Residenza**, **Nazione**, **Telefono**, **Abituale**; in basso il conteggio degli ospiti trovati. Se gli ospiti trovati sono troppi compare *Primi &lt;n&gt; di &lt;totale&gt; ospiti: restringi la ricerca*.

**Scheda.** In alto il titolo (**Nuovo ospite** o **Ospite &lt;codice&gt;**), l'indicazione **Nuovo** o **Abituale**, chi ha modificato la scheda per ultimo e i comandi; a destra l'elenco delle sezioni: **Generale**, **ISTAT, fisco e preferenze**, **Soggiorni**, **Commento**.

![Scheda dell'ospite](../assets/img/configurazione/ospiti-scheda.png)

## Campi e indicatori

I campi con l'asterisco sono quelli richiesti per la schedina; per salvare basta il cognome.

| Elemento | Descrizione |
|---|---|
| **Codice**, **Codice storico** | Il codice è assegnato dal programma |
| **Cognome**, **Nome**, **Sesso**, **Nato il**, **Nato a**, **Stato di nascita** | Dati anagrafici |
| **Abituale** | **Sì** o **No** |
| **Telefono**, **Cellulare**, **Email**, **Fax** | Contatti |
| **Consenso all'uso a fini commerciali** | Spunta solo se l'ospite ha dato il consenso |
| **Indirizzo**, **Residente a**, **Prov.**, **CAP**, **Stato di residenza** | Residenza; scegliendo il comune si compila la provincia |
| **Documento**, **Numero**, **Rilasciato il**, **Rilasciato da**, **Stato di rilascio** | Il documento per la schedina. Sotto, il programma scrive *Per la schedina manca: &lt;elenco&gt;* oppure *Dati completi per la schedina di Alloggiati Web* |
| **Cittadinanza**, **Tipo cliente**, **Professione**, **Motivo del viaggio**, **Arriva con**, **Riparte con** | Dati per ISTAT e statistiche |
| **Codice fiscale**, **Partita IVA** | Dati fiscali e fatturazione |
| Sezione **Soggiorni** | Riquadri **Camera preferita**, **Trattamento**, **Quando viene**, **Con chi**; l'eventuale **Prossimo soggiorno** con **Apri prenotazione**; l'elenco con **Arrivo**, **Dal**, **Al**, **Notti**, **Camera**, **Tratt.**, **Agenzia**, **Persone**, **Speso**, **Note**; a destra i totali **Soggiorni**, **Notti**, **Speso in tutto**, **Ultimo soggiorno**, **Arriva** |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge l'elenco |
| **Nuovo** | Apre una scheda vuota |
| **Modifica** | Apre l'ospite selezionato (anche con il doppio clic sulla riga) |
| **Salva** ++f2++ | Salva la scheda |
| **Elenco** | Torna all'elenco |
| **Prenota** | Apre una nuova prenotazione per questo ospite (non disponibile su una scheda nuova) |
| **Altri** ++f7++ ▸ **Cerca omonimi** | Dice se in archivio ci sono altri ospiti con lo stesso nome |
| **Altri** ▸ **Esporta i dati dell'ospite** | Scarica un file con i dati dell'ospite, per le richieste di accesso o portabilità dei dati personali |
| **Altri** ▸ **Elimina l'ospite** | Cancella la scheda, se non è usata |
| **Etichetta indirizzo** (Stampe) | Stampa l'etichetta con l'indirizzo |

## Come si fa

### Inserire un ospite

1. Nell'elenco premi **Nuovo**.
2. Compila **Cognome** e gli altri dati nella sezione **Generale**.
3. Completa il riquadro del documento finché compare *Dati completi per la schedina di Alloggiati Web*.
4. Premi **Salva**.
5. Se esistono già ospiti con lo stesso nome, il programma chiede *Inserire comunque il nuovo ospite?*: controlla e premi **Inserisci** solo se è un'altra persona. Compare *Ospite &lt;codice&gt; salvato*.

### Rivedere i soggiorni

1. Cerca il cognome e fai doppio clic sull'ospite.
2. Apri la sezione **Soggiorni**.
3. Fai doppio clic su un soggiorno per aprire la [scheda dell'arrivo](../front-office/arrivo.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il cognome dell'ospite.* | Salvataggio senza cognome | Scrivi il cognome |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | Il testo scritto non corrisponde a niente in archivio. Non è stato salvato niente | Scegli con ++f4++, o svuota il campo |
| *Scrivi prima il cognome dell'ospite.* | **Cerca omonimi** senza cognome | Scrivi il cognome |
| *Un omonimo in archivio: codice &lt;n&gt;* / *&lt;n&gt; omonimi in archivio: codice &lt;elenco&gt;* / *Nessun omonimo in archivio* | Esito di **Cerca omonimi** | Controlla le schede indicate |
| *In archivio ci sono già ospiti di nome &lt;nome&gt;* | Un ospite nuovo ha lo stesso nome di uno esistente | Conferma con **Inserisci** oppure usa la scheda esistente |
| *Il codice &lt;n&gt; indicato per &lt;cosa&gt; non esiste in archivio* | Una voce scelta non esiste più | Sceglila di nuovo |
| *L'ospite &lt;codice&gt; è stato modificato da &lt;utente&gt; dopo che l'hai aperto: ricaricalo* | Un'altra postazione ha salvato nel frattempo | Riapri la scheda e ripeti la modifica |
| *L'ospite &lt;codice&gt; non esiste più* | È stato cancellato nel frattempo | Torna all'elenco |
| *L'ospite &lt;nome&gt; non si può eliminare: compare in &lt;elenco&gt;* | Ha prenotazioni, arrivi, soggiorni, documenti fiscali o schedine | Non si cancella |
| *Salva prima l'ospite* | Comando usato su una scheda non ancora salvata | Salva |
| *Ospite non trovato.* | Il codice richiesto non esiste | Torna all'elenco |

## Note

La ricerca dell'elenco lavora su cognome e nome. L'eliminazione chiede conferma (*Eliminare l'ospite?*) e non si può annullare.

## Vedi anche

- [Scheda dell'arrivo](../front-office/arrivo.md)
- [Scheda della prenotazione](../front-office/prenotazione.md)
- [Questura e ISTAT](../adempimenti/questura-e-istat.md)
- [Tabelle](tabelle.md)
