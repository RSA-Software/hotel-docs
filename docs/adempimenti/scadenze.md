---
title: Scadenze
description: "Lo scadenzario di clienti e fornitori: cosa è scaduto, cosa scade e cosa è già stato incassato o pagato."
percorso: Scadenze
pagina: ScadenzeClientiView.vue
---

# Scadenze

Elenca le scadenze dei clienti e dei fornitori e permette di incassarle o pagarle.

!!! info "In sintesi"

    - **Dove si trova:** Scadenze, schede **Clienti** e **Fornitori**
    - **Quando si usa:** per seguire incassi e pagamenti.

---

## A cosa serve

Ogni lunedì apri la scheda **Clienti**, premi la fascia **Scadute** e chiami chi è in ritardo.

## Prima di cominciare

- Le scadenze nascono di norma dai documenti, compresi quelli emessi dal [conto](../front-office/conto-e-partenza.md) e dalle [rate dei contratti](../front-office/contratto-rate.md), e dai movimenti contabili; puoi anche inserirle a mano.

## La schermata

![Scadenze](../assets/img/adempimenti/scadenze.png)

- Le schede **Clienti** e **Fornitori**.
- I comandi, la ricerca e l'imbuto dei filtri.
- Le fasce con gli importi per periodo: un clic filtra l'elenco.
- La griglia.
- In basso la legenda e il numero di scadenze con il **Totale** di tutte quelle filtrate.

All'apertura vedi tutte le scadenze ancora aperte.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| Fasce | **Scadute**, **Entro 30 giorni**, **31–60 giorni**, **61–90 giorni**, **Oltre 90 giorni**. Se cambi la data o lo stato, la prima diventa *Prima del &lt;data&gt;*. |
| **Fasce a partire dal** | La data da cui si contano le fasce. |
| **Data Iniziale**, **Data Finale** | Periodo di scadenza. |
| **Stato** | TUTTE, DA INCASSARE, INCASSATE (per i fornitori TUTTE, NON PAGATE, PAGATE). |
| **Sezione** | Bloccata se il tuo utente è legato a una sezione. |
| **Cliente** / **Fornitore**, **Destinazione**, **Agente** | Limitano l'elenco. |
| Colonna **Stato** | *Scaduta*, *Entro 30 giorni*, *Da scadere*, *Incassata* o *Pagata*. |
| Importi in rosso | Importi negativi (note di credito). |
| Righe barrate | Già incassate o pagate. |

Le colonne Sez., Destinazione e Agente si vedono solo sugli schermi larghi.

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Nuova** | Inserisce una [scadenza](scadenza.md). |
| **Modifica** (o doppio clic) | Apre la scadenza. |
| **Incassa** / **Paga** | Registra l'incasso o il pagamento; su una scadenza già chiusa lo annulla. |
| **Elimina** | Cancella la scadenza (solo amministratore). |
| **Distinte** | Apre le [distinte](distinte.md). |
| **Stampe** | Apre le [stampe dello scadenzario](stampe-scadenziario.md). |
| **Bollettino** | Stampa il bollettino di conto corrente (solo clienti). |
| **Elimina chiuse** | Apre [Elimina scadenze](elimina-scadenze.md). |

## Come si fa

### Incassare o pagare una scadenza

1. Clicca la scadenza.
2. Premi **Incassa** (o **Paga**): si apre la finestra **Incasso Scadenza** (o **Pagamento Scadenza**).
3. Controlla i dati e la **Data Incasso** (o **Data Pagamento**), che propone la data della scadenza, oppure oggi se la scadenza è futura. Se scegli una data
   che deve ancora venire, il programma chiede conferma.
4. Premi **Incassa** (o **Paga**): la scadenza risulta chiusa, e nascono la sua [distinta](distinte.md) e il movimento di Prima Nota. Il messaggio ne dice i numeri.

La scadenza di una ricevuta o di uno scontrino si chiude come [in una distinta](distinte.md): la Prima Nota usa la causale degli incassi della
[ditta](../configurazione/ditte.md) e, al posto del conto del cliente, chiude quello su cui la ricevuta è contabilizzata, di solito i *crediti da
ricevute fiscali*.

Per incassare più scadenze insieme, o solo in parte, usa le [distinte](distinte.md).

### Annullare un incasso

1. Scegli lo stato **INCASSATE** e clicca la scadenza.
2. Premi **Incassa**.
3. Conferma con **Annulla l'incasso**: la scadenza torna aperta. Se veniva da un documento, ora il documento si può annullare o eliminare.

Con la scadenza si eliminano anche la distinta e il movimento di Prima Nota che **Incassa** aveva creato: la conferma ne dice i
numeri. Può farlo chi può incassare, non serve essere amministratore.

Se il documento della scadenza è stato annullato, la scadenza non torna aperta: sparisce, come quelle aperte quando annulli un documento.
La conferma lo dice.

Se la scadenza è in una [distinta](distinte.md) fatta dalle distinte, o insieme ad altre scadenze, da qui non si riapre: un
amministratore deve eliminare la distinta.

!!! note "Incassi senza distinta"

    Quelli registrati prima di questa versione, o dal programma per Windows, non hanno la distinta: la scadenza torna aperta ma il
    movimento di Prima Nota resta, e se non vale più va eliminato a mano. Se lo lasci e incassi di nuovo, la finestra ti dice che c'è
    già: la scadenza si chiude con quello e non se ne registra un altro.

