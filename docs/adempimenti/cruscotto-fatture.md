---
title: Cruscotto fatture elettroniche
description: "Lo stato delle fatture elettroniche trasmesse, con esiti, file XML e credito."
percorso: Doc. Fiscali ▸ Cruscotto fatture elettroniche
pagina: CruscottoFattureView.vue
---

# Cruscotto fatture elettroniche

Elenca le fatture elettroniche trasmesse e dice che fine hanno fatto.

!!! info "In sintesi"

    - **Dove si trova:** Doc. Fiscali ▸ Cruscotto fatture elettroniche
    - **Quando si usa:** per controllare che le fatture inviate siano state consegnate.

---

## A cosa serve

Ogni settimana scegli lo stato **DA CONTROLLARE** e vedi subito le fatture scartate, rifiutate o non consegnate.

## Prima di cominciare

- La [ditta](../configurazione/ditte.md) deve avere partita IVA e codice di abilitazione all'invio delle fatture elettroniche.
- Serve credito per l'invio.

## La schermata

![Cruscotto fatture elettroniche](../assets/img/adempimenti/cruscotto-fatture.png)

- Comandi e riquadro **Selezione**.
- La griglia **Fatture Trasmesse**.
- Il riquadro **Esiti** della fattura scelta.
- In basso il credito (acquistato, utilizzato, residuo) e il **Totale selezionate**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Data Iniziale**, **Data Finale** | All'apertura: dal primo del mese a oggi. |
| **Tipo Doc.** | TUTTE, FATTURE, AUTOFATTURE, INTEGRAZIONI. |
| **Filtra** | Lo stato: TUTTE, DA CONTROLLARE, INVIATA, NESSUNA RISPOSTA, INVIATA ALLO SDI, CONSEGNATA, SCARTATA DALLO SDI, MANCATA CONSEGNA, ACCETTATA o RIFIUTATA DALLA PA, INVIATA IN CONSERVAZIONE e gli altri stati di trasmissione. |
| **DA CONTROLLARE** | Riunisce scartate, rifiutate dalla PA, mancata consegna e impossibilità di recapito. |
| Colonne | Stato, Numero, Data, Tipo, Intestatario, Totale, Descrizione Stato, Data Stato, Invio DigitHub, P. IVA / Cod. Fisc., Progr. File. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Filtra** | Rilegge l'elenco. |
| **Credito Residuo** | Legge il credito DigitHub. |
| **Sincronizza** | Scarica gli esiti (visibile solo agli utenti autorizzati). |
| **Esporta File** | Scarica il file XML della fattura scelta. |
| **Esporta Selezionati** / **Esporta Tutti** | Scarica più file, in un archivio ZIP. |
| **Portale Fatture** | Apre il portale delle fatture (solo se la ditta è abilitata). |
| **Visualizza Esito** / **Salva Esito** | Apre o salva l'esito scelto. Anche il doppio clic apre il file. |

## Come si fa

### Controllare le fatture con problemi

1. Indica il periodo.
2. In **Filtra** scegli **DA CONTROLLARE**.
3. Clicca una fattura: in basso compaiono gli esiti.
4. Fai doppio clic sull'esito per leggerlo.

### Scaricare i file XML

1. Spunta le fatture.
2. Premi **Esporta Selezionati**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'intervallo di date.* | Periodo mancante. | Indica le date. |
| *Nessuna fattura trasmessa nel periodo indicato.* | Nessun invio nel periodo. | Cambia periodo. |
| *Impossibile contattare l'Authorization Server. Attendere qualche minuto e riprovare.* | Il servizio non risponde. | Riprova. |
| *È necessario acquistare del credito per poter effettuare l'invio delle fatture elettroniche.* | Credito esaurito. | Acquista credito. |
| *Partita Iva Ditta non impostata!* / *Codice Abilitazione Invio Fatture Elettroniche non impostato!* | Dati della ditta incompleti. | Completa la [ditta](../configurazione/ditte.md). |
| *Nessuna fattura selezionata.* / *Nessuna fattura da esportare.* | Selezione vuota. | Spunta le fatture. |
| *La fattura scelta non ha nessun file XML in archivio.* / *Nessuna delle fatture scelte ha un file XML in archivio.* | Manca il file. | Controlla che sia stata inviata. |
| *Non hanno nessun file XML in archivio e non sono stati esportati: &lt;elenco&gt;* | Alcuni file mancano. | Controlla le fatture elencate. |
| *Sincronizzati &lt;n&gt; file su &lt;m&gt;: connessione persa, i rimanenti saranno scaricati alla prossima sincronizzazione.* | Collegamento interrotto. | Ripeti più tardi. |
| *Credito esaurito: le fatture passive non sono state scaricate.* | Credito finito. | Acquista credito. |
| *Nessun esito: il documento non risulta inviato o gli esiti non sono ancora arrivati* | Nessuna risposta. | Riprova dopo una sincronizzazione. |

## Note

Nessuna nota.

## Vedi anche

- [Fatture](fatture.md)
- [Invio massivo fatture elettroniche](invio-massivo-fatture.md)
- [Scheda di un documento](documento.md)
