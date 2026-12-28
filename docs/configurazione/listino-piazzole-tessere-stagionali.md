---
title: "Listino piazzole: tessere e stagionali"
description: "Le tessere dei clienti (ACSI, ADAC, club) e i prezzi per chi tiene la piazzola per mesi o lascia il mezzo in rimessaggio."
---

# Listino piazzole: tessere e stagionali

## Tessere

La tessera è solo un nome: *ACSI*, *ADAC*, *Club*. Il prezzo o lo sconto è una regola del listino. Le tessere sono uguali per
tutti i listini; le regole no.

Si scrivono nel [Listino piazzole](listino-piazzole.md), scheda **Regole**, ultimo riquadro: **Tessere dei clienti**. Serve il
permesso **Struttura dell'hotel**: vedi [Permessi](permessi.md). Senza, leggi *Per cambiarle serve il permesso Struttura
dell'hotel.*

### Creare una tessera e darle un prezzo

1. Premi **+ Tessera**.
2. Scrivi la **Sigla**, al massimo 4 caratteri, e il **Nome**.
3. Premi **Salva**: compare *Tessera salvata*. La tessera è già in archivio, anche se non salvi il listino.
4. Accanto alla tessera premi **+ Prezzo con questa tessera**. Si aggiunge la frase *Con la tessera … la notte costa*.
5. Scrivi il prezzo e le persone comprese, poi salva il listino.

Per uno sconto in percentuale o in euro scegli invece la frase da **+ Aggiungi una regola…**, gruppo *Tessere*: vedi
[Regole e offerte](listino-piazzole-regole.md).

**Modifica** cambia solo il nome. Per cambiare la sigla crea una tessera nuova.

## Stagionali e rimessaggio

![Stagionali](../assets/img/configurazione/listino-piazzole-stagionali.png)

Nella scheda **Stagionali** scrivi quanto costa tenere la piazzola per mesi, a prezzo fisso.

!!! info "Dove si usano"

    Questi prezzi si propongono da soli nel [contratto stagionale](../front-office/contratto.md), se il listino è attivo e tipo, date e persone
    corrispondono. Non entrano in **Quanto costa?** e nelle prenotazioni.

| Tipo | Il prezzo vale | Esempio |
|---|---|---|
| **Stagionale** | per la stagione | 2.400 € dal 1° aprile al 15 ottobre, fino a 4 persone |
| **Annuale** | all'anno | 3.100 € per qualsiasi numero di persone |
| **Mensile** | al mese; un mese cominciato si paga intero | 420 € al mese: 3 mesi, 1.260 € |
| **Rimessaggio** | in tutto, senza ospiti | 350 € per l'inverno |
| **Rimessaggio al mese** | al mese, senza ospiti; un mese cominciato si paga intero | 60 € al mese: 3 mesi, 180 € |

### Scrivere uno stagionale

1. Apri **+ Aggiungi…** e scegli il tipo.
2. Scrivi il nome, scegli la categoria (o *tutte le categorie*) e il prezzo.
3. Scrivi **fino a** quante persone vale, oppure premi **qualsiasi numero**.
4. Scegli la **voce di addebito**: dà l'IVA.
5. Se vale solo in un periodo premi **+ vale solo fra due date**. Lo stagionale parte già con le date del listino; con **senza date** le togli.
6. Premi **Salva**.

Per più prezzi aggiungi più righe: per esempio uno stagionale fino a 2 persone e uno fino a 4, oppure uno per categoria.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La sigla ha al massimo 4 caratteri* | Sigla troppo lunga | Accorciala |
| *La tessera &lt;sigla&gt; c'è già: scegli un'altra sigla* | Sigla già usata | Scegline un'altra |
| *La tessera &lt;sigla&gt; è stata modificata da un altro utente: riaprila e riscrivi le tue modifiche* | Due persone sulla stessa tessera | Chiudi la finestra, rientra nella schermata e ripeti |
| *La tessera &lt;sigla&gt; non c'è più: è stata eliminata da un altro utente* | Cancellata da un'altra postazione | Ricreala, se serve |
| *Una regola di questo listino usa la tessera &lt;sigla&gt;: prima togli la regola e salva.* | Vuoi eliminare una tessera in uso | Togli la regola, salva e riprova |
| *La tessera &lt;sigla&gt; è usata nel listino «&lt;nome&gt;» (&lt;codice&gt; &lt;stagione&gt;): togli prima le regole che la usano* | La usa un altro listino, anche di un altro anno | Apri quel listino e togli la regola |
| *Eliminare la tessera &lt;sigla&gt;?* | Hai premuto **Elimina** | Conferma o torna indietro |
| *Scrivi il prezzo di «&lt;nome&gt;», nella scheda Stagionali* | Uno stagionale senza prezzo. Ferma il salvataggio anche in preparazione | Scrivilo, o togli la riga |
| *«&lt;nome&gt;», nella scheda Stagionali: scrivi il prezzo, 0 non va bene* | Stai attivando il listino con uno stagionale a zero | Scrivi il prezzo |
| *«&lt;nome&gt;»: la seconda data viene prima della prima* | Date rovesciate | Correggile |
| *Per attivare il listino scegli la voce di addebito di «&lt;nome&gt;», nella scheda Stagionali* | Manca la voce di addebito | Sceglila |
| *Togliere questo prezzo?* | Hai premuto il cestino di uno stagionale | **Togli**, o torna indietro |

## Vedi anche

- [Listino piazzole](listino-piazzole.md)
- [Listino piazzole: regole e offerte](listino-piazzole-regole.md)
- [Listino piazzole: esempi completi](listino-piazzole-esempi.md)
