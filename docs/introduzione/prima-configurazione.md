---
title: Prima configurazione
description: Che cosa compilare, e in che ordine, prima di prendere la prima prenotazione con Facile Hotel.
---

# Prima configurazione

Ogni archivio si appoggia a quelli compilati prima: le camere vogliono la tipologia, il listino vuole camere e
trattamenti, i portali vogliono un listino. Segui l'ordine di questa pagina.

Se arrivi da HotWin gran parte di questi dati c'è già: leggi prima [Passare da HotWin](passare-da-hotwin.md), poi usa
questa pagina per controllarli.

| Passo | Dove | Che cosa ottieni |
| --- | --- | --- |
| 1 | [Ditte](../configurazione/ditte.md) | I dati che finiscono su documenti e comunicazioni |
| 2 | [Camere e tipologie](../configurazione/camere-e-tipologie.md) | Il tableau con le tue camere |
| 3 | [Trattamenti](../configurazione/trattamenti.md) | Che cosa è compreso nel soggiorno |
| 4 | [Listini nuovi](../configurazione/listini-nuovi.md) | I prezzi |
| 5 | [Agenzie](../configurazione/agenzie.md) | Commissioni e allotment |
| 6 | [Portali](../front-office/portali.md) | Prenotazioni e disponibilità dai siti di vendita |
| 7 | [Strutture e accessi](../configurazione/strutture-e-accessi.md) | L'invio a questura e osservatorio turistico |
| 8 | [Utenti](../configurazione/utenti.md) | L'accesso per i colleghi |

## 1. La ditta

1. Apri **Archivi ▸ Ditte** e fai doppio clic sulla tua ditta.
2. In **Generale** controlla ragione sociale, partita IVA e indirizzo.
3. In **Parametri Hotel**, riquadro **Struttura**, scegli tipologia e stelle e scrivi il codice della struttura.
4. In **Imposta di Soggiorno** scrivi il periodo in cui si applica.
5. In **IVA e Banca** scegli le aliquote per i clienti e per le agenzie.
6. Premi ++f2++: la ditta è salvata.

In **Parametri Hotel** ci sono anche il **Trattamento**, il **Listino** e la **Stagionalità** della ditta: tornaci dopo
il passo 4, quando esistono.

Trattamento e listino entrano da soli nelle prenotazioni in cui non li scrivi. La stagione invece la sceglie il
programma: è quella del listino attivo che comprende il giorno d'arrivo.

## 2. Le tipologie e le camere

1. Apri **Struttura ▸ Camere e tipologie**.
2. Crea una tipologia per ogni tipo di camera che vendi, per esempio matrimoniale o tripla, con **Nuova tipologia**.
3. In ogni tipologia indica quanti ospiti può accogliere e i dati della tassa di soggiorno.
4. Crea le camere, assegnando a ciascuna la sua tipologia.
5. Se hai un campeggio, apri la scheda **Campeggio**, crea le categorie e poi le piazzole con **Crea in blocco**.
6. Apri il [Tableau](../front-office/tableau.md): vedi una riga per ogni camera, raggruppate per tipologia.

Una camera chiusa per lavori si segna fuori servizio: resta nell'archivio ma non si vende.

## 3. I trattamenti

Il trattamento dice che cosa comprende il soggiorno: solo pernottamento, colazione, mezza pensione e così via. Per
ciascuno indichi i pasti compresi, da cui dipendono i coperti della
[Situazione ristorante](../front-office/situazione-ristorante.md).

Aprili da **Listini ▸ Trattamenti**. Se vendi servizi extra, compila anche
[Voci di addebito](../configurazione/voci-di-addebito.md) e [Supplementi](../configurazione/supplementi.md).

## 4. Il listino

È il passo che chiede più attenzione. Se è il primo che fai, leggi prima
[Dal listino stampato al programma](../configurazione/listini-passo-passo.md).

1. Apri **Listini ▸ Listini nuovi**.
2. Premi **Crea il primo listino**.
3. Alla domanda *Che struttura hai?* scegli **Villaggio**, **Hotel**, **B&B** o **Agriturismo**. Con **Agriturismo** il
   programma chiede anche *Fai anche da mangiare?*. Le risposte servono solo a partire dalla schermata più adatta.