!!! note "Scadenza riaperta dal programma per Windows"

    Facile e HotWin riaprono la scadenza ma lasciano la distinta e il movimento di Prima Nota. Se la incassi di nuovo la finestra lo dice: si
    chiude con quella distinta, alla sua data, e non si registra un altro incasso. Se l'incasso non vale più, dopo annullalo da qui.

### Incassare una scadenza tornata insoluta

Se la scadenza è chiusa con **Incassa**, annulla l'incasso e, quando arrivano i soldi, incassala di nuovo: il primo incasso sparisce
dalla Prima Nota, quindi l'insoluto non va registrato.

Se invece è aperta ma il primo incasso è ancora in Prima Nota, e vuoi tenerlo:

1. Registra l'insoluto in Prima Nota.
2. Nella scheda della scadenza spunta **Insoluto** e salva.
3. Premi **Incassa**: nascono una distinta e un movimento nuovi, e quelli del primo incasso restano.

Vale anche se la metti in una [distinta](distinte.md). Il secondo incasso si registra una volta sola: se
la scadenza torna insoluta ancora, non segnare **Insoluto** un'altra volta.
Se è aperta, chiudila con **Incassa**, che non scrive niente di nuovo; poi annulla il secondo incasso e, quando arrivano i soldi,
incassala di nuovo. Se il secondo incasso è in una distinta fatta a mano, un amministratore deve prima eliminarla.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegli prima una scadenza dall’elenco* | Nessuna riga scelta. | Clicca la riga. |
| *&lt;cosa manca&gt; Completa la scadenza dalla scheda.* | La scadenza è incompleta. | Aprila e completala. |
| *La data dell'incasso non appartiene all'esercizio in uso.* (o *del pagamento*) | Data fuori esercizio. | Cambia data. |
| *Annullare l'incasso?* Se il movimento non c'è: *In Prima Nota non risulta il suo movimento: non c’è altro da togliere.* Se il documento è annullato: *La scadenza &lt;n&gt; sparisce, perché il suo documento è annullato.* | La scadenza è già incassata. | Conferma solo se vuoi riaprirla. |
| *La scadenza n. &lt;n&gt; è incassata con la distinta di incasso n. &lt;n&gt; del &lt;data&gt;: per riaprirla va eliminata la distinta, e può farlo solo un amministratore, dalle distinte di incasso* (o *è pagata con la distinta di pagamento …*) | La scadenza è stata chiusa da una distinta fatta dalle distinte, o che ha altre scadenze. Non è cambiato niente. | Un amministratore elimina la [distinta](distinte.md): le sue scadenze tornano tutte aperte e il suo movimento di Prima Nota si cancella. |
| *Il &lt;data&gt; deve ancora venire: distinta e Prima Nota avrebbero quella data. Vuoi registrare lo stesso?* | La data scelta è futura. | **Registra lo stesso** solo se la data è giusta. |
| *La scadenza n. &lt;n&gt; è già stata incassata da un altro utente o in un'altra finestra: aggiorna l'elenco* (o *pagata*) / *L'incasso della scadenza n. &lt;n&gt; è già stato annullato da un altro utente o in un'altra finestra: aggiorna l'elenco* (o *Il pagamento*) | Un collega l'ha fatto un attimo prima. Non è stato registrato niente. | Aggiorna l'elenco. |
| *Il record è stato modificato da un altro nodo della rete.* | Un collega ha appena cambiato la stessa scadenza. Non è stato registrato niente. | Rileggi l'elenco e controlla la scadenza prima di riprovare. |
| *Eliminare la scadenza &lt;n&gt;?* Se era incassata: *Il movimento di Prima Nota n. &lt;n&gt; del &lt;data&gt; resta: se non vale più, prima annulla l'incasso, che lo toglie.* (o *va eliminato a mano.*) | Conferma di **Elimina**. | Premi **Elimina** se sei sicuro. |
| *La ricevuta &lt;numero&gt; del &lt;anno&gt; non si è potuta leggere nell'archivio del suo esercizio: l'incasso è andato sul conto del cliente. Se era contabilizzata su un altro conto, chiudilo con un movimento di Prima Nota.* (o *Le ricevute …*, se sono più di una) | L'archivio di quell'esercizio non c'è più, non si apre o non contiene la ricevuta. L'incasso è registrato lo stesso. | Se la ricevuta era sui *crediti da ricevute*, spostaci l'avere con un movimento di Prima Nota. |
| *Causale Contabile Incassi non Impostata o non Valida.* / *Causale Contabile Pagamenti non Impostata o non Valida.* | Manca la causale nella ditta. | Impostala nella [ditta](../configurazione/ditte.md). |

## Note

- Eliminando una scadenza incassata il movimento di Prima Nota resta: la conferma ne dice il numero, perché dopo dalla scadenza non si legge più. Se non vale più, annulla prima l'incasso.
- Se un documento è stato incassato all'emissione in più scadenze, annullando l'incasso di una tornano aperte tutte: la conferma lo dice.

## Vedi anche

- [Scheda di una scadenza](scadenza.md)
- [Distinte](distinte.md)
- [Scheda cliente](scheda-cliente.md)
