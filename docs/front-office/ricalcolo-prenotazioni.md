---
title: Ricalcolo prenotazioni
description: "Rifà il prezzo di tutte le prenotazioni con listino, supplementi e sconti di oggi, mostrando prima che cosa cambia."
percorso: Prenotazioni ▸ Ricalcolo prenotazioni
pagina: RicalcoloPrenotazioni.vue
---

# Ricalcolo prenotazioni

Rifà in un colpo solo il prezzo delle prenotazioni con il listino, i supplementi e gli sconti di oggi. Prima di scrivere mostra l'elenco di quelle che cambierebbero.

!!! info "In sintesi"

    - **Dove si trova:** Prenotazioni ▸ Ricalcolo prenotazioni
    - **Quando si usa:** dopo aver corretto un listino, se la correzione deve valere anche per chi ha già prenotato

---

## A cosa serve

Cambiare un listino non tocca le prenotazioni già salvate. Se però ti accorgi che il prezzo di agosto era sbagliato, puoi riportare tutte le prenotazioni al prezzo corretto senza aprirle una per una.

Se solo alcune devono cambiare non usare questa schermata: apri ciascuna e premi **Ricalcola il prezzo** nella [Scheda della prenotazione](prenotazione.md).

## Prima di cominciare

- Il listino corretto e attivo: [Listini nuovi](../configurazione/listini-nuovi.md) o [Listino prezzi](../configurazione/listino-prezzi.md)

## La schermata

![Ricalcolo prenotazioni](../assets/img/front-office/ricalcolo-prenotazioni.png)

- **Cosa fa:** la spiegazione e la scelta delle **Prenotazioni** da esaminare.
- **Riepilogo:** quante sono, quante cambierebbero e di quanto, con il pulsante per ricalcolare.
- **Cosa cambia:** una riga per ogni prenotazione che avrebbe importi diversi.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Prenotazioni** | **Esercizio &lt;anno&gt;** oppure **Tutti gli esercizi** |
| **Prenotazioni esaminate** | Quante ne ha controllate |
| **Da cambiare** | Quante avrebbero importi diversi |
| **Totale adesso**, **Totale nuovo**, **Differenza** | Le somme delle prenotazioni da cambiare |
| **Adesso**, **Nuovo**, **Differenza** | Gli importi della singola prenotazione |
| **Nota** | *Solo il saldo*: le quote restano uguali. *Solo le quote*: il totale è lo stesso, cambia la divisione fra cliente e agenzia |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Controlla** | Mostra che cosa cambierebbe, senza scrivere niente |
| **Excel** | Salva l'elenco in un file |
| **Ricalcola &lt;n&gt; prenotazioni** | Scrive i nuovi importi su tutte quelle in elenco |

Il doppio clic su una riga apre la [scheda della prenotazione](prenotazione.md).

## Come si fa

### Ricalcolare le prenotazioni

1. Scegli in **Prenotazioni** quali esaminare. Per l'esercizio il controllo parte da solo; per tutti gli esercizi premi **Controlla**.
2. Leggi l'elenco **Cosa cambia** e gli eventuali avvisi sulle notti senza prezzo.
3. Premi **Excel** se vuoi conservare gli importi di adesso.
4. Premi **Ricalcola &lt;n&gt; prenotazioni** e conferma.
5. Compare *&lt;n&gt; prenotazioni ricalcolate* e il controllo si ripete da solo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Premi Controlla per vedere cosa cambierebbe.* | Il controllo non è ancora stato fatto | Premi **Controlla** |
| *Nessuna prenotazione da cambiare.* | Tutti gli importi sono già quelli di oggi | Niente |
| *Gli anni passati prendono i prezzi di oggi* | Hai scelto **Tutti gli esercizi** | Prosegui solo se è quello che vuoi |
| *&lt;n&gt; prenotazioni hanno notti senza prezzo nel listino* | Il listino non copre tutto il soggiorno | Apri l'avviso, completa il listino e ripeti il controllo |
| *Ricalcolare le prenotazioni?* | Conferma prima di scrivere | Premi **Ricalcola**, oppure torna indietro |
| *Il listino &lt;codice&gt; &lt;stagione&gt; è in preparazione: le sue prenotazioni restano come sono* | Il listino di quelle prenotazioni non è attivo | Attivalo da [Listini nuovi](../configurazione/listini-nuovi.md) e ripeti il controllo |
| *La prenotazione n. &lt;numero&gt;/&lt;anno&gt; è cambiata dopo il controllo: ripeti il controllo* | Un collega l'ha modificata nel frattempo. Non è stata ricalcolata nessuna prenotazione | Premi **Controlla** e ripeti |

## Note

!!! warning "Il totale di prima non si recupera"

    Il ricalcolo sostituisce anche i prezzi promessi agli ospiti. Se non sei sicuro, salva prima l'elenco con **Excel**.

- Il ricalcolo riguarda tutte le prenotazioni in elenco: non se ne può scegliere solo una parte.
- Restano gli importi del **Conto manuale** e le notti con il prezzo scritto a mano.
- Con un listino nuovo cambiano solo le prenotazioni attive, e quelle con notti senza prezzo vengono saltate.
- Con il listino prezzi precedente l'elenco comprende anche prenotazioni arrivate o chiuse, e una notte senza prezzo vale zero: controlla gli avvisi prima di ricalcolare.

## Vedi anche

- [Scheda della prenotazione](prenotazione.md)
- [Prenotazioni](prenotazioni.md)
- [Listini nuovi](../configurazione/listini-nuovi.md)
- [Listino prezzi](../configurazione/listino-prezzi.md)
