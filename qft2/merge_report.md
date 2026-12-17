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

---

## 4. Merge Modulo 1 (`1.5` + `1.5.2`) e resto Modulo 3 (`3.4`, `3.5`, `3.6`, `3.9`)

- **File risultanti**: `05_1_5_propagatori_quantistici.tex`, `17_3_4_auto_energia_elettrone.tex`, `19_3_5_identita_di_ward.tex`, `21_3_6_teorema_di_furry.tex`, `25_3_9_schemi_di_rinormalizzazione.tex`.
- **File rimossi**: `07_1_5_2_fisica_quantistica.tex`, `18_3_4_1_chiarimento_auto_energia_elettrone.tex`, `20_3_5_1_l_identita_di_ward.tex`, `22_3_6_1_decadimento_pioni.tex`, `26_3_9_1_schemi_ms_e_residuo_r.tex`.
- **Invariato**: `06_1_5_1_guida_problema_sette.tex` mantenuto autonomo subito dopo `05_1_5_propagatori_quantistici` in `qft2/main.tex`.

### Tabella riepilogativa parole (`wc -w`) e box aggiunti

| Coppia | Base (prima) | Rallentato (prima) | Somma iniziale | Risultato (dopo) | Delta vs base | Delta vs somma | Box aggiunti |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `1.5` + `1.5.2` | 1631 | 1212 | 2843 | 2158 | +527 | -685 | 6 `osservazione`, 0 `esempio` |
| `3.4` + `3.4.1` | 2198 | 1294 | 3492 | 2684 | +486 | -808 | 4 `osservazione`, 0 `esempio` |
| `3.5` + `3.5.1` | 2054 | 926 | 2980 | 2354 | +300 | -626 | 3 `osservazione`, 0 `esempio` |
| `3.6` + `3.6.1` | 2310 | 738 | 3048 | 2624 | +314 | -424 | 0 `osservazione`, 1 `esempio` |
| `3.9` + `3.9.1` | 1828 | 1094 | 2922 | 2049 | +221 | -873 | 2 `osservazione`, 0 `esempio` |

### Dettaglio per coppia

#### 4.1 `1.5` + `1.5.2` (`05_1_5_propagatori_quantistici.tex`)
- **Passaggi integrati in linea**:
  - Passo 1: passaggio intermedio $(ik_E^0)^2 - \vec{k}^2 = -((k_E^0)^2 + \vec{k}^2)$ nella rotazione di Wick.
  - Passo 2: derivazione esplicita dell'identità di Schwinger $\int_0^\infty d\alpha\, e^{-\alpha A} = [-e^{-\alpha A}/A]_0^\infty = 1/A$ per $A > 0$; formula esplicita di completamento del quadrato $ay^2 + by = a(y + \frac{b}{2a})^2 - \frac{b^2}{4a}$ con $a=\alpha, b=-ix_E$ ed estrazione di $e^{-x_E^2/(4\alpha)}$ con $\left(\sqrt{\pi/\alpha}\right)^d = \pi^{d/2}\alpha^{-d/2}$.
- **Box aggiunti (6 `osservazione`)**:
  - `[Rotazione di Wick: da oscillazioni a smorzamenti]`
  - `[Parametrizzazione di Schwinger e tempo proprio]`
  - `[Perché compare la funzione di Bessel modificata $K_\nu$?]`
  - `[Significato fisico del regime ultravioletto]`
  - `[Regime infrarosso, soppressione di Yukawa e microcausalità]`
  - `[Il ponte bosone--fermione: perché $(i\partial\!\!/ + m)$?]`
- **Duplicati e residui colloquiali rimossi**: nota tecnica `"Tutte le formule usano esclusivamente il delimitatore \$"` e chiusura da chat in `1.5.2`, chiusura `"Abbiamo completato l'intero Modulo 1..."` in `1.5`, ripetizioni delle formule già presenti in `1.5` e bullet di significato fisico fusi nei box `osservazione`.
- **Refusi meccanici corretti**: corsivi Markdown `*...*` nel testo del Problema 7 convertiti in `\textit{...}`; potenza errata `\frac{1}{2^{\frac{d}{2}-1}}` $\to$ `2^{\frac{d}{2}-1}` nella semplificazione di $\Delta_F(x)$; parentesi quadre mancanti nel commutatore $[\phi(x), \phi(y)] = 0$.

#### 4.2 `3.4` + `3.4.1` (`17_3_4_auto_energia_elettrone.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: power counting esplicito per $|k|\to\infty$ ($d^4k \sim k^3 dk$, propagatore fermionico $\sim 1/k$, fotonico $\sim 1/k^2$, $\int^\Lambda \frac{k^3 dk}{k^4} = \int^\Lambda \frac{dk}{k} \sim \ln\Lambda$).
  - Sezione 3: segno esplicito nella derivata $\frac{d}{dp^2}\ln(m^2 - p^2) = \frac{-1}{m^2 - p^2}$.
  - Sezione 5: forma logaritmica esplicita della mappatura $\ln(\Lambda^2/m^2) \leftrightarrow \frac{1}{\epsilon} + \ln(\tilde{\mu}^2/m^2)$.
