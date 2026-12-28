---
title: Riepilogo fatture e ricevute
description: "Elenco e totali di fatture o ricevute di un periodo, da stampare o esportare."
percorso: Doc. Fiscali ▸ Riepilogo fatture e ricevute
pagina: RiepilogoDocumenti.vue
---

# Riepilogo fatture e ricevute

Mostra i documenti di un periodo con imponibile, IVA e totale.

!!! info "In sintesi"

    - **Dove si trova:** Doc. Fiscali ▸ Riepilogo fatture e ricevute
    - **Quando si usa:** a fine mese o quando serve il quadro di quanto è stato emesso.

---

## A cosa serve

A fine mese scegli **Ricevute**, indichi il primo e l'ultimo giorno e stampi il riepilogo per il commercialista.

## Prima di cominciare

*Nessun prerequisito.*

## La schermata

![Riepilogo fatture e ricevute](../assets/img/adempimenti/riepilogo.png)

Le scelte, la griglia dei documenti e il riquadro dei totali.

## Campi e indicatori

| Elemento | Descrizione |
|---|---|
| **Fatture** / **Ricevute** | Il tipo di documento. |
| **Dal**, **Al** | Il periodo, obbligatorio; all'apertura è l'intero esercizio. |
| **Registro** | Un carattere; propone quello della ditta. |
| **Dal numero**, **Al numero** | Vuoti valgono *Primo* e *Ultimo*. |
| **Note di credito** / **CNP** | **Comprese**, **Escluse**, **Solo queste**. |
| **Cliente**, **Agenzia** | Limitano l'elenco; puoi anche escluderli (**Tutti tranne questo**, **Tutte tranne questa**). |
| **Stampa i dati anagrafici** | Aggiunge i dati anagrafici alla stampa. |
| Colonne | Numero, Data, Intestatario, Nota (*Non emessa*, *Annullata*, *Nota di credito*, *CNP*), Imponibile, IVA, Totale. |
| Totali | **Documenti**, **Note di credito** o **CNP**, **Imponibile**, **IVA**, **Totale**. I non emessi o annullati restano fuori dai totali. |

## Pulsanti e comandi

| Comando | Effetto |
|---|---|
| **Aggiorna** | Rilegge i documenti. |
| **Excel** | Esporta l'elenco. |
| **Stampa il riepilogo** | Produce la stampa. |
| Doppio clic sulla riga | Apre il [documento](documento.md). |

## Come si fa

### Stampare il riepilogo di un mese

1. Scegli **Fatture** o **Ricevute**.
2. Indica **Dal** e **Al**.
3. Controlla **Registro** e le altre scelte.
4. Premi **Stampa il riepilogo**: compare la stampa.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indica il periodo: la fine non può venire prima dell’inizio.* | Periodo mancante o rovesciato. | Correggi le date. |
| *«&lt;testo&gt;» non è stato riconosciuto: cercalo con F4, oppure svuota il campo.* | Il cliente o l'agenzia non è in archivio. L'elenco resta vuoto e non si stampa niente. | Scegli con ++f4++, o svuota il campo per averli tutti. |
| *Indica la data iniziale.* | Manca **Dal**. | Compilalo. |
| *La data finale è prima di quella iniziale.* | Date invertite. | Correggile. |
| *Niente nel registro &lt;registro&gt; con queste scelte: ci sono documenti nel registro &lt;altro&gt;.* | Registro diverso. | Cambia **Registro**. |
| *Nessun documento con queste scelte.* | Nessun risultato. | Allarga le scelte. |

## Note

Il riepilogo riguarda i documenti dell'esercizio in corso. Le note di credito delle fatture hanno segno negativo, mentre le ricevute CNP si sommano, come nell'elenco [Ricevute e scontrini](ricevute.md).

## Vedi anche

- [Fatture](fatture.md)
- [Ricevute e scontrini](ricevute.md)
