---
title: Arrivo in piazzola
description: "Check-in in piazzola, con o senza prenotazione: persone, mezzo, voci in più, prezzo e uscita in ritardo."
percorso: Arrivi ▸ Arrivi ▸ Nuovo in piazzola
pagina: ArriviEdit.vue
---

# Arrivo in piazzola

Il check-in di chi arriva in campeggio. La scheda è la stessa dell'[arrivo in camera](arrivo.md): qui trovi solo quello che cambia.

!!! info "In sintesi"

    - **Dove si trova:** Arrivi ▸ **Arrivi**, con **Nuovo in piazzola**; oppure **Check-in** su una prenotazione in piazzola
    - **Quando si usa:** quando l'ospite entra in campeggio, e per le modifiche durante il soggiorno

---

## A cosa serve

La famiglia Ferrari ha prenotato la piazzola C5 per due adulti, ma arriva con un ragazzo in più. Premi **Check-in**, aggiungi il ragazzo e confermi: il programma mostra il prezzo pattuito e quello rifatto, e scegli tu quale vale.

## Prima di cominciare

- Le piazzole devono esistere, nel settore campeggio: [Camere e tipologie](../configurazione/camere-e-tipologie.md).
- Serve un [Listino piazzole](../configurazione/listino-piazzole.md) attivo per quelle date.
- Una prenotazione senza numero di piazzola si completa al check-in: la piazzola la scegli qui.

## La schermata