- **Box aggiunti (4 `osservazione`)**:
  - `[Perché compaiono due divergenze distinte: UV e IR]`
  - `[L'intuizione dietro il regolatore di Pauli-Villars]`
  - `[Perché compare $m_\gamma$ e come sparisce la divergenza IR]` (includendo la cancellazione con il *soft bremsstrahlung*)
  - `[L'intuizione della Regolarizzazione Dimensionale]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat in `3.4.1`, riepilogo orale duplicato rispetto allo schema `verbatim` di `3.4`, ripetizione delle formule di Pauli-Villars, DR e derivate on-shell.
- **Refusi meccanici corretti**: parentesi quadre mancanti attorno a $[(p-k)^2 - m^2 + i\epsilon]$ nei denominatori (4 occorrenze + formula PV); fattoriale perso `2\!` $\to$ `2!` e parentesi mancanti `[x_1 A_1 + x_2 A_2 + x_3 A_3]^3` nella parametrizzazione di Feynman a 3 denominatori; asterischi spuri `A_*****`/`B_*****` $\to$ `A_*`/`B_*`, `*` su `B'_*`/`A'_*` e pedice mancante `B'` $\to$ `B'_*`; elenchi numerati `1..16` e `1..9` riportati a `enumerate` `1..3`; escape `1\.`..`4\.` rimossi nel blocco `verbatim`.

#### 4.3 `3.5` + `3.5.1` (`19_3_5_identita_di_ward.tex`)
- **Passaggi integrati in linea**: struttura algebrica completa già presente in `3.5`, ripulita dai refusi di conversione.
- **Box aggiunti (3 `osservazione`)**:
  - `[Il paradosso della carica elettrica: elettrone vs muone]`
  - `[Il senso fisico dell'identità di Ward: conservazione della corrente]`
  - `[Perché le nuvole personali si elidono al 100\%]`
- **Duplicati e residui colloquiali rimossi**: introduzione e chiusura da chat di `3.5.1`, scaletta orale duplicata rispetto allo schema `verbatim` di `3.5`, ripetizione delle formule $e_B = \frac{Z_1}{Z_2\sqrt{Z_3}}e$, $\Lambda^\mu = -\partial\Sigma/\partial p_\mu$, $Z_1 = Z_2$; assorbiti i due bullet di significato fisico della Sezione 3 nel relativo box `osservazione`.
- **Refusi meccanici corretti**: parentesi mancanti in `-ie[\gamma^\mu + \Lambda^\mu(p', p)]`, in `2p^\mu[A_* + 2m^2(A'_* + B'_*)]` (due occorrenze) e in `- [-i(\not{p} - m)]`; asterischi spuri e pedici mancanti (`\bar{u}r`, `p\mu`, `\right|*{\not{p}=m}`); refuso ortografico `Sostituamo` $\to$ `Sostituiamo`; escape `1\.`..`5\.` rimossi nel blocco `verbatim`.

#### 4.4 `3.6` + `3.6.1` (`21_3_6_teorema_di_furry.tex`)
- **Passaggi integrati in linea**: nessuno (tutta la derivazione del Problema 9 era già completa in `3.6`); l'intero approfondimento di `3.6.1` sul decadimento del pione neutro è stato strutturato come esempio guidato dedicato.
- **Box aggiunti (1 `esempio`)**:
  - `[Il decadimento del pione neutro: $\pi^0 \to 2\gamma$ vs $\pi^0 \to 3\gamma$]` (livello microscopico con loop chiuso di quark ABJ/box e livello di principio con $C = (-1)^{L+S} = +1$).
- **Duplicati e residui colloquiali rimossi**: apertura e chiusura Q&A in `3.6.1` (*"La tua osservazione è eccellente..."*, *"La tua perplessità era legittima..."*).
- **Refusi meccanici corretti**: segno doppio spurio `- (-1)` $\to$ `(-1)` nell'ampiezza del tadpole (coerente con il passaggio successivo `-e`); parentesi quadre ripristinate in `\text{Tr}[...]` e in `[1 + (-1)^n]\mathcal{M}_{(orario)}`; asterischi spuri su $\mathcal{M}_{(c)}$; refuso `Sostituamo` $\to$ `Sostituiamo`; elenchi numerati spezzati riordinati; escape `1\.`..`3\.` rimossi nel blocco `verbatim`.

#### 4.5 `3.9` + `3.9.1` (`25_3_9_schemi_di_rinormalizzazione.tex`)
- **Passaggi integrati in linea**: derivazione di $R$ e del suo sviluppo a 1-loop già completa in `3.9`.
- **Box aggiunti (2 `osservazione`)**:
  - `[L'intuizione della Sottrazione Minima ('t Hooft e Veltman)]`
  - `[Indipendenza dallo schema: come rientrano i termini finiti]`
- **Duplicati e residui colloquiali rimossi**: apertura e chiusura da chat in `3.9.1`, ripetizione integrale delle motivazioni contro On-Shell, della definizione di MS/$\overline{\text{MS}}$ e del calcolo di $R$ già esposti in `3.9`.
- **Refusi meccanici corretti**: asterischi spuri `\right|*{\not{p}=m}` $\to$ `\right|_{\not{p}=m}` (4 occorrenze); parentesi mancanti in `(1 - x)^{-1} \simeq 1 + x`; corsivo Markdown `*...*` convertito in `\textit{...}`; elenchi numerati `1..6` e `1..4` riordinati in `enumerate`; refuso `Sostituamo` $\to$ `Sostituiamo` e spazio mancante `17.Come` $\to$ `17. Come`; escape `1\.`..`4\.` rimossi nel blocco `verbatim`.

### Smoke-test `pdflatex` (batch 5 file fusi)

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_batch_m1_m3.tex` (con `qft2/preamble.tex` e i 5 file fusi `1.5`, `3.4`, `3.5`, `3.6`, `3.9`).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_batch_m1_m3.pdf` (35 pagine, 324700 byte).
