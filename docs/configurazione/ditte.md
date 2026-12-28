---
title: Ditte
description: "I dati dell'azienda, anno per anno, e le impostazioni dell'albergo."
percorso: Configurazione ▸ Archivi ▸ Ditte
pagina: DitteView.vue
---

# Ditte

I dati fiscali dell'azienda e le impostazioni dell'albergo, un record per ogni esercizio.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Archivi ▸ Ditte
    - **Quando si usa:** nella prima configurazione, a inizio anno e quando cambiano dati aziendali o moduli di stampa

---

## A cosa serve

Cambia il codice struttura assegnato dalla regione: apri la ditta dell'anno in corso, **Parametri Hotel**, correggi il dato e salvi. Se è la ditta con cui stai lavorando la modifica vale subito, senza rientrare.

## Prima di cominciare

- [Aliquote IVA](aliquote-iva.md), [Banche](banche.md) e [Trattamenti](trattamenti.md) per scegliere i valori predefiniti.

## La schermata

![Ditte](../assets/img/configurazione/ditte.png)

**Elenco.** Colonne **Codice**, **Anno**, **Ragione sociale**, **Città**, **Prov.**, **Partita IVA**, **Codice fiscale**, **Telefono**; in basso *Un record per esercizio: doppio clic su una riga per aprire la ditta di quell'anno.*

**Scheda.** Titolo **Ditta &lt;nome&gt;** (o **Nuova ditta**), **Esercizio &lt;anno&gt;**, comandi **Salva** ed **Elenco**, e le sezioni:

- **Anagrafica:** **Generale**, **Parametri Hotel**, **Domicilio e titolare**, **Destinazioni** (ditta salvata);
- **Contabilità:** **Parametri contabili**, **Progressivi** (ditta salvata), **Date bollati**, **Bolli e spese**;
- **Documenti:** **Modulistica**, **Fatture elettroniche**;
- **Sistema:** **Comunicazioni**, **Impostazioni protette** (solo per gli amministratori).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Codice**, **Anno** | L'anno si scrive solo su una ditta nuova |
| **Ragione sociale 1**, **2** | La prima è obbligatoria |
| **Generale** | Persona, natura, codice fiscale, partita IVA, attività, **Regime Fiscale**, **Regime IVA**, **Limite Contanti**, IVA per cassa, sede, contatti |
| **Parametri Hotel ▸ Struttura** | **Tipologia Struttura**, **Stelle**, **Codice Struttura**, **Settore Base**, **Agenzia da Isolare**, **Ultimo ISTAT Stampato**, **Trattamento**, **Listino**, **Stagionalità** |
| **IVA e Banca** | **Cod. IVA Clienti**, **Cod. IVA Agenzie**, **Banca** |
| **Modulistica** (Parametri Hotel) | **Voucher**, **Estratto Conto**, **Mod. ISTAT**, **Schedine P.S.**, **ISTAT Telem.** |
| **Imposta di Soggiorno** | Periodo **Dal** / **Al** |
| Automatismi | Fra le spunte: **Stampa Modulo Schedine**, **Numerazione Unica Registro P.S.**, **Disabilita Automatismi Schedine P.S.**, **Emissione Automatica Addebiti**, **Nascondi Arrivi con Checkout sul Tableau**, **Raggruppa Addebiti per Reparto su Conto** |
| **Parametri contabili ▸ Incassi e pagamenti** | Le causali degli incassi. **Incassi per Cassa** e **Incassi per Banca** valgono per le fatture: la banca per chi paga con la carta. **Incassi Ricevute Fiscali** dice in quale cassa entrano ricevute e scontrini incassati all'emissione; se manca vale **Incassi per Cassa**, ma per un documento intestato al solo ospite serve. Il credito da chiudere non si imposta qui: è quello della causale della ricevuta |
| **Domicilio e titolare** | Domicilio fiscale, registro imprese, previdenza e ritenute, titolare o legale rappresentante |
| **Fatture elettroniche** | Connessione FTP a Digithub (indirizzo, porta, password) e opzioni TLS, modalità passiva, log |
| **Comunicazioni** | Posta elettronica, PEC, SMS, FTP. Per gli SMS i campi cambiano secondo il servizio scelto: **Password** e **Gateway** compaiono solo dove servono; con **NESSUNO** gli SMS non partono |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna**, **Nuovo**, **Modifica** | Nell'elenco |
| **Salva** ++f2++ | Salva la ditta |
| **Elenco** | Torna all'elenco |

Le ditte non si possono eliminare da qui.

## Come si fa

### Modificare la ditta

1. Fai doppio clic sulla riga dell'anno che ti interessa.
2. Scegli la sezione a destra e correggi i dati.
3. Premi **Salva**: compare la conferma di salvataggio.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *L' opzione per l' emissione dei documenti con IVA Esclusa è valida solo per archivi con IVA inclusa.* (e l'analogo per gli sconti) | Opzione non compatibile con l'archivio | Togli la spunta |
| *Nessuna ditta: usa Nuovo per crearne una.* | Archivio vuoto | Premi **Nuovo** |
| *Il servizio non risponde sulle ditte.* | Problema di rete o di servizio | Controlla e premi **Aggiorna** |

## Note

Senza **Codice** o **Ragione sociale 1** il salvataggio non avviene e non compare un messaggio.

## Vedi anche

- [Prima configurazione](../introduzione/prima-configurazione.md)
- [Utenti](utenti.md)
