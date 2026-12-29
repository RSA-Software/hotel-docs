---
title: Clienti
description: "Elenco, scheda e stampe dei clienti a cui intesti i documenti."
percorso: Configurazione ▸ Archivi ▸ Clienti
pagina: ClientiView.vue
---

# Clienti

L'anagrafica di chi riceve fatture, ricevute ed estratti conto: aziende, agenzie di lavoro, privati.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Clienti
    - **Quando si usa:** prima di intestare una fattura a un cliente nuovo, o per correggere i suoi dati fiscali

---

## A cosa serve

L'azienda che paga il soggiorno del dipendente chiede la fattura: crei il cliente con partita IVA, codice destinatario e pagamento, poi lo richiami dal documento.

## Prima di cominciare

- Per le tabelle collegate: [Pagamenti](pagamenti.md), [Banche](banche.md), [Aliquote IVA](aliquote-iva.md), [Categorie economiche](categorie-economiche.md), [Comuni](comuni.md), [Nazionalità](nazionalita.md).

## La schermata

![Clienti](../assets/img/configurazione/clienti.png)

**Elenco.** La griglia con **Codice**, **Ragione Sociale**, **Indirizzo**, **Città**, **Prov.**, **Telefono**, **Cellulare**, **Email**, **P. IVA**, **Cod. Fiscale**, **Fidelity** (su schermi stretti alcune colonne sono nascoste), la ricerca e il riquadro **Filtri** per **Categoria Economica**.

**Scheda.** Titolo **Cliente: &lt;ragione sociale&gt;** o **Nuovo Cliente**, i comandi in alto e, a destra, il menu (aperto e chiuso con **Mostra menu**) con i gruppi **Anagrafica** (**Generale**, **Impostazioni**, **Note**, **Allegati**), **Indirizzi** (**Destinazioni**), **Persone** (**Titolare/Rappr. Legale**, **Collaboratori**), **Documenti** (**Fatture**, **Ricevute e scontrini**), **Contabilità** (**Totali**, **Scadenze**, **Contabilità**, **Acconti**). Note, allegati, documenti e contabilità compaiono solo su un cliente già salvato.

![Scheda del cliente](../assets/img/configurazione/clienti-scheda.png)

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Non modificabile su un cliente esistente |
| **Rag. Sociale 1 / Cognome**, **Rag. Sociale 2 / Nome** | Nome del cliente; la prima è obbligatoria |
| **Tipo Persona**, **Sesso**, **Data di Nascita**, **Natura Azienda**, **Regime Fiscale** | Anagrafica |
| **P. IVA**, **Codice Fiscale**, **% Sconto**, **List. Vendita**, **List. Trasfer.**, **Livello** | Dati fiscali e di vendita |
| **Ditta Individuale**, **Partita IVA di Gruppo**, **Aggiungi ai preferiti** | Opzioni |
| **Indirizzo**, **Città**, **CAP**, **Prov.**, **ISTAT**, **Naz.** | Sede |
| **Telefono** (fino a 4), **Cellulare**, **Fax**, **Email**, **PEC**, **Sito Web**, **Riferimento**, **Note** | Contatti |
| **Pagamento**, **Banca**, **Categoria Economica**, **Trasportatore**, **Agente**, **Zona**, **Gruppo Azienda**, **Tipo Attività**, **Natura Giuridica**, **Causale Contabile** | Tabelle collegate |
| Sezione **Impostazioni** | Fatturazione elettronica (**Cod. Univoco P.A.**, **Cod. Destinatario**, **Formato**), crediti per l'invio, dati societari, documenti (tipo predefinito, lingua, causale, canale, **Codice IVA**), fido e bollini, spese, provvigioni e le opzioni, fra cui **Raggruppa DDT in Fatturazione Differita**, **Addebita Bolli**, **Addebita Spese** |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Barra dell'elenco; compaiono secondo i [permessi](permessi.md) |
| **Stampa** (elenco) | Apre la finestra di stampa |
| **Esp. Excel** | Scarica *Clienti.xlsx* con tutti i clienti che rispettano ricerca e filtro |
| **Salva** | Salva la scheda |
| **QrCode** | Acquisisce i dati dal QrCode dell'Agenzia delle Entrate |
| **Cerca**, **Elimina**, **Mappa**, **Elenco** | Sulla scheda salvata |
| **Altri** | **Note**, **Collaboratori**, **Titolare/Rappr. Legale**, **Autorizzazione Trattamento Dati**, **Modulo Fidejussione** |

## Come si fa

### Creare un cliente

1. Nell'elenco premi **Aggiungi**.
2. Compila almeno **Codice** e **Rag. Sociale 1 / Cognome**, poi partita IVA o codice fiscale e l'indirizzo.
3. In **Impostazioni** indica **Cod. Destinatario** o **Cod. Univoco P.A.** per la fattura elettronica.
4. Premi **Salva**: compare la conferma di salvataggio e si sbloccano le altre sezioni.

### Stampare l'elenco o le etichette

1. Nell'elenco premi **Stampa**.
2. In **Selezione** scegli il **Formato** (Elenco Clienti, Etichette Clienti, Destinazioni, Richiesta Dati Fiscali, Clienti con Bollini, Clienti per Listino, Clienti Inattivi e altre varianti), l'**Ordinamento** (Codice, Descrizione, CAP e Descrizione) e i limiti **Codice da** / **Codice a**, **Filtro Descrizione**, **Città**.
3. Restringi se serve con le **Tabelle Collegate** e il **Tipo Cliente** (**Tipo Soggetto**, **Attività**, **Escludi Fatturazione**).
4. Premi **Stampa**: si apre il PDF. Le etichette usano il modello scelto in [Ditte](ditte.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il codice del cliente: scrivi un numero maggiore di zero.* | **Salva** senza codice | Scrivi il codice |
| *Compila questo campo.* (avviso del browser) oppure *Manca la ragione sociale (o il cognome) del cliente.* | **Salva** senza **Rag. Sociale 1 / Cognome** | Compilala |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un'altra postazione ha usato il codice proposto | Niente: prendi nota del codice nuovo |
| *&lt;fornitore&gt; La cancellazione può compromettere il corretto funzionamento sugli altri esercizi! Vuoi continuare?* | Conferma di **Elimina** | **Elimina** o **Annulla** |
| *Non è possibile eliminare il record.* | Il cliente è usato | Non si cancella |
| *Non è possibile eliminare il record: è ancora usato in Prenotazioni delle Risorse (&lt;numero&gt;/&lt;anno&gt;).* (o *Transfer*) | Il cliente ha prenotato una risorsa o un transfer: fra parentesi c'è quale | Non si cancella |
| *Nessun cliente da esportare.* | **Esp. Excel** con elenco vuoto | Togli filtri o ricerca |
| *Il record è stato modificato da un altro nodo della rete.* | Un'altra postazione ha salvato nel frattempo | Riapri la scheda |

## Note

Il codice proposto si può cambiare solo su un cliente nuovo. L'eliminazione di un cliente non si annulla.

## Vedi anche

- [Fatture](../adempimenti/fatture.md)
- [Scheda cliente](../adempimenti/scheda-cliente.md)
- [Fornitori](fornitori.md)
