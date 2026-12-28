---
title: Camere su allotment
description: "Chiudere camere precise per un periodo, così che non si vendano."
percorso: Configurazione ▸ Agenzie ▸ Camere su allotment
pagina: CamereAllotment.vue
---

# Camere su allotment

Chiude camere precise per un periodo: ogni notte della chiusura la camera non si vende.

!!! info "In sintesi"

    - **Dove si trova:** Configurazione ▸ Agenzie ▸ **Camere su allotment**
    - **Quando si usa:** quando un accordo riguarda proprio quelle camere

---

## A cosa serve

Un'agenzia ha affittato la 204 e la 205 per tutto luglio. Crei un allotment con il suo nome e i suoi colori, poi
chiudi le due camere: nel [Tableau](../front-office/tableau.md) compaiono occupate da una barra con quel nome.

Se invece riservi un **numero** di camere senza dire quali, usa [Allotment](allotment.md).

## Prima di cominciare

- Le camere devono esistere in [Camere e tipologie](camere-e-tipologie.md).

## La schermata

![Camere su allotment](../assets/img/configurazione/camere-su-allotment.png)

- **A sinistra** gli allotment, con quante camere hanno chiuse da oggi in poi.
- **A destra** nome e colori di quello scelto e, sotto, le **Camere chiuse**.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Descrizione** | Fino a 30 caratteri. È il testo della barra nel tableau |
| **Sfondo arrivo**, **Sfondo partenza**, **Testo** | I colori della barra, con l'anteprima |
| **Camera**, **Tipologia** | La camera chiusa |
| **Dal**, **Al** | Il periodo. **Al** è il giorno di fine, escluso: la notte di quel giorno la camera si vende |
| **Notti** | Quante notti è chiusa |
| *Overbooking* | La chiusura usa camere già riservate a un allotment per tipologia |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuovo allotment** | Apre un allotment vuoto |
| **Aggiorna** | Rilegge i dati |
| **Stampa** | Stampa tutti gli allotment su camere |
| **Salva** | Salva nome e colori |
| **Elimina** | Cancella l'allotment, se non ha camere chiuse |
| **Chiudi una camera** | Aggiunge una chiusura |
| Matita, o doppio clic sulla riga | Modifica la chiusura |
| Lucchetto | *Libera la camera* |

## Come si fa

### Chiudere una camera

1. Premi **Nuovo allotment**, scrivi la **Descrizione**, scegli i colori e premi **Salva**.
2. Premi **Chiudi una camera**.
3. Scegli la **Camera**, scrivi **Dal** e **Al (giorno di fine, escluso)**. Per tutto luglio: dal 1° luglio al 1° agosto.
4. Premi **Salva**. Compare *Camera &lt;numero&gt; chiusa dal &lt;data&gt; al &lt;data&gt;* e la riga è nell'elenco.

### Liberare una camera

1. Premi il lucchetto sulla riga.
2. Conferma *Liberare la camera &lt;numero&gt;?* Compare *Camera &lt;numero&gt; liberata* e le notti tornano in vendita.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La descrizione è obbligatoria.* | Campo vuoto | Compilalo |
| *La fine deve seguire l'inizio.* | Date non in ordine | Correggile |
| *La camera &lt;numero&gt; è occupata la notte del &lt;data&gt; (…)* | C'è già una prenotazione, un soggiorno o un'altra chiusura | Spostali o cambia date |
| *Tipologia &lt;codice&gt; esaurita la notte del &lt;data&gt;: &lt;n&gt; camere impegnate su &lt;n&gt;* | Quella notte non ci sono più camere libere della tipologia | Cambia date o camera |
| *Overbooking su &lt;codice&gt; dal &lt;data&gt;: la chiusura usa camere riservate agli allotment per tipologia* | Avviso: la chiusura è stata salvata | Controlla l'[Allotment](allotment.md) di quella tipologia |
| *La piazzola &lt;numero&gt; è del campeggio: non si chiude per un allotment* | È una piazzola | Scegli una camera |
| *Il &lt;data&gt; è prima dell'esercizio &lt;anno&gt;* / *Il &lt;data&gt; è oltre il 31/12/&lt;anno&gt;* | Data troppo lontana | Correggila |
| *L'allotment ha ancora camere chiuse: liberale prima di eliminarlo.* | **Elimina** con chiusure presenti | Libera prima le camere |
| *La chiusura n. &lt;numero&gt; è stata modificata da &lt;utente&gt; dopo che l'hai aperta: ricarica* | Due persone sulla stessa chiusura | Premi **Aggiorna** |

## Note

Le notti chiuse vanno dal primo giorno al giorno **prima** della fine, come per una prenotazione.

## Vedi anche

- [Allotment](allotment.md)
- [Agenzie](agenzie.md)
- [Tableau](../front-office/tableau.md)
