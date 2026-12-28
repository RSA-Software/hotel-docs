---
title: Rinnovo dei contratti
description: "Copiare i contratti stagionali sull'anno dopo, confrontando il prezzo di prima con quello del listino nuovo."
percorso: Prenotazioni ▸ Contratti stagionali ▸ Rinnova
pagina: RinnovoContratti.vue
---

# Rinnovo dei contratti

Copia sull'anno dopo i [contratti stagionali](contratti-stagionali.md) che scegli, con i prezzi del listino nuovo.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ **Contratti stagionali**, comando **Rinnova**. Su uno schermo piccolo è nel menu con i tre punti, in alto a destra
    - **Quando si usa:** una volta l'anno, quando il listino della stagione nuova è pronto

---

## A cosa serve

È ottobre e quaranta famiglie vogliono la stessa piazzola anche l'anno prossimo. Invece di riscrivere quaranta contratti apri l'elenco, controlli i
prezzi e li rinnovi tutti insieme.

## Prima di cominciare

- Prepara il listino dell'anno dopo: in [Listino piazzole](../configurazione/listino-piazzole.md) premi **Nuovo anno**, controlla i prezzi e mettilo **Attivo**.
  Senza, si propongono i prezzi di prima.
- Si rinnovano i contratti **attivi** e quelli **conclusi**. Le bozze e i contratti disdetti non compaiono.

## La schermata

![Rinnovo dei contratti](../assets/img/front-office/rinnovo-contratti.png)

In alto l'anno, **Attiva subito** e il totale dei contratti scelti, con quello di prima fra parentesi. Al centro una riga per contratto. In fondo, sotto
**Già rinnovati**, quelli che hanno già il contratto nuovo.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Finiscono nel** | L'anno dell'ultima notte del contratto. Fino a marzo si apre sull'anno prima |
| **Attiva subito** | Se è spento i contratti nuovi nascono in **Bozza** e le piazzole restano in vendita. Se è acceso diventano **Attivi** e le occupano |
| Casella a sinistra | Sceglie il contratto; quella in alto li sceglie tutti |
| **Contratto** | Titolare, numero, piazzola e tipo |
| **Periodo nuovo** | Le stesse date, un anno dopo |
| **Prima** | Il prezzo del contratto di adesso |
| **Listino** | Il prezzo del listino nuovo per quel tipo, quella categoria e quelle persone. *—* se non c'è |
| **Prezzo nuovo** | Quello che finisce nel contratto nuovo: lo puoi cambiare. Si propone il listino; se non c'è, o se l'anno prima il prezzo era scritto a mano, quello di prima |
| **Totale** | Il prezzo nuovo più le voci, per esempio la seconda auto |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Rinnova** | Crea i contratti nuovi per le righe scelte |
| **Rileggi** | Rilegge contratti e listino |
| **Contratti** | Apre i [Contratti stagionali](contratti-stagionali.md) |
| Nome del titolare | Apre il [contratto](contratto.md) |

## Come si fa

### Rinnovare la stagione

1. Scegli l'anno in **Finiscono nel**.
2. Togli la spunta a chi non torna.
3. Confronta **Prima** e **Listino**, e dove serve correggi **Prezzo nuovo**.
4. Premi **Rinnova** e conferma.
5. In cima all'elenco leggi i contratti creati: clicca un nome per aprirlo.
6. Quando il cliente ha firmato, apri il contratto e premi **Attiva**.

### Rinnovare e occupare subito le piazzole

1. Accendi **Attiva subito**, poi rinnova come sopra.
2. Chi ha la piazzola già presa in quel periodo **resta in bozza**, con il motivo accanto. Apri il contratto, cambia piazzola o date e premi **Attiva**.

## Che cosa si copia

| Cosa | Come |
|---|---|
| Titolare, piazzola, mezzo, targa, persone, note | Uguali |
| Voci in più | La stessa quantità. Il prezzo è quello della voce con lo stesso nome nel listino nuovo; se non c'è, quello di prima |
| Nominativi | Gli stessi, con le date spostate di un anno |
| Piano delle rate | Lo stesso numero di rate, un anno dopo, con gli importi in proporzione al totale nuovo |
| Presenze, letture del contatore, documenti | Non si copiano |

Il contratto di prima non cambia.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun contratto attivo finisce nel &lt;anno&gt;.* | In quell'anno non c'è niente da rinnovare | Cambia **Finiscono nel** |
| *Nessun prezzo dal listino nuovo: qui sotto ci sono quelli di prima. Prepara il listino con «Nuovo anno», attivalo e premi Rileggi.* | Il listino dell'anno dopo manca o è ancora in preparazione | Prepara il [Listino piazzole](../configurazione/listino-piazzole.md) |
| *Il listino &lt;codice&gt; non è attivo fra il &lt;data&gt; e il &lt;data&gt;* | Nessun listino attivo copre quel periodo | Attivalo, o tieni il prezzo di prima |
| *L'anno prima il prezzo era scritto a mano* | Il prezzo non veniva dal listino: si propone lo stesso | Se vuoi quello del listino, scrivilo in **Prezzo nuovo** |
| *La piazzola in quel periodo non è libera: &lt;chi&gt;. Il contratto nuovo resterà in bozza* | L'anno dopo la piazzola è già di un altro | Rinnova lo stesso e poi cambia piazzola |
| *Non ha un piano delle rate da copiare* | Il contratto di prima era senza rate | Dopo il rinnovo fai il [piano delle rate](contratto-rate.md) |
| *Il contratto n. &lt;numero&gt; è già rinnovato con il n. &lt;numero&gt;* | L'ha rinnovato un'altra postazione | Premi **Rileggi** |
| *I prezzi delle voci del contratto n. &lt;numero&gt; sono cambiati: ricarica l'elenco e riprova* | Il listino è cambiato mentre guardavi l'elenco | Premi **Rileggi** e controlla i prezzi |
| *Il servizio non ha risposto: rileggi l’elenco e guarda se è già rinnovato. Quelli dopo non sono stati toccati.* | È caduta la rete durante il rinnovo | Premi **Rileggi**: se è fra i **Già rinnovati** è a posto, altrimenti rinnovalo |

## Note

- Un contratto si rinnova **una volta sola**. Se elimini la bozza nuova, lo puoi rinnovare ancora.
- Un contratto rifiutato non ferma gli altri: il motivo è sotto il suo nome.
- Il numero del contratto nuovo prende l'anno in cui lo crei, non quello della stagione.
- Nella scheda del [contratto](contratto.md) leggi in alto *Rinnova il contratto n. …* o *Rinnovato con il n. …*, e cliccando passi dall'uno all'altro.

## Vedi anche

- [Contratti stagionali](contratti-stagionali.md)
- [Contratto](contratto.md)
- [Listino piazzole](../configurazione/listino-piazzole.md)
