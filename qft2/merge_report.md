# Report di Merge Pilota — QFT2 (`3.2` + `3.2.1`)

## 1. Ispezione preliminare (sola lettura): `1.5`, `1.5.1`, `1.5.2`

| File | Titolo | Natura del contenuto | Azione |
| :--- | :--- | :--- | :--- |
| `05_1_5_propagatori_quantistici.tex` | `1.5 Propagatori Quantistici` | Lezione principale sul propagatore di Feynman nello spazio delle coordinate $\Delta_F(x)$ e causalità microscopica. | Nessuna modifica |
| `06_1_5_1_guida_problema_sette.tex` | `1.5.1 Guida Problema Sette` | **Guida / Q&A autonoma allo svolgimento del Problema 7** (chiarisce cosa includere nella soluzione dei punti (i), (ii), (iii) e se verificare l'equazione del moto). | Nessuna modifica |
| `07_1_5_2_fisica_quantistica.tex` | `1.5.2 Fisica Quantistica` | **Spiegazione rallentata / intuitiva dei passaggi tecnici di `1.5`** (rotazione di Wick, parametrizzazione di Schwinger/proper-time, organizzata per problema a monte, idea intuitiva e cambio matematico). | Nessuna modifica |

---

## 2. Merge pilota: `3.2` + `3.2.1`

- **File risultante**: `qft2/lezioni/14_3_2_campi_e_rinormalizzazione.tex`
- **File rimosso**: `qft2/lezioni/15_3_2_1_campi_quantistici.tex`
- **Aggiornamento indice**: rimosso `\input{lezioni/15_3_2_1_campi_quantistici}` da `qft2/main.tex`.

### Conteggio parole (`wc -w`)

| Metrica | Parole |
| :--- | ---: |
| `14_3_2_campi_e_rinormalizzazione.tex` (prima) | 2006 |
| `15_3_2_1_campi_quantistici.tex` (prima) | 761 |
| **Somma iniziale (`3.2` + `3.2.1`)** | **2767** |
| **`14_3_2_campi_e_rinormalizzazione.tex` (dopo)** | **2525** |
| Delta rispetto a `3.2` | **+519** |
| Delta rispetto alla somma `3.2 + 3.2.1` | **-242** |

### Contenuti integrati da `3.2.1`

1. **Passaggio intermedio in linea** (Sezione 2, *La Risommazione Geometrica di Dyson*): inserito esplicitamente lo sviluppo al primo ordine (singola bolla 1PI) nella notazione del professore ($S^{(0)}(p) = \frac{i}{\not{p}-m_B}$), mostrando direttamente la comparsa del polo doppio $\frac{i\Sigma(p)}{(\not{p}-m_B)^2}$ che motiva la risommazione geometrica.
2. **4 box `\begin{osservazione}`** (0 box `\begin{esempio}`, poiché `3.2.1` non conteneva esercizi svolti extra):
   - `\begin{osservazione}[L'analogia del nuotatore: campo nudo e massa fisica]` — innestato nel *Quadro Concettuale*.
   - `\begin{osservazione}[Il senso pratico della formula LSZ]` — innestato nella Sezione 1 (*La Formula di Riduzione LSZ*), con l'immagine del traduttore tra funzioni di correlazione e collisore e del tubo a vuoto per l'amputazione.
   - `\begin{osservazione}[Perché sommare all'infinito? Il problema del polo doppio]` — innestato nella Sezione 2 (*Risommazione di Dyson*), unificando la spiegazione intuitiva di `3.2.1` con la nota finale di `3.2`.
   - `\begin{osservazione}[I controtermini come manopole di regolazione]` — innestato nella Sezione 4 (*Le Condizioni di Rinormalizzazione On-Shell*).

### Duplicazioni e residui colloquiali rimossi

- **Residuo colloquiale da chat in `3.2.1`** (righe 3–7): rimossa l'introduzione discorsiva (*"Fermiamoci un secondo, respiriamo e facciamo tabula rasa..."*).
- **Residuo colloquiale da chat in `3.2`** (riga 269): rimossa la chiusura da traccia di studio (*"Siamo ora pronti ad affrontare la Domanda 3.3..."*).
- **Duplicazioni dirette eliminate**:
  - Ripetizione delle definizioni di $m_B$, $\psi_B$, $m = 0.511\text{ MeV}$ e della formula $S(p) = \frac{i}{\not{p} - m_B - \Sigma(p)}$ già presenti in `3.2`.
  - Singolo bullet *"Perché questo passaggio è geniale?"* in `3.2` (riga 93), assorbito nel box `\begin{osservazione}` sulla risommazione di Dyson.
  - Riallineata la notazione di `3.2.1` (`p - m_0`, residuo `1`) a quella del professore in `3.2` ($\not{p} - m_B$, residuo $i$ / normalizzazione unitaria di $\frac{i}{\not{p}-m}$).

### Refusi meccanici rilevati e segnalati

Corretti in `14_3_2_campi_e_rinormalizzazione.tex` (residui di conversione Markdown/NotebookLM $\to$ LaTeX):
- **Riga 55 (`3.2`)**: parentesi mancanti attorno a `(-i\Sigma(p))` nella serie di Dyson, che rendevano il prodotto leggibile come sottrazione (`S^{(0)}(p) - i\Sigma(p)S^{(0)}(p)` $\to$ `S^{(0)}(p)(-i\Sigma(p))S^{(0)}(p)`).
- **Riga 123 (`3.2`)**: parentesi e campo $\bar{\psi}\psi$ mancanti nel termine di massa della Lagrangiana espansa (`- Z_2 \delta m + (Z_2 - 1)m\bar{\psi}\psi` $\to$ `- \bigl[Z_2 \delta m + (Z_2 - 1)m\bigr]\bar{\psi}\psi`, coerente con riga 127).
- **Righe 158, 191–193, 203–205, 213–215 (`3.2`)**: asterischi spuri `*` da corsivo Markdown spezzato (es. `\right|*{\not{p}=m}`, `$...$*`, `*$\implies ...$`) e pedice `*` mancante in `B'` a riga 213 (`B'` $\to$ `B'_*`, coerente con riga 209).
- **Righe 151–161 (`3.2`)**: numerazione errata `1..11` sui passaggi intermedi delle 2 condizioni on-shell, riportata correttamente ai punti `1.` e `2.`.
- **Blocco `verbatim` (righe 230, 240, 250, 260 di `3.2`)**: rimossi gli escape Markdown `1\.`, `2\.`, `3\.`, `4\.` in `1.`, `2.`, `3.`, `4.`.

Segnalati ma lasciati invariati per fedeltà al sorgente:
- Numeri di citazione inline residui da NotebookLM (es. `1, 2`, `4, 5`, `5, 10, 11`) distribuiti nel testo di `3.2`.
- Blocco finale `Schema di Sintesi Rapido per il Ripasso` in formato `verbatim` testuale (mantenuto come nell'originale; compila correttamente con `preamble.tex`).

---

## 3. Smoke-test `pdflatex`

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_3_2.tex` (con `\input{qft2/preamble.tex}` e `\input{qft2/lezioni/14_3_2_campi_e_rinormalizzazione.tex}`).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_3_2.pdf` (7 pagine, 180650 byte). Unici warning innocui: `hyperref` sui simboli matematici nei titoli di sezione per i segnalibri PDF e `rerunfilecheck`.
