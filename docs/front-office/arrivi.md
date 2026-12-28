---
title: Arrivi
description: "L'elenco degli arrivi registrati nell'ultimo mese, con la ricerca e l'apertura della scheda."
percorso: Arrivi ▸ Arrivi
pagina: ArriviView.vue
---

# Arrivi

L'elenco degli ospiti arrivati di recente, in camera e in piazzola. Da qui apri la scheda di un arrivo o ne registri uno nuovo.

!!! info "In sintesi"

    - **Dove si trova:** Arrivi ▸ **Arrivi**
    - **Quando si usa:** quando devi ritrovare un arrivo registrato o fare il check-in di chi si presenta senza prenotazione

---

## A cosa serve

Un ospite chiede di correggere il numero del documento dato ieri al ricevimento. Scrivi il suo cognome nella ricerca,
fai doppio clic sulla riga e sei nella sua scheda. Se invece alla porta c'è una coppia senza prenotazione, premi
**Nuovo** e registri il check-in.

Per chi ha già prenotato è più comodo partire da [Arrivi da prenotazione](arrivi-da-prenotazione.md): i dati arrivano già compilati.

## Prima di cominciare

- Le camere devono esistere: si creano in [Camere e tipologie](../configurazione/camere-e-tipologie.md).

## La schermata

![Arrivi](../assets/img/front-office/arrivi.png)

- **Barra in alto**: la ricerca e i comandi.
- **Elenco**: un arrivo per riga, i più recenti in alto. Clicca sull'intestazione di una colonna per ordinare.
- **Piede**: quanti arrivi sono elencati e in quale periodo, quanti ospiti sono ancora in casa e quanti sono partiti
  (*&lt;n&gt; arrivi dal &lt;data&gt; al &lt;data&gt; · &lt;n&gt; in casa · &lt;n&gt; partiti*).

L'elenco comprende gli arrivi degli ultimi 30 giorni e quelli di domani.
Si aggiorna da solo ogni volta che torni sulla schermata.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Num.** | numero dell'arrivo |
| **Camera** | la camera (*101*), la piazzola (*P 2*) o l'alloggio del villaggio con la sua sigla (*B 101*) |
| **Ospite** | l'ospite a cui è intestato l'arrivo |
| **Arrivo**, **Partenza**, **Notti** | periodo del soggiorno |
| **Persone** | adulti, ragazzi e bambini; gli infant non sono contati |
| **Trattamento** | il trattamento registrato |
| **Agenzia** | l'agenzia che paga, con il suo colore |
| **Stato** | in casa o partito |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | rilegge gli arrivi |
| **Nuovo** | registra un arrivo in camera: apre la [Scheda dell'arrivo](arrivo.md) vuota |
| **Nuovo in piazzola** | registra un [arrivo in piazzola](arrivo-piazzola.md) |
| **Modifica** | apre l'arrivo scelto; è attivo quando una riga è selezionata |

## Come si fa

### Aprire un arrivo

1. Scrivi nella ricerca una parte del nome dell'ospite.
2. Fai doppio clic sulla riga.
3. Si apre la scheda dell'arrivo; per un arrivo in piazzola si apre la scheda camping.

### Cercare per camera

1. Scrivi nella ricerca il numero: *101* trova la camera 101 e il bungalow 101.
2. Per averne uno solo aggiungi la sigla o il nome: *b 101*, *b101* o *bungalow 101*; per una piazzola *p 2* o *piazzola 2*.

### Registrare un arrivo senza prenotazione

1. Premi **Nuovo**.
2. Compila la scheda come spiegato in [Scheda dell'arrivo](arrivo.md).
3. Premi **Conferma check-in**: la scheda mostra il numero dell'arrivo e lo stato **In casa**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun arrivo negli ultimi 30 giorni: usa Nuovo per registrarne uno.* | nel periodo non ci sono arrivi | premi **Nuovo**, oppure cerca un soggiorno più vecchio dal [Tableau](tableau.md) |
| *Non è stato possibile leggere gli arrivi dal servizio.* | il programma non ha ricevuto risposta | premi **Aggiorna**; se si ripete, avvisa l'assistenza |
| *Elenco non aggiornato: &lt;motivo&gt;* | la rilettura non è riuscita: vedi le righe di prima | premi **Aggiorna** accanto al messaggio |

## Note

- Gli arrivi più vecchi di 30 giorni non compaiono in questo elenco, anche se l'ospite è ancora in casa: cercali nel [Tableau](tableau.md).

## Vedi anche

- [Scheda dell'arrivo](arrivo.md)
- [Arrivi da prenotazione](arrivi-da-prenotazione.md)
- [Arrivo in piazzola](arrivo-piazzola.md)
- [Arrivi camping](arrivi-camping.md)
- [Arrivi e partenze](arrivi-e-partenze.md)
