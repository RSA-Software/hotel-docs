---
title: Risorse prenotabili
description: "Crea ombrelloni, lettini, campi, sale e tutto ciò che si prenota, e disegna la mappa."
percorso: Risorse ▸ Configurazione
pagina: risorse/Configura.vue
---

# Risorse prenotabili

Prepari quello che si può prenotare oltre alle camere: ombrelloni, lettini, gazebo, campi, sale, SPA, posti auto, biciclette, barche o altro.

!!! info "In sintesi"

    - **Dove si trova:** Risorse ▸ **Configurazione**
    - **Quando si usa:** la prima volta e a inizio stagione

---

## A cosa serve

Hai cinque file da venti ombrelloni e due campi da padel. La prima volta tocchi le due icone, scrivi quanti sono e quanto costano, e premi
**Crea**: ombrelloni e campi sono pronti, numerati e già sulla mappa.

## Prima di cominciare

- Serve la **Modifica** su *STRUTTURA DELL'HOTEL*: vedi [Permessi](permessi.md). Senza, vedi i dati ma non li cambi.
- Serve almeno una voce in [Voci di addebito](voci-di-addebito.md), per esempio *SPIAGGIA*.

## La schermata

![Risorse prenotabili, le categorie](../assets/img/configurazione/risorse.png)

La prima volta trovi una guida in due domande. Dopo, la schermata ha quattro schede: **Categorie**, **Risorse**,
[**Prezzi**](risorse-tariffe.md) e **Mappa**.

## Campi e indicatori

### Categorie

| Elemento | Descrizione |
|---|---|
| Icona e colore | Come si riconosce sulla mappa e negli elenchi |
| **Nome** | Al plurale, per esempio *Ombrelloni* |
| **Una sola si chiama** | Al singolare, per esempio *Ombrellone*: si legge nei messaggi e nelle prenotazioni |
| **Voce di addebito** | La voce con cui va in conto. Non può essere quella dell'imposta di soggiorno |
| **Apre alle**, **Chiude alle** | L'orario. Per una sala fino alle 02:00 apri dalle 00:00 alle 24:00 |
| **Si prenota** | **A giornata**, come gli ombrelloni, o **A ore**, come i campi |
| **Fasce della giornata** | Per vendere anche mezza giornata, per esempio *Mattina* e *Pomeriggio*. Senza fasce si prenota solo la giornata intera |
| **Orari con un prezzo diverso** | A ore, per esempio la sera |

In **Altre opzioni**:

| Elemento | Descrizione |
|---|---|
| **Si comincia ogni** | 30 o 60 minuti |
| **Durata minima**, **Durata massima** | Quanto può durare una prenotazione a ore |
| **Liberi fra due** | A ore, i minuti di pausa fra un cliente e l'altro |
| **Aperta dal (gg/mm)**, **fino al (gg/mm)** | La stagione, uguale ogni anno. Vuoto = sempre |
| **Può prenotare** | **Chiunque**, **Solo gli ospiti dell’hotel** o **Solo gli esterni** |
| **Non più in uso** | Non si prenota più, ma le prenotazioni passate restano |

### Risorse