4. In *Da cosa partiamo?* scrivi nome, stagione e codice, scegli la camera che vendi di più e il trattamento più
   richiesto, e indica se il prezzo è a persona o per alloggio, a notte o a settimana.
5. Premi **Continua** e scrivi i prezzi: le altre camere si calcolano per differenza.
6. In **Quanto costa?** prova qualche soggiorno e confronta il totale con quello che ti aspetti.
7. Premi ++f2++: il listino è salvato e resta **In preparazione**.
8. Quando i prezzi sono giusti cambia lo stato in **Attivo** e salva di nuovo.

!!! warning "Il primo listino attivo chiude HotWin"
    Quando attivi il primo listino, HotWin non apre più la ditta. Se lo usi ancora, leggi prima
    [Passare da HotWin](passare-da-hotwin.md).

Le strutture con piazzole compilano anche il [Listino piazzole](../configurazione/listino-piazzole.md): fa il prezzo di
prenotazioni e arrivi. Controlla che le categorie delle piazzole abbiano l'imposta di soggiorno, se il tuo Comune la
chiede: senza, il programma non la addebita.

## 5. Le agenzie

Apri **Agenzie ▸ Agenzie** e crea una scheda per ogni agenzia o portale che ti manda clienti, con la commissione, il
listino e i colori con cui vuoi vederla nel tableau.

Se riservi camere a un'agenzia, usa [Allotment](../configurazione/allotment.md) per un numero di camere di una
tipologia, oppure [Camere su allotment](../configurazione/camere-su-allotment.md) per camere precise.

## 6. I portali

Le prenotazioni dei siti di vendita arrivano attraverso WuBook, il channel manager.

1. Apri **Prenotazioni ▸ Portali**, premi **Collegamento…** e scrivi il codice della struttura e il token che ti ha dato
   WuBook. Il programma li prova e, se sono giusti, il riquadro **Collegamento** diventa *Attivo con WuBook*.
2. Nella scheda **Camere** abbina ogni tipologia alla sua camera di WuBook.
3. Nella scheda **Trattamenti** abbina i trattamenti dei portali ai tuoi.
4. Nella scheda **Portali** lega ogni portale alla sua agenzia.
5. Nella scheda **Prezzi** scegli il listino e guarda l'**Anteprima…**.
6. Premi **Accendi invio**: da qui in poi i prezzi del listino vanno su WuBook.

!!! warning "Accendi l'invio solo dopo aver controllato l'anteprima"
    I prezzi del programma prendono il posto di quelli scritti a mano su WuBook, e un giorno senza prezzo viene chiuso
    alla vendita.

## 7. Questura e ISTAT

1. Apri **Struttura ▸ Strutture e accessi**.
2. In **Alloggiati Web** scrivi le credenziali della struttura. La WSKEY si genera sul portale della Polizia.
3. In **Osservatorio turistico** scegli la zona e scrivi l'utenza rilasciata per i programmi gestionali.
4. Se hai più strutture con un proprio CIN, aggiungile e assegna a ciascuna le sue camere.
5. Apri **Questura e ISTAT ▸ Invii ai portali** e premi **Aggiorna**: vedi lo stato di ogni struttura.

La struttura principale usa i dati della ditta. In [Invii ai portali](../adempimenti/invii-ai-portali.md) leggi se
l'invio è automatico o va fatto a mano.

## 8. Gli utenti

1. Apri **Utenti ▸ Gruppi utenti** e crea i gruppi, per esempio ricevimento e amministrazione.
2. Apri **Utenti ▸ Permessi**, scegli il gruppo e spunta che cosa può fare in ogni schermata. A chi cura camere e tabelle
   dai la **Modifica** su *STRUTTURA DELL'HOTEL*.
3. Apri **Utenti ▸ Utenti** e crea un utente per ogni persona, con il suo gruppo e l'email.
4. Spunta **Abilita Accesso Web**: senza questa spunta l'utente non entra.
5. Fai provare l'accesso a un collega: vede solo le voci permesse al suo gruppo.

Dai a ciascuno il suo utente: così si sa chi ha fatto un'operazione, e preferiti e password restano personali.

## La prova finale

Prima di cominciare davvero prova un giro completo: una prenotazione, il check-in, un addebito e il conto. La sequenza è
in [Una giornata in hotel](una-giornata.md).
