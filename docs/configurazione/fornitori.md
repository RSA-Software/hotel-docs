---
title: Fornitori
description: "Elenco, scheda e stampe dei fornitori."
percorso: Configurazione ▸ Archivi ▸ Fornitori
pagina: FornitoriView.vue
---

# Fornitori

L'anagrafica di chi ti vende merci e servizi, usata da scadenze, prima nota e fatture ricevute.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Fornitori
    - **Quando si usa:** quando arriva un fornitore nuovo o cambiano i suoi dati

---

## A cosa serve

La lavanderia cambia banca: apri la sua scheda, scegli **Banca** e **Pagamento** e salvi; le registrazioni successive useranno i nuovi dati.

## Prima di cominciare

- Per le tabelle collegate: [Pagamenti](pagamenti.md), [Banche](banche.md), [Categorie economiche](categorie-economiche.md), [Comuni](comuni.md), [Nazionalità](nazionalita.md).

## La schermata

![Fornitori](../assets/img/configurazione/fornitori.png)

**Elenco.** Griglia con **Codice**, **Ragione Sociale**, **Indirizzo**, **Città**, **Prov.**, **Telefono**, **P. IVA**, **Email**, **Cod. Fiscale** e ricerca.

**Scheda.** Comandi in alto e menu a destra con i gruppi **Anagrafica** (**Generale**, **Impostazioni**, **Note**, **Allegati**), **Indirizzi** (**Destinazioni**), **Persone** (**Titolare/Rappr. Legale**), **Contabilità** (**Totali**, **Scadenze**, **Contabilità**). Le voci che riguardano dati già registrati compaiono dopo il primo salvataggio.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice** | Codice del fornitore |
| **Rag. Sociale 1 / Cognome**, **Rag. Sociale 2 / Nome** | La prima è obbligatoria |
| **Tipo Persona**, **Sesso**, **Tipo** | Classificazione |
| **Partita IVA**, **Codice Fiscale**, **Albo Rentri** | Dati fiscali |
| **Ditta Individuale**, **In Liquidazione** | Opzioni |
| **Indirizzo**, **Città**, **CAP**, **Prov.**, **Naz.** e i contatti | Sede e recapiti |
| **% Sconto**, **% Provvig. 1**, **% Provvig. 2**, **Listino**, **Agg. Cliente**, **Registro DDT** | Acquisto |
| **Pagamento**, **Banca**, **Categoria Economica**, **Trasportatore**, **Nota Trasferimento**, **Zona**, **Tipo Attività**, **Natura Giuridica** | Tabelle collegate |
| Sezione **Impostazioni** | Documenti e ordini, dati societari, persona fisica, codici di aggancio delle fatture elettroniche, opzioni |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiungi**, **Modifica**, **Elimina** | Barra dell'elenco, secondo i [permessi](permessi.md) |
| **Stampa** | Apre **Stampa Fornitori** |
| **Esp. Excel**, **Esp. Pdf** | Esportano la griglia |
| **Salva**, **QrCode**, **Elenco** | Sulla scheda; **QrCode** acquisisce i dati dall'Agenzia delle Entrate |
| **Cerca**, **Elimina**, **Mappa** | Sulla scheda salvata |
| **Altri** | **Titolare/Rappr. Legale**, **Autorizzazione Trattamento Dati** |

## Come si fa

### Creare un fornitore

1. Premi **Aggiungi**.
2. Compila **Rag. Sociale 1 / Cognome**, i dati fiscali e l'indirizzo.
3. Scegli **Pagamento** e **Banca**.
4. Premi **Salva**: la scheda resta aperta in modifica e compaiono le altre sezioni.

### Stampare

1. Premi **Stampa** nell'elenco.
2. Scegli **Formato** (**Elenco Fornitori**, **Etichette Fornitori**, **Richiesta Dati Fiscali**), **Ordinamento** (Codice, Descrizione), **Codice da** / **Codice a**, **Filtro Descrizione**, **Tipo Fornitore** (Tutti, GENERICO, MATERIE, SERVIZI) e le tabelle collegate **Banca**, **Trasportatore**, **Pagamento**, **Categoria Economica**.
3. Premi **Stampa**: si apre il PDF.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Manca il codice del fornitore: scrivi un numero maggiore di zero.* | **Salva** senza codice | Scrivi il codice |
| *Compila questo campo.* (avviso del browser) oppure *Manca la ragione sociale (o il cognome) del fornitore.* | **Salva** senza **Rag. Sociale 1 / Cognome** | Compilala |
| *Il codice &lt;numero&gt; non era più disponibile: i dati sono stati salvati con il codice &lt;numero&gt;.* | Mentre compilavi, un'altra postazione ha usato il codice proposto | Niente: prendi nota del codice nuovo |
| *&lt;fornitore&gt; La cancellazione può compromettere il corretto funzionamento sugli altri esercizi! Vuoi continuare?* | Conferma di **Elimina** | **Elimina** o **Annulla** |
| *Non è possibile eliminare il record.* | Il fornitore è usato | Non si cancella |
| *Non è possibile eliminare il record: è ancora usato in Autisti e Vettori (&lt;numero&gt;).* | Il fornitore è collegato a un vettore dei [transfer](transfer.md) | Togli il collegamento dalla scheda del vettore, poi riprova |
| *Il record è stato modificato da un altro nodo della rete.* | Salvataggio concorrente | Riapri la scheda |

## Note

La conferma di salvataggio compare solo quando la modifica è registrata. L'eliminazione non si annulla.

## Vedi anche

- [Scheda fornitore](../adempimenti/scheda-fornitore.md)
- [Fatture elettroniche passive](../adempimenti/fatture-passive.md)
- [Clienti](clienti.md)