![L'arrivo in piazzola, con mezzo, voci in più e prezzo](../assets/img/front-office/arrivo-piazzola.png)

Le pagine a destra sono quelle dell'arrivo in camera. Cambiano queste:

- **Generale**: soggiorno, categoria e piazzola, mezzo, persone, voci **In più** e il riquadro **Prezzo**, come nella [prenotazione in piazzola](prenotazione-piazzola.md).
- **Contatore**: le letture della corrente. C'è dopo il check-in: vedi [Contatore della corrente](contatore-corrente.md).

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Categoria**, **Piazzola** | Dove va l'ospite. Al check-in il numero della piazzola è obbligatorio |
| Mezzo, lunghezza | Servono a controllare che la piazzola sia adatta |
| Adulti, ragazzi, bambini, infant | Le persone. Contano le fasce d'età del listino |
| **In più** | Le voci del listino: auto, cane, corrente e così via |
| **Prezzo** | Senza prenotazione si calcola mentre scrivi. Con la prenotazione è il prezzo pattuito |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Conferma check-in** (++f2++) | Registra l'arrivo |
| **Salva** (++f2++) | Salva le modifiche a un arrivo già registrato |
| **Apri il contratto** | Compare se l'arrivo è una presenza di un contratto: vedi le Note |

## Come si fa

### Registrare chi ha prenotato

1. Premi **Check-in** sulla prenotazione, da [Arrivi da prenotazione](arrivi-da-prenotazione.md), dalla [Situazione del giorno](situazione-del-giorno.md) o dal [Tableau](tableau.md).
2. Controlla piazzola, persone e mezzo.
3. Completa le schedine in *Ospiti e schedine*.
4. Premi **Conferma check-in**.
5. Se persone o piazzola non sono quelle prenotate e il prezzo cambia, scegli fra i due totali: quello pattuito o quello rifatto.

### Registrare chi arriva senza prenotazione

1. Da [Arrivi](arrivi.md) premi **Nuovo in piazzola**.
2. Scrivi le date e scegli categoria e piazzola.
3. Scrivi mezzo, persone e voci **In più**: il riquadro **Prezzo** si aggiorna da solo.
4. Scegli l'ospite e completa le schedine.
5. Premi **Conferma check-in**: la piazzola risulta occupata.

### Allungare o accorciare il soggiorno

1. Cambia la **Partenza**.
2. Premi **Salva**.
3. Se i totali sono due scegli quale vale. Il conto si rifà sulle notti rimaste.

### Registrare un'uscita in ritardo

Se il listino ha un'ora di partenza e la voce della partenza tardiva, il programma se ne accorge quando registri il check-out il giorno della partenza.

1. Registra il check-out dal [conto](conto-e-partenza.md) o dalla scheda dell'arrivo.
2. Si apre *Uscita dopo le &lt;ora&gt;*, con le ore passate. Un'ora iniziata conta per intera.
3. In **Partenza tardiva** scegli **Addebita**, con voce e importo, oppure **Non addebitare**.
4. Premi **Registra**. Se invece annulli, il check-out non si registra.

Se poi correggi il check-out e l'uscita torna in orario, l'addebito si toglie da solo. Con **Conto manuale** la domanda non compare.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Scegli il numero della piazzola.* / *Scegli la categoria della piazzola.* | Manca un dato | Compila il campo |
| *Questo alloggio non ha ancora un nome: scegli l’ospite che arriva.* | La prenotazione di gruppo non dice chi occupa la piazzola | Scegli l'ospite |
| *Indica almeno una persona* | Le persone sono a zero | Scrivi quante sono |
| *Registrare lo stesso?* | La piazzola non è adatta, o quella categoria è al completo: il motivo è nel messaggio | **Sì, procedi** solo se sai come sistemarti |
| *Il prezzo è passato da &lt;importo&gt; a &lt;importo&gt;* | Hai scelto il prezzo rifatto | Nulla: è una conferma |
| *Il listino resta &lt;codice&gt; &lt;stagione&gt;, quello del prezzo tenuto* | Hai tenuto il prezzo pattuito | Nulla |
| *La prenotazione n. &lt;n&gt;/&lt;anno&gt; non ha il dettaglio del suo prezzo: aprila e usa «Ricalcola», o «Conto manuale», poi registra l'arrivo* | È una prenotazione vecchia | Apri la [prenotazione](prenotazione-piazzola.md) e fai come dice il messaggio |
| *La prenotazione n. &lt;n&gt;/&lt;anno&gt; è di una piazzola: per darle una camera cambiala prima nella prenotazione* | Al check-in non si passa da piazzola a camera, o il contrario | Cambia l'alloggio nella prenotazione, poi fai il check-in |
| *L'arrivo è in piazzola: qui si può scegliere solo un'altra piazzola* | Hai scelto una camera | Usa [Trasferimento ospiti](trasferimento-ospiti.md) |
| *Questo arrivo è già registrato: è il n. &lt;n&gt;/&lt;anno&gt; …* | Il check-in è partito due volte | Apri l'arrivo indicato |
| *Il check-out è oltre le &lt;ora&gt;, ma la partenza tardiva non si può calcolare: &lt;motivo&gt;* | Il listino non è completo. Il check-out è registrato | Se va pagata, aggiungila con **Addebito** nel conto |
| *La partenza non è più oltre l'ora prevista: l'addebito della partenza tardiva è stato tolto* | Hai corretto il check-out | Nulla |
| *La piazzola &lt;numero&gt; resta impegnata fino al &lt;data&gt;: se vuoi assegnare l'alloggio prima, anticipa la partenza di questo arrivo* | L'ospite è uscito prima della partenza prevista | Per darla ad altri porta la **Partenza** al giorno dell'uscita |
| *Questo arrivo si cambia dal contratto n. &lt;n&gt;/&lt;anno&gt;: da qui si salvano solo i dati degli ospiti.* | È una presenza di un contratto | Premi **Apri il contratto** |

## Note

- Gli arrivi registrati con [Arrivi camping](arrivi-camping.md) restano in quella schermata: hanno il listino di prima.
- L'ora di partenza è quella del listino di oggi; l'importo viene dal listino con cui è stato fatto il prezzo. Una percentuale si calcola sull'ultima notte pattuita.
- Chi esce prima della partenza prevista compare fra i partiti del giorno in cui è uscito davvero.
- Le presenze di un contratto stagionale si registrano dal contratto: vedi [Presenze di un contratto](contratto-presenze.md).

## Vedi anche

- [Scheda dell'arrivo](arrivo.md)
- [Prenotare una piazzola](prenotazione-piazzola.md)
- [Contatore della corrente](contatore-corrente.md)
- [Conto e partenza](conto-e-partenza.md)
- [Trasferimento ospiti](trasferimento-ospiti.md)