![Risorse prenotabili, l'elenco](../assets/img/configurazione/risorse-elenco.png)

| Elemento | Descrizione |
|---|---|
| **Numero o sigla** | Fino a 10 caratteri, diverso dalle altre della stessa categoria |
| **Area della mappa** | Dove si trova. *Nessuna mappa* se non serve disegnarla |
| **Persone al massimo** | Zero = nessun limite |
| **Fila**, **Posto nella fila** | La fila serve anche per il prezzo |
| **Fuori servizio** | I giorni in cui non si può usare |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Salva** (++f2++) | Registra la scheda aperta |
| **Nuova categoria** | Aggiunge una categoria. Scegliendo l'icona arrivano già nome, orari e fasce |
| **Aggiungi** | Crea più risorse insieme, al massimo 500 per volta |
| **Aggiungi una** | Crea una risorsa sola |
| **Metti fuori servizio** | Chiede il periodo e il motivo. Basta il permesso di **Modifica** su *RISORSE PRENOTABILI* |
| **Area** | Aggiunge un luogo da disegnare: spiaggia, piscina, campi |
| **Nome e misure** | Cambia nome e grandezza dell'area, in caselle |
| **Disponi tutte** (++f6++) | Mette in fila sulla mappa le risorse ancora da disporre |
| **Elimina** | Elimina ciò che non ha mai avuto prenotazioni |

## Come si fa

### Partire da zero

1. In *Che cosa si può prenotare da te?* tocca le icone di quello che hai.
2. Scrivi file e quante per fila, oppure quante sono.
3. Scrivi il prezzo **Al giorno** o **All’ora**. Può restare vuoto e si aggiunge dopo.
4. Scegli la **Voce di addebito**.
5. Premi **Crea**: le risorse sono pronte e già sulla mappa.

### Aggiungere una fila di ombrelloni

1. Apri la scheda **Risorse** e premi **Aggiungi**.
2. Scegli categoria e area, poi **Dalla fila**, **Alla fila** e **Quante per fila**.
3. Controlla **Primo numero** e, se vuoi, un **Prefisso**, per esempio *A*.
4. Leggi da quale a quale numero e premi **Crea**. Sulla mappa finiscono sotto quelle che ci sono già.

### Disegnare la mappa

![Risorse prenotabili, la mappa](../assets/img/configurazione/risorse-disegno.png)

1. Apri la scheda **Mappa** e scegli l'area.
2. Trascina ogni posto dove si trova. Per spostarne più d'uno tira un riquadro e trascina, o usa le frecce della tastiera.
3. Aggiungi **Mare**, **Piscina**, **Passerella**, **Bar**, **Docce** e **Ingresso** per orientarti. Con **Ruota** giri i posti scelti.
4. Premi **Salva**.

### Mettere fuori servizio un ombrellone rotto

1. Nella scheda **Risorse** scegli l'ombrellone.
2. Premi **Metti fuori servizio**, scrivi i giorni e il motivo.
3. Se in quei giorni è prenotato, leggi da chi e conferma: le prenotazioni restano e le trovi in **Da spostare** di [Prenotazioni risorse](../front-office/risorse-prenotazioni.md).

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non ci sono voci di addebito: creane una in Listini, Voci di addebito.* | Manca la voce per il conto | Creala in [Voci di addebito](voci-di-addebito.md) |
| *C'è già &lt;risorsa&gt; &lt;numero&gt;* | Il numero esiste già nella categoria | Cambia numero o prefisso |
| *Così piccola lascia fuori delle risorse: spostale prima* | Stai rimpicciolendo l'area | Sposta i posti, poi riduci |
| *In quei giorni è prenotata* | Stai mettendo fuori servizio una risorsa con prenotazioni | Conferma, poi sposta quelle prenotazioni |
| *&lt;Categoria&gt;: ci sono prenotazioni fino al &lt;data&gt;. Il modo di prenotare non si può cambiare* | Passi da giornata a ore, o viceversa, con prenotazioni future | Crea una categoria nuova |
| *Ha già delle prenotazioni (n. &lt;numero&gt;/&lt;anno&gt;) e non si può eliminare: mettila non più in uso* | La risorsa ha una storia: fra parentesi c'è una delle sue prenotazioni | Spunta **Non più in uso** |
| *La categoria &lt;nome&gt; ha ancora delle risorse (&lt;numero&gt;): non si può eliminare* (o *L'area*) | Ci sono ancora posti di quella categoria o in quell'area: fra parentesi ce n'è uno | Eliminali o spostali, poi riprova |
| *Prezzi di &lt;categoria&gt;. Le righe &lt;numero&gt; e &lt;numero&gt; valgono tutte e due per &lt;giorno&gt;: le loro fasce orarie si accavallano* | A ore, le fasce scritte adesso hanno minuti in comune e ognuna ha il suo prezzo | Fai cominciare una fascia quando finisce l'altra |
| *La fascia &lt;nome&gt; ha una tariffa: togli prima quella* | La fascia è usata nei prezzi | Togli prima la riga in [Prezzi](risorse-tariffe.md) |
| *&lt;Categoria&gt; è stata modificata da un altro utente: riapri e riscrivi le tue modifiche* | Un collega ha salvato prima di te | Riapri e ripeti la modifica |

## Note

- La voce **Risorse** compare nel menu a chi può configurarla. Gli altri la vedono quando c'è almeno una categoria e hanno la **Vista** su *RISORSE PRENOTABILI*.
- Se un ombrellone cambia area, sulla mappa va rimesso al suo posto.

## Vedi anche

- [Prezzi delle risorse](risorse-tariffe.md)
- [Mappa risorse](../front-office/risorse-mappa.md)
- [Permessi](permessi.md)
