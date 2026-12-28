---
title: Mappa risorse
description: "La spiaggia, la piscina e i campi disegnati: chi c'è, che cosa è libero e la prenotazione con un tocco."
percorso: Risorse ▸ Mappa
pagina: risorse/Mappa.vue
---

# Mappa risorse

Vedi la spiaggia o la piscina come è fatta davvero e prenoti toccando il posto.

!!! info "In sintesi"

    - **Dove si trova:** Risorse ▸ **Mappa**
    - **Quando si usa:** tutto il giorno, quando un ospite o un esterno chiede un ombrellone o un lettino

---

## A cosa serve

La signora Bianchi vuole due ombrelloni vicini per lunedì. Vai al giorno, tocchi il 45 e il 46, scrivi il cognome, leggi il totale e premi
**Prenota**. Non serve che dorma in hotel: può essere anche un cliente esterno.

## Prima di cominciare

- Le risorse devono essere create e messe sulla mappa: vedi [Risorse prenotabili](../configurazione/risorse.md).
- Per leggere un prezzo serve una tariffa: vedi [Prezzi delle risorse](../configurazione/risorse-tariffe.md).
- Per prenotare serve l'**Inserimento** su *RISORSE PRENOTABILI*, per cambiare o annullare la **Modifica**: vedi [Permessi](../configurazione/permessi.md).

## La schermata

![Mappa risorse](../assets/img/front-office/risorse-mappa.png)

- **In alto**: il giorno o il periodo, la stampa del foglio del giorno e la ricerca.
- **Sotto**: le aree, le fasce della giornata e quanti posti sono liberi.
- **Al centro**: la mappa, con i pulsanti per ingrandire, ridurre e rivedere tutto.
- **A destra**: come si prenota e il significato dei colori. Quando tocchi un posto, qui si apre la prenotazione. Con uno schermo stretto la
  legenda sta sotto la mappa.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Libero** | Libero in tutto il periodo scelto, all'orario scelto |
| **O** – **Ospite dell'hotel** | Prenotato da chi soggiorna |
| **E** – **Esterno** | Prenotato da chi non dorme in hotel |
| **C** – **Compreso nel soggiorno** | L'ospite non lo paga |
| **X** – **Fuori servizio o chiuso** | Non si può prenotare. Toccalo per leggere il motivo |
| *… liberi su …* | I posti liberi di ogni categoria nell'area che vedi |
| **Tutto il giorno**, **Mattina**, **Pomeriggio** | Le fasce che hai configurato. Con **Tutto il giorno** un posto preso anche solo la mattina risulta occupato |

I campi della prenotazione sono spiegati in [Prenotazioni risorse](risorse-prenotazioni.md).

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| Frecce accanto alla data | Il periodo prima e quello dopo |
| Stampante | Prepara il **foglio del giorno** dell'area che vedi: vedi più sotto |
| *Trova un ospite o una camera* | Accende i posti di quell'ospite; con ++enter++ apre la sua prenotazione |
| **Prenota** (++f2++) | Registra la prenotazione |
| **Sposta** | Nella prenotazione aperta: tocca il numero del posto da cambiare, poi quello nuovo sulla mappa |

## Come si fa

### Prenotare un posto

![Prenotare dalla mappa](../assets/img/front-office/risorse-mappa-prenota.png)

1. Scegli il giorno, o il periodo se serve per più giorni.
2. Tocca uno o più posti liberi. Un altro tocco li toglie.
3. In **Per chi** scrivi il cognome o la camera e scegli l'ospite dall'elenco. Se non dorme in hotel scrivi solo il nome.
4. Con un ospite puoi premere **Per tutto il soggiorno**: le date diventano le sue.
5. Leggi il **Totale** e premi **Prenota**. I posti cambiano colore.

### Spostare una prenotazione su un altro posto

1. Tocca il posto occupato: si apre la prenotazione.
2. In **Sposta** premi il numero da cambiare.
3. Tocca il posto nuovo. Leggi il prezzo, che può cambiare se la fila è diversa.
4. Premi **Salva le modifiche**.

### Prenotare un campo dalla mappa

1. Tocca il campo: si prenota a ore, quindi si apre il [Planning](risorse-planning.md) in quel giorno.
2. Trascina sulle ore libere e continua come sopra.

### Stampare il foglio del giorno

1. Scegli il giorno e l'area.
2. Premi la stampante: si apre il PDF, da stampare o scaricare.

Per ogni posto occupato riporta numero, fila, orario, nome, camera o *esterno*, persone, ultimo giorno, extra e note. Accanto agli esterni
**Pagato** dice *sì* o *no*, così il bagnino sa a chi chiederlo. I posti fuori servizio hanno il
motivo. Si legge anche in bianco e nero, perché ospiti, esterni, compresi e fuori servizio hanno la loro lettera. Telefono ed email non ci sono.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Non c’è ancora una mappa. Il primo passo è mettere i posti sulla mappa, in Configurazione.* | Nessuna area ha posti disegnati | Premi **Vai alla configurazione**; intanto prenota dal planning |
| *Per prenotare serve il permesso di inserire in «Risorse».* | Il tuo gruppo può solo guardare | Chiedi il permesso a chi amministra il programma |
| *Nessuno con quel nome o quella camera in questi giorni.* | La ricerca vale per il periodo che vedi | Cambia periodo, oppure cerca in [Prenotazioni risorse](risorse-prenotazioni.md) |
| *Tocca il posto nuovo per &lt;risorsa&gt;* | Hai premuto **Sposta** | Tocca un posto libero, o premi **Lascia stare** |
| *Non c'è niente da stampare: nessuna risorsa in uso* | L'area non ha risorse in uso | Scegli un'altra area |

I rifiuti che riguardano la prenotazione sono in [Prenotazioni risorse](risorse-prenotazioni.md).

## Note

- Con un periodo di più giorni un posto è **Libero** solo se lo è in tutti i giorni.
- Se in quei giorni lo stesso posto è di più persone, toccandolo leggi *Chi c’è in questi giorni* e scegli quale aprire.
- Le risorse che non hai messo sulla mappa si prenotano dal [Planning](risorse-planning.md).

## Vedi anche

- [Planning risorse](risorse-planning.md)
- [Prenotazioni risorse](risorse-prenotazioni.md)
- [Risorse prenotabili](../configurazione/risorse.md)
