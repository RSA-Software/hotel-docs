---
title: Passare da HotWin
description: Come avviene il passaggio da HotWin, il programma desktop, a Facile Hotel - che cosa arriva, che cosa controllare e quando HotWin si chiude.
---

# Passare da HotWin

**HotWin** è il programma desktop che Facile Hotel sostituisce. Il passaggio si prepara insieme all'assistenza e si
conclude quando attivi il primo listino nuovo.

!!! warning "Da un certo punto non si torna indietro"
    Dal momento in cui la ditta ha un listino **Attivo** in [Listini nuovi](../configurazione/listini-nuovi.md) o in
    [Listino piazzole](../configurazione/listino-piazzole.md), si apre solo da Facile Hotel. HotWin rifiuta di aprirla e di importarci dati.

## Come avviene

L'importazione si fa **una volta sola, il giorno del passaggio**. La esegue l'assistenza: in Facile Hotel non c'è un
comando per farla.

1. Scegli con l'assistenza il giorno del passaggio, meglio se con poche partenze e pochi arrivi.
2. Quel giorno chiudi HotWin su tutti i computer: quello che ci scrivi dopo **non** arriva in Facile Hotel.
3. L'assistenza importa gli archivi: camere, prenotazioni, arrivi, ospiti, agenzie, documenti e listini.
4. Controlli i dati importati, soprattutto i listini, le prenotazioni e gli ospiti in casa.
5. Attivi il listino: da quel momento lavori solo con Facile Hotel.

!!! warning "Dopo l'importazione non usare più HotWin"
    I dati inseriti in HotWin dopo l'importazione non si recuperano: andrebbero riscritti a mano in Facile Hotel.

Se gestisci più ditte, il passaggio si fa una ditta per volta.

## I listini

I listini di HotWin arrivano in **Listini nuovi** già convertiti e **In preparazione**: finché restano così non chiudono
HotWin. Conservano il modo di calcolare di HotWin, quindi i prezzi devono risultare gli stessi.

Prima di attivarli:

1. Apri **Listini ▸ Listini nuovi** e scegli il listino.
2. Controlla che non ci siano giorni senza prezzo nel periodo in cui sei aperto.
3. In **Quanto costa?** rifai il conto di alcune prenotazioni che conosci e confronta il totale.
4. Controlla con l'assistenza i prezzi a zero: in HotWin uno zero poteva voler dire gratis oppure non in vendita, e il
   programma non può saperlo.
5. Quando tutto torna, metti lo stato **Attivo** e salva: compare la domanda *Attivare il primo listino?*.
6. Premi **Attiva**: da ora la ditta si usa solo da Facile Hotel.

Le prenotazioni già prese e gli ospiti in casa mantengono il prezzo pattuito: cambia solo se lo ricalcoli tu.

Per il campeggio i listini sono due: le [prenotazioni in piazzola](../front-office/prenotazione-piazzola.md) usano il
[Listino piazzole](../configurazione/listino-piazzole.md), il conto degli arrivi ancora il
[Listino camping](../configurazione/listino-camping.md). Attenzione: **attivarne uno** chiude HotWin anche per
l'hotel.

## Se HotWin non si apre più

> *La ditta &lt;numero&gt; usa i listini di Facile Hotel: si apre solo da lì. HotWin non può aprirla né importarci dati.*

Il messaggio è normale dopo il passaggio: chi lo vede deve entrare in Facile Hotel. Se un listino è stato attivato per
sbaglio, avvisa subito l'assistenza, prima di registrare altro.

## Se HotWin rifiuta il numero di una camera

Se prima del passaggio usi ancora HotWin su PostgreSQL, salvando una camera puoi leggere:

> *Nel settore &lt;settore&gt; c'è già una camera con il numero &lt;numero&gt;.*

Hai cambiato settore a una camera, ma lì quel numero è già usato. Lascia il settore di prima, oppure cambia il numero
all'altra camera da [Camere e tipologie](../configurazione/camere-e-tipologie.md) di Facile Hotel.

> *Il numero &lt;numero&gt; è già usato dalla camera &lt;descrizione&gt;: scegli un altro codice.*

Stai creando una camera con il numero di un'altra, a cui il numero è stato cambiato. Scegli un codice diverso.

## I contratti stagionali e HotWin

Se prima del passaggio lavori con tutti e due i programmi, i [contratti stagionali](../front-office/contratti-stagionali.md) si scrivono, si cambiano e si fatturano **solo in Facile Hotel**. HotWin li rispetta:

- la piazzola risulta occupata, anche dopo la **Ricostruzione Tableau**;
- non la sposta: *Il 20/08/2026 «P14» è occupata da un contratto stagionale. La piazzola si cambia dal contratto, in Facile Hotel. Non è stato
  spostato niente.*;
- non modifica e non elimina l'arrivo collegato al contratto;
- fattura gli extra, ma non le rate.

> *Le rate di un contratto stagionale si fatturano solo da Facile Hotel, dal contratto.*

Le righe delle rate si vedono fra gli addebiti di HotWin, e **Seleziona tutto** le prende. Togli la scelta da quelle elencate nel messaggio e
riprova: fino ad allora nel documento non entra nessun addebito.

HotWin va aggiornato su **tutti** i computer prima di attivare il primo contratto: una versione vecchia, con
**Ricostruzione Tableau**, cancella le notti dei contratti e la piazzola sembra libera.

## Che cosa cambia per chi lavora

| In HotWin | In Facile Hotel |
| --- | --- |
| Il programma è installato sul computer | Si apre dal browser, con il proprio utente: vedi [Accesso](accesso.md) |
| Listini divisi per stagionalità | [Listini nuovi](../configurazione/listini-nuovi.md): prezzi e regole insieme, con la prova del costo |
| Una prenotazione per ogni camera | Anche una [prenotazione con più camere](../front-office/prenotazione-piu-camere.md), con un solo conto |

I colleghi trovano le stesse funzioni con nomi simili: per orientarsi bastano [La finestra di lavoro](finestra-di-lavoro.md)
e [Una giornata in hotel](una-giornata.md).
