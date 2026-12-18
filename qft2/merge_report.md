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

---

## 5. Merge Modulo 4 (`4.1`--`4.5`)

- **File risultanti**: `29_4_1_path_integrals.tex`, `31_4_2_oscillatore_armonico.tex`, `33_4_3_teoria_dei_campi.tex`, `35_4_4_campi_di_grassmann.tex`, `37_4_5_campi_di_dirac.tex`.
- **File rimossi**: `30_4_1_1_calcoli_in_teoria_dei_campi.tex`, `32_4_2_1_propulsione_quantistica.tex`, `34_4_3_1_teoria_quantistica_campi.tex`, `36_4_4_1_variabili_grassmanniane.tex`, `38_4_5_1_campi_di_dirac.tex`.
- **Aggiornamento indice**: rimossi i 5 `\input` dei file `4.x.1` in `qft2/main.tex`.

### Tabella riepilogativa parole (`wc -w`) e box aggiunti

| Coppia | Base (prima) | Rallentato (prima) | Somma iniziale | Risultato (dopo) | Delta vs base | Delta vs somma | Box aggiunti |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `4.1` + `4.1.1` | 1981 | 2023 | 4004 | 2737 | +756 | -1267 | 4 `osservazione`, 0 `esempio` |
| `4.2` + `4.2.1` | 1721 | 2035 | 3756 | 2146 | +425 | -1610 | 3 `osservazione`, 0 `esempio` |
| `4.3` + `4.3.1` | 2008 | 1899 | 3907 | 2356 | +348 | -1551 | 3 `osservazione`, 0 `esempio` |
| `4.4` + `4.4.1` | 2054 | 1917 | 3971 | 2135 | +81 | -1836 | 2 `osservazione`, 0 `esempio` |
| `4.5` + `4.5.1` | 1243 | 1249 | 2492 | 1440 | +197 | -1052 | 2 `osservazione`, 0 `esempio` |

### Dettaglio per coppia

#### 5.1 `4.1` + `4.1.1` (`29_4_1_path_integrals.tex`)
- **Passaggi integrati in linea**:
  - Sezione 4 (Potenziali quadratici): sostituzione esplicita $q = q_{\text{cl}} + x$ in $L = \frac{1}{2}m\dot{q}^2 - aq^2 - bq$, separazione dei termini in $q_{\text{cl}}$, lineari in $x$ ($\delta S = 0$) e quadratici in $x$, con $S[q] = S[q_{\text{cl}}] + \int_0^T dt(\frac{1}{2}m\dot{x}^2 - ax^2)$.
  - Sezione 4 (Tempo immaginario): inserimento esplicito di $\sum_n |n\rangle\langle n| = 1$, sostituzione $T = -i\tau$ con $-iE_n(-i\tau) = -E_n\tau$ e gerarchia $E_0 < E_1 < \dots$.
  - Sezione 5 ($T$-prodotti e $Z_{FI}[J]$): inserimento di $\int dq\,|q\rangle\langle q| = 1$ accanto a $\hat{q}$, elemento di matrice esplicito in Schrödinger per $t_2 > t_1$ e passaggio a Heisenberg, meccanismo della derivata funzionale con $(-i)(i) = 1$.
  - Sezione 6 ($Z[J]$): esponente esplicito $e^{iE_n(1-i\epsilon)T_I} = e^{iE_n T_I + \epsilon E_n T_I}$ per $n=0$ vs $n \ge 1$ e normalizzazione $Z[0] = 1$.
- **Box aggiunti (4 `osservazione`)**:
  - `[Perché il trucco funziona solo fino ai potenziali quadratici]`
  - `[Il senso fisico del tempo euclideo]`
  - `[Il funzionale generatore come ``macchina delle derivate'']`
  - `[Il filo logico tra i quattro strumenti della teoria]`
- **Duplicati e residui colloquiali rimossi**: introduzione da chat in `4.1.1`, chiusura di raccordo verso `4.2` in `4.1`, ripetizioni delle formule già presenti in `4.1`. Blocco `verbatim` finale preservato intatto.
- **Refusi meccanici corretti**: parentesi quadre perse nella vecchia conversione ripristinate in `$S[q]$` (era `$Sq$`), `$Z_{FI}[J]$` (era `$Z_{FI}J$`), `$Z[J]$` (era `$ZJ$`), `$Z[0] = 1$` (era `$Z = 1$`), `$[0, T]$` (era `$0, T$`), `$e^{-[\hat{A}, \hat{B}]/2}$` (era `$e^{-\hat{A}, \hat{B}/2}$`); estratti i corpi di testo inglobati per errore nei titoli `\subsection{1. ...}` e `\subsubsection{Passo 4: ...}`; corretto annidamento rotto di `\textbf{...}` nella Sezione 4.1.

#### 5.2 `4.2` + `4.2.1` (`31_4_2_oscillatore_armonico.tex`)
- **Passaggi integrati in linea**:
  - Parte 1 (Problema 10): equazione intermedia $S[q] = S[q_{\text{cl}}] + \int_0^T dt(\frac{1}{2}m\dot{x}^2 - \frac{1}{2}m\omega^2 x^2)$; sviluppo esplicito del numeratore di $\dot{q}_{\text{cl}}(T)$ e fattore $\frac{1}{2}m$ nell'IBP; esplicitazione del lato sinistro $f(T)e^{iS[q_{\text{cl}}(0\to T)]}$ e del parametro $a = \frac{m\omega\sin(\omega T)}{i\sin(\omega t_1)\sin(\omega t_2)}$ nella proprietà di decomposizione.
  - Parte 2 (Sez. III.5): IBP esplicita sul termine cinetico $\int_{-\infty}^\infty dt\,\frac{1}{2}\dot{q}^2$; confronto esponente 1D vs path integral con $(iJ)^2 = -J^2$; derivazione funzionale esplicita in due passi per estrarre $D_F(t_1 - t_2)$; azione di $\frac{d^2}{dt^2}$ su $e^{-ik_0 t}$.
- **Box aggiunti (3 `osservazione`)**:
  - `[Due prospettive complementari sull'oscillatore armonico]`
  - `[Perché la parità in $\omega$ fissa $g(T) = 1$]`
  - `[La regola d'oro: il propagatore come inverso del termine quadratico]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `4.2.1`, chiusura di raccordo verso `4.3` in `4.2`, duplicazioni integrali dei conti del Problema 10 e della Sez. III.5. Blocco `verbatim` finale preservato intatto.
- **Refusi meccanici corretti**: ripristinate parentesi quadre in `$Z[J]$` (era `$ZJ$`), `$Z[0] = 1$` (era `$Z = 1$`), `$[0, T]$` (era `$0, T$`); estratto il corpo inglobato nel titolo `\subsubsection{L'Idea del Procedimento ...}`; corretto pedice mancante in `\Big]_0^T` e `q_{\text{cl}}(t)` (erano `\Big]0^T` e `q{\text{cl}}(t)`); corretto annidamento rotto di `\textbf{...}` nell'introduzione; rimosso `*` spurio prima di `Scrivendo` e convertiti i corsivi Markdown `*(...)*` in `\textit{...}`.

#### 5.3 `4.3` + `4.3.1` (`33_4_3_teoria_dei_campi.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: richiamo dell'analogia gaussiana 1D $\int dx\, e^{-\frac{1}{2}ax^2 + Jx} \propto e^{\frac{1}{2}Ja^{-1}J}$.
  - Sezione 2 (Problema 11): passaggio intermedio $\frac{\delta}{\delta J(x)}\exp[i\int J\phi] = i\phi(x)\exp[i\int J\phi]$ prima della moltiplicazione per $-i$.
  - Sezione 4 ($W[J]$ all'ordine $\lambda$): fattorizzazione esplicita di $e^{W_0}$ nel logaritmo; introduzione della notazione compatta $B(z) \equiv \frac{\delta W_0[J]}{\delta J(z)}$ con $\frac{\delta B(z)}{\delta J(z)} = -\Delta_F(0)$ e passaggi espliciti della regola del prodotto nelle 4 derivate successive.
- **Box aggiunti (3 `osservazione`)**:
  - `[Perché serve il trucco della derivata funzionale]`
  - `[Connessi vs sconnessi: perché il logaritmo isola la fisica]`
  - `[Immagine grafica di $B(z)$ e $\Delta_F(0)$ nelle derivate funzionali]`
- **Duplicati e residui colloquiali rimossi**: apertura e chiusura da chat in `4.3.1`, chiusura verso `4.4` in `4.3`, ripetizioni dei conti di $Z_0[J]$, Problema 11 e $W[J]$. Blocco `verbatim` finale preservato intatto.
- **Refusi meccanici e fattoriali corretti**:
  - **Fattoriali persi (`\!` interpretato come spazio negativo da LaTeX) ripristinati in 13 occorrenze**: `\frac{\lambda}{4\!}\phi^4 \to \frac{\lambda}{4!}\phi^4` (2 occorrenze), `-\frac{i\lambda}{4\!} \to -\frac{i\lambda}{4!}` (3 occorrenze), `\frac{1}{4\!}, \frac{6}{4\!}, \frac{3}{4\!} \to \frac{1}{4!}, \frac{6}{4!}, \frac{3}{4!}` e `S = 4\! \to S = 4!` (7 occorrenze nei termini e fattori di simmetria), `$2\! = 2$ \to $2! = 2$` e `$4\!$ \to $4!$` (2 occorrenze nell'estrazione delle funzioni connesse a 2 e 4 punti).
  - Ripristinate parentesi quadre in `$Z_0[J]$`, `$Z[J]$`, `$W_0[J]$`, `$W[J]$`, `$Z_0[0] = 1$`, `$Z[0] = 1$`, `$W[0] = 0$`, `$W[0] \neq 0$`.
  - Riordinati gli elenchi numerati spezzati (`1..15`, `1..12`, `1..9`, `1..6`), rimossi i doppi `\textbf{\textbf{...}}`, corretto annidamento rotto di `\textbf{...}` sulle bolle di vuoto, convertito corsivo Markdown `*(Nota: ...)*` in `\textit{...}`.

#### 5.4 `4.4` + `4.4.1` (`35_4_4_campi_di_grassmann.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: deduzione esplicita $\theta_i\theta_i = -\theta_i\theta_i \implies \theta_i^2 = 0$ e relazioni di ordine $\theta b = \pm b\theta$.
  - Sezione 2: confronto con la derivata destra $f(\theta)\overleftarrow{\partial}_\theta = -b$ e nota su $\partial_{\theta_i}^2 = 0$.
  - Sezione 4 (Caso $N=1$): passaggio intermedio $A\int d\theta(\int d\bar{\theta}\,\bar{\theta})\theta = A$ e spiegazione del termine sopravvissuto in $\int d\bar{\theta}d\theta\,\theta\bar{\theta}e^{-\bar{\theta}A\theta} = 1$.
  - Sezione 5 (Problema 12): esplicitazione di $\frac{N!}{N} = (N-1)!$ e $(-1)^N \cdot (-1) = (-1)^{N+1}$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Il segno nella traslazione e la regola pratica per gli esercizi]`
  - `[Bosoni vs Fermioni: il determinante al numeratore]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat in `4.4.1`, chiusura verso `4.5` in `4.4`, ripetizioni dell'algebra, di Berezin, dei casi $N=1, 2$ e del Problema 12. Blocco `verbatim` finale preservato intatto.
- **Refusi meccanici e fattoriali corretti**:
  - **Fattoriali persi (`\!`) ripristinati in 7 occorrenze nel Problema 12**: `n\! \to n!`, `N\! \to N!` (4 occorrenze), `(N-1)\! \to (N-1)!`, `0\! \to 0!`.
  - Ripristinati pedici persi nel Caso $N=2$: `\theta*\ell \to \theta_\ell`, `d\bar{\theta}2 \to d\bar{\theta}_2`, `e^{-\bar{\theta}i A{ij} \theta_j} \to e^{-\bar{\theta}_i A_{ij} \theta_j}`, `A{11}A_{22} \to A_{11}A_{22}`.
  - Ripristinati spazi mancanti dopo `\textbf{...}:` (6 occorrenze) e convertiti i corsivi Markdown `*(...)*` in `\textit{...}`.

#### 5.5 `4.5` + `4.5.1` (`37_4_5_campi_di_dirac.tex`)
- **Passaggi integrati in linea**:
  - Sezione 3: riscrittura esplicita dell'esponente nella forma $-\bar{\psi}A\psi + \bar{\eta}_{\text{eff}}\psi + \bar{\psi}\eta_{\text{eff}}$ con $A = -i(i\not{\partial}_x - m + i\epsilon)$, $\bar{\eta}_{\text{eff}} = i\bar{\eta}$, $\eta_{\text{eff}} = i\eta$; passaggio esplicito $-i(i\not{\partial}_x - m + i\epsilon)S_F = \delta^{(4)}(x - x')$ moltiplicato per $+i$.
  - Sezione 4: espressione intermedia esplicita $+i\int d^4x\,\bar{\eta}_\gamma(x) S_F^{\gamma\beta}(x - x_2)\,Z_0[\eta,\bar{\eta}]$ dopo la prima derivata, nota che $S_F$ è una matrice ordinaria (nessun segno nello scambio) e spiegazione dell'annullamento del termine con derivata su $Z_0$ per $\bar{\eta} = 0$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Confronto con il campo scalare: perché manca il fattore $\frac{1}{2}$]`
  - `[Perché una derivata ha $\frac{1}{i}$ e l'altra ha $+i$]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat e mappa introduttiva ridondante in `4.5.1`, ripetizione del blocco `verbatim` identico a `4.5`. Blocco `verbatim` finale preservato intatto (con commento checkpoint fine Modulo 4).
- **Refusi meccanici corretti**: ripristinate parentesi quadre in `$Z_0[\eta, \bar{\eta}]$` (era `$Z_0\eta, \bar{\eta}$`, 6 occorrenze) e `$Z_0[0, 0] = 1$` (era `$Z_0 = 1$`); ripristinate parentesi tonde in `\exp(-\bar{\theta}^T A \theta + \bar{\eta}^T \theta + \bar{\theta}^T \eta)` e `\exp(\bar{\eta}^T A^{-1} \eta)`; ripuliti `\textit{ }\textbf{...}\textit{ }` spuri e convertito corsivo Markdown `*(Nota di confronto...)*`.

### Smoke-test `pdflatex` (Modulo 4 completo)

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_modulo4.tex` (con `qft2/preamble.tex` e i 5 file fusi `4.1`--`4.5`).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_modulo4.pdf` (29 pagine, 314473 byte).

---

## 6. Merge Modulo 5 — Parte 1 (`5.1`--`5.4`)

- **File risultanti**: `39_5_1_fisica_della_qcd.tex`, `41_5_2_teoria_della_qcd.tex`, `43_5_3_fisica_dei_ghost.tex`, `45_5_4_gauge_assiale.tex`.
- **File rimossi**: `40_5_1_1_le_origini_qcd.tex`, `42_5_2_1_fisica_qcd.tex`, `44_5_3_1_fisica_dei_ghost.tex`, `46_5_4_1_gauge_assiale_e_cono_di_luce.tex`.
- **Aggiornamento indice**: rimossi i 4 `\input` dei file `5.1.1`--`5.4.1` in `qft2/main.tex`.

### Tabella riepilogativa parole (`wc -w`) e box aggiunti

| Coppia | Base (prima) | Rallentato (prima) | Somma iniziale | Risultato (dopo) | Delta vs base | Delta vs somma | Box aggiunti |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `5.1` + `5.1.1` | 1773 | 1811 | 3584 | 2163 | +390 | -1421 | 3 `osservazione`, 0 `esempio` |
| `5.2` + `5.2.1` | 1939 | 2019 | 3958 | 2285 | +346 | -1673 | 2 `osservazione`, 0 `esempio` |
| `5.3` + `5.3.1` | 1179 | 1157 | 2336 | 1416 | +237 | -920 | 2 `osservazione`, 0 `esempio` |
| `5.4` + `5.4.1` | 1333 | 1341 | 2674 | 1597 | +264 | -1077 | 2 `osservazione`, 0 `esempio` |

### Dettaglio per coppia

#### 6.1 `5.1` + `5.1.1` (`39_5_1_fisica_della_qcd.tex`)
- **Passaggi integrati in linea**:
  - Sezione 2 ($R_\gamma$): esplicitate le cariche elettriche di charm ($+2/3$) e bottom ($-1/3$) nel calcolo a $5$ sapori.
  - Sezione 3 (DIS e variabile di Bjorken $x$): esplicitato che nel sistema a momento infinito $P \gg M$ si trascura la massa del protone $M$ (e $\xi^2 P^2 = \xi^2 M^2 \ll Q^2$) nel passaggio a $\hat{s} \simeq 2\xi P\cdot k = \xi s$ e $0 = (\xi P + q)^2 \simeq 2\xi P\cdot q - Q^2$.
  - Sezione 4 (*Momentum Sum Rule*): esplicitato l'intervallo di integrazione $x \in [0, 1]$ (in `5.1.1` troncato in `x \in 12` per perdita delle parentesi quadre).
- **Box aggiunti (3 `osservazione`)**:
  - `[Dal paradosso della $\Delta^{++}$ al confinamento in singoletti]`
  - `[Separazione delle scale temporali in $e^+ e^- \to \text{adroni}$]`
  - `[Risoluzione del fotone, scaling e libertà asintotica]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat in `5.1.1` (*"Rifacciamo tutto il Punto 5.1 ... usando la solita formattazione con \$..."*), duplicazione quasi integrale dei 4 indizi sperimentali e del riepilogo finale a 6 punti.
- **Refusi meccanici corretti**: eliminati 3 `\item` spuri usati solo per equazioni in display dentro elenchi `itemize` (stato $|\Delta^{++}; 3/2\rangle$ e i due casi di $R_\gamma$); convertiti in `\begin{enumerate}` gli elenchi numerati in testo piano (`1..2` nella Sezione 2 e `1..6` nel riassunto finale) che altrimenti collassavano in un unico paragrafo; normalizzate virgolette tipografiche ```...''`.

#### 6.2 `5.2` + `5.2.1` (`41_5_2_teoria_della_qcd.tex`)
- **Passaggi integrati in linea**:
  - Parte 1: richiamo del commutatore QED $[D_\mu, D_\nu] = ieF_{\mu\nu}$ per motivare il segno di $F_{\mu\nu} = \frac{i}{g}[D_\mu, D_\nu]$; passaggio esplicito $(-ig)(i) = +g$ e antisimmetria ciclica $f^{bca} = -f^{bac} = +f^{abc}$ per $F_{\mu\nu}^a$; calcolo esplicito della traccia $-\frac{1}{2}\text{Tr}[F_{\mu\nu}F^{\mu\nu}] = -\frac{1}{2}F_{\mu\nu}^a F^{b\mu\nu}\frac{\delta^{ab}}{2} = -\frac{1}{4}F_{\mu\nu}^a F^{a\mu\nu}$; motivazione esplicita dell'assenza di massa del gluone (termine disomogeneo $-\frac{i}{g}(\partial_\mu U)U^{-1}$ nella trasformazione di $A_\mu$).
  - Parte 2 (Passo 1 e Passo 2): esplicitato $U^{-1} \simeq 1 - i\Lambda^a t^a$ e l'identità $-(\partial_\mu U)U^{-1} = +U\partial_\mu U^{-1}$; passaggio esplicito di scambio indici muti $a \leftrightarrow c$ con $-f^{cba} = +f^{abc}$; relazione esplicita dei generatori aggiunti $(T^b)_{ac} = i f^{abc}$ ($f^{abc} = -i(T^b)_{ac}$) con fattorizzazione di $\frac{1}{g}$; chiarimento esplicito sulla scomparsa di $\Lambda$ dall'integrando dopo la rinomina $A^\Lambda \to A$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Da $U(1)$ a $SU(3)$: non commutatività, auto-interazione e covarianza di $F_{\mu\nu}$]`
  - `[Il senso del determinante nell'identità di Faddeev-Popov]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat e riepilogo puntato ridondante in `5.2.1`, chiusura colloquiale verso il Punto 5.3 in `5.2`. Blocco `verbatim` finale preservato intatto su righe dedicate con riga vuota prima e dopo.
- **Refusi meccanici corretti**:
  - **Parentesi quadre perse in commutatori, tracce e funzionali ripristinate in 21 occorrenze**: `[t^a, t^b]`, `[A_\mu, A_\nu]` (2 occorrenze), `[D_\mu, D_\nu]` (2 occorrenze), `[t^b, t^c]`, `\text{Tr}[t^a A_\mu]`, `\text{Tr}[F_{\mu\nu}F^{\mu\nu}]` (4 occorrenze), `\text{Tr}[U F_{\mu\nu} U^{-1} U F^{\mu\nu} U^{-1}]`, `\text{Tr}[A_\mu A^\mu]`, `\exp[i\Lambda^a(x)t^a]` (parentesi chiusa mancante), `S_{\text{YM}}[A]` (7 occorrenze), `S_{\text{YM}}[A^\Lambda]`, `S_0[A]`.
  - **Pedici persi nel $\theta$-term**: `\mathcal{L}\theta` $\to$ `\mathcal{L}_\theta` e `F{\mu\nu}^a` $\to$ `F_{\mu\nu}^a`.
  - Corretto annidamento rotto di `\textbf{...}` nel bullet sui vertici cubico e quartico; convertiti corsivi Markdown `*(...)*` in `\textit{...}` (3 occorrenze); riordinati in `\begin{enumerate}` l'elenco `1..4` spezzato del Passo 1 e gli elenchi in testo piano; rimossi escape Markdown `1\.`--`3\.` e `\~` nel blocco `verbatim`.

#### 6.3 `5.3` + `5.3.1` (`43_5_3_fisica_dei_ghost.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: esplicitata la formula dell'integrale gaussiano di Grassmann $\int \prod_i d\bar{\theta}_i d\theta_i\, e^{-\bar{\theta}^T M \theta} = \det M$ dalla Sezione III.7 prima della sua applicazione inversa a $\Delta[A]$.
- **Box aggiunti (2 `osservazione`)**:
  - `[I due ``intrusi'' fuori dall'esponenziale]`
  - `[Ruolo fisico dei ghost nei diagrammi a loop]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat in `5.3.1`, ripetizione delle sezioni sui ghost, sul gauge-fixing $\xi$ e della tabella finale.
- **Refusi meccanici corretti**:
  - Ripristinate parentesi quadre perse in `S_{\text{YM}}[A]` (2 occorrenze) e `S_{\text{gh}}[A]`.
  - **Tabella delle regole di Feynman convertita da CSV grezzo a `tabularx` + `booktabs`**: le righe 104--118 di `5.3` erano esportate come testo CSV con virgolette e virgole; riformattate in tabella LaTeX pulita preservando esattamente tutti gli indici e segni (incluso il vertice a 4 gluoni su tre righe allineate).
  - Eliminati `\item` spuri sulle equazioni della Sezione 2; convertiti corsivi Markdown `*(...)*` in `\textit{...}` (4 occorrenze) e ripulito `\textit{ }\textbf{gauge di Feynman}\textbf{, ...}` rotto nella Sezione 3.

#### 6.4 `5.4` + `5.4.1` (`45_5_4_gauge_assiale.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1 ($\xi = 0$): strutturazione esplicita nei due modi equivalenti (dal propagatore del gluone e dal determinante di Faddeev-Popov).
  - Sezione 2 (Gauge di cono di luce): esplicitato il passaggio $n \cdot k = \sqrt{2}k^0(\varepsilon_- \cdot \varepsilon_+) = \sqrt{2}k^0$ (con $\varepsilon_\pm$ reali) che semplifica $\sqrt{2}k^0$ nella sostituzione dentro $d^{\mu\nu}$; messe in display le polarizzazioni $\varepsilon_\pm^\mu(k)$ per moto lungo $+\hat{z}$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Vettore costante vs operatore differenziale nel limite $\xi \to 0$]`
  - `[Compromesso pratico: gauge covariante vs gauge di cono di luce]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat in `5.4.1`, ripetizioni della derivazione della gauge assiale/cono di luce e dello schema di sintesi finale.
- **Refusi meccanici corretti**:
  - Rimossi 15 numeri di citazione orfani isolati su paragrafi dedicati dopo le equazioni (inclusi `\textbf{8}` e `\textbf{5}` spuri), mantenendo le citazioni inline sulle righe di prosa.
  - Riordinato in `\begin{enumerate}` a 3 passi l'elenco spezzato `1..8` sul determinante di Faddeev-Popov; rimossi 2 asterischi Markdown spuri (`*Questo determinante...`, `*Il determinante...`); eliminati `\item` spuri per equazioni e citazioni negli elenchi `itemize`; convertito corsivo Markdown `*(Puoi verificarlo...)*` in `\textit{...}`.

### Smoke-test `pdflatex` (Modulo 5 — Parte 1)

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_modulo5_p1.tex` (con `qft2/preamble.tex` e i 4 file fusi `5.1`--`5.4`).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_modulo5_p1.pdf` (19 pagine, 266525 byte). Unici warning innocui: `hyperref` sui simboli matematici nei titoli di sezione per i segnalibri PDF e `rerunfilecheck`.

---

## 7. Merge Modulo 5 — Parte 2 (`5.5`--`5.8`)

- **File risultanti**: `47_5_5_identita_di_ward_in_qcd.tex`, `49_5_6_simmetria_brst.tex`, `51_5_7_rinormalizzazione_qcd.tex`, `53_5_8_funzione_beta_qcd.tex`.
- **File rimossi**: `48_5_5_1_identita_di_ward_in_qcd.tex`, `50_5_6_1_simmetria_brst.tex`, `52_5_7_1_calcoli_in_qcd.tex`, `54_5_8_1_funzione_beta_qcd.tex`.
- **Aggiornamento indice**: rimossi i 4 `\input` dei file `5.5.1`--`5.8.1` in `qft2/main.tex`.

### Tabella riepilogativa parole (`wc -w`) e box aggiunti

| Coppia | Base (prima) | Rallentato (prima) | Somma iniziale | Risultato (dopo) | Delta vs base | Delta vs somma | Box aggiunti |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `5.5` + `5.5.1` | 1553 | 1559 | 3112 | 1883 | +330 | -1229 | 2 `osservazione`, 0 `esempio` |
| `5.6` + `5.6.1` | 1920 | 1527 | 3447 | 2036 | +116 | -1411 | 2 `osservazione`, 0 `esempio` |
| `5.7` + `5.7.1` | 1923 | 1900 | 3823 | 2267 | +344 | -1556 | 2 `osservazione`, 0 `esempio` |
| `5.8` + `5.8.1` | 1540 | 1932 | 3472 | 1899 | +359 | -1573 | 2 `osservazione`, 0 `esempio` |

### Dettaglio per coppia

#### 7.1 `5.5` + `5.5.1` (`47_5_5_identita_di_ward_in_qcd.tex`)
- **Passaggi integrati in linea**:
  - Sezione 2 (Diagrammi A e B): esplicitati i contributi residui dopo la cancellazione dei propagatori, $(ig)^2 i\,\bar{v}(q)\gamma^\nu u(p)\,t^a t^b$ (Diagramma A) e $-(ig)^2 i\,\bar{v}(q)\gamma^\nu u(p)\,t^b t^a$ (Diagramma B), e verifica completa dei segni $(-i)(i)g^2 = +g^2$.
  - Sezione 3 (Diagramma C): esplicitata la convenzione sulle frecce dei momenti nel vertice a 3 gluoni ($k_1, k_2$ uscenti, $k_3$ entrante), le sostituzioni intermedie di $k_1 = -(k_2 + k_3)$ davanti e dentro la parentesi quadra, il prodotto dei prefattori $(ig)(-i)g = +g^2$ e la cancellazione esplicita dei termini misti ($-k_2^\nu k_3^\rho + k_3^\rho k_2^\nu = 0$ e $-2k_3^\nu k_2^\rho + 2k_2^\rho k_3^\nu = 0$).
- **Box aggiunti (2 `osservazione`)**:
  - `[Perché $A + B$ non si annulla come in QED]`
  - `[Fotoni neutri vs gluoni auto-interagenti]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat e riepilogo `itemize` duplicato in `5.5.1`, chiusura colloquiale di raccordo verso il Punto 5.6 in `5.5`. Blocco `verbatim` finale preservato intatto su righe dedicate con riga vuota prima e dopo.
- **Refusi meccanici corretti**:
  - Ripristinate parentesi quadre perse nei commutatori in 3 occorrenze: `t^a, t^b` $\to$ `[t^a, t^b]` (righe 43, 46, 49).
  - Riordinati in `\begin{enumerate}` gli elenchi numerati spezzati (`1..6` nella Sezione 2 e `1..2` in testo piano nella Sezione 5); convertito corsivo Markdown `*(Controllo rapido...)*` in `\textit{...}`; allineati gli indici in $k_{2\nu}(g^{\nu\rho}k_2^2 - k_2^\nu k_2^\rho) = 0$; rimossi escape Markdown `1\.`--`4\.` nel blocco `verbatim`. Nessuna tabella CSV grezza presente nei sorgenti di `5.5`/`5.5.1`.

#### 7.2 `5.6` + `5.6.1` (`49_5_6_simmetria_brst.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: esplicitato il ruolo algebrico di $B^a$ (eliminare il quadrato $(\partial_\mu A^{a\mu})^2$ senza introdurre derivate $\partial_\mu B^a$).
  - Sezione 4: esplicitata l'interpretazione fisica degli stati nell'Image come stati a probabilità nulla e la stabilità della Coomologia sotto l'evoluzione unitaria $e^{-iHt}$.
- **Box aggiunti (2 `osservazione`)**:
  - `[La trasformazione BRST come trasformazione di gauge ``travestita'']`
  - `[La coomologia come ``filtro'' conservato nel tempo]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat e ripetizione dei 4 passi in `5.6.1`, chiusura colloquiale verso il Punto 5.7 in `5.6`. Blocco `verbatim` finale preservato intatto su righe dedicate con riga vuota prima e dopo.
- **Refusi meccanici corretti**:
  - **Parentesi quadre perse nei commutatori ripristinate in 6 occorrenze**: `[t^a, t^b]` (2 occorrenze in $Q^2 q$), `[\hat{H}, \hat{Q}] = 0` (2 occorrenze), `i[\hat{Q}, \varphi] = Q\varphi`, `[\hat{Q}, a_\lambda^\dagger(k)]`.
  - Corretto annidamento rotto di `\textbf{...}` nella definizione della Coomologia (`\textbf{La Coomologia ...:\textbf{ ... }non}` $\to$ `\textbf{La Coomologia ...:} ... \textbf{non}`).
  - Eliminati `\item` spuri sulle equazioni in display (Sezioni 2 e 3) e annidati correttamente i sotto-punti della verifica di $\delta(D_\mu^{ac}c^c)=0$; riordinati in `\begin{enumerate}` gli elenchi spezzati `1..4` (Kernel/Image/Coomologia) e `1..12` (classificazione delle 6 specie di particelle); convertiti corsivi Markdown `*(...)*` in `\textit{...}` (2 occorrenze); rimossi escape Markdown `1\.`--`4\.` nel blocco `verbatim`.

#### 7.3 `5.7` + `5.7.1` (`51_5_7_rinormalizzazione_qcd.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: esplicitato il prodotto intermedio $\left[1 - \frac{\alpha_s}{4\pi\epsilon}(C_F+C_A)\right]\left[1 + \frac{\alpha_s C_F}{4\pi\epsilon}\right]$ nel calcolo di $Z_1/Z_2$.
  - Sezione 3: esplicitata la riscrittura $Z_{1c} = 1 + (Z_{1c}-1)$ per il controtermine del vertice $c\bar{c}g$, il parallelo con l'identità fondamentale $t^d t^b t^d = (C_F - C_A/2)t^b$ della Sez. III.18 per il fattore di colore aggiunto, e la descrizione cinematica del flusso nel Diagramma 2.
  - Sezione 4: esplicitato il prodotto $\left(1 - \frac{\alpha_s C_A}{8\pi\epsilon}\right)\left(1 - \frac{\alpha_s C_A}{8\pi\epsilon}\right)$ nella verifica finale di $Z_{1c}/Z_c$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Quattro vertici, un solo accoppiamento]`
  - `[Perché bastano $q = 0$ e i soli termini $\mathcal{O}(\ell^2)$ al numeratore]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat e ripetizione integrale dei calcoli di $Z_c$ e $Z_{1c}$ in `5.7.1`.
- **Refusi meccanici corretti**:
  - Riordinati in `\begin{enumerate}` i 3 elenchi numerati spezzati con equazioni numerate come item (`1..5` nella Parte 1, `1..8` nel Diagramma 1 e `1..10` nel Diagramma 2); eliminato `\item` spurio sull'equazione del vertice a 3 gluoni nel Diagramma 2; convertiti corsivi Markdown `*(...)*` in `\textit{...}` (3 occorrenze).

#### 7.4 `5.8` + `5.8.1` (`53_5_8_funzione_beta_qcd.tex`)
- **Passaggi integrati in linea**:
  - Introduzione: richiamo esplicito dei fattori di colore $C_F = \frac{N_c^2-1}{2N_c}$, $C_A = N_c$, $T_F = \frac{1}{2}$ per $SU(N_c)$.
  - Sezione 1: esplicitata l'aritmetica della parte trasversa $\frac{11}{6} - \frac{1}{6} = \frac{10}{6} = \frac{5}{3}$ nella somma Gluoni + Ghost.
  - Sezione 2: esplicitata la cancellazione termine a termine dei contributi $(1-\xi)C_F$ e $(1-\xi)C_A$ in $2\ln Z_1 - 2\ln Z_2 - \ln Z_3$.
  - Sezione 3: esplicitate le tre derivate $2\frac{d\ln Z_1}{d\alpha_s}$, $-2\frac{d\ln Z_2}{d\alpha_s}$, $-\frac{d\ln Z_3}{d\alpha_s}$ e il matching ordine per ordine ($\mathcal{O}(\alpha_s^0)$ e $\mathcal{O}(\alpha_s^1)$) per $\beta_1$ e $\beta_2$.
  - Sezione 4: esplicitata la riduzione numerica $11C_A - 4n_f T_F = 11N_c - 2n_f = 33 - 2n_f$, l'integrale $\int_{\alpha_s(\mu^2)}^{\alpha_s(Q^2)} \frac{d\alpha_s}{\alpha_s^2} = -b\int_{\mu^2}^{Q^2} d\ln\mu'^2$ e la definizione di $\Lambda_{\text{QCD}}$ tramite $\frac{1}{\alpha_s(\mu^2)} - b\ln\mu^2 \equiv -b\ln\Lambda_{\text{QCD}}^2$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Il ruolo salvifico dei ghost nella trasversalità di $Z_3$]`
  - `[Trasmutazione dimensionale: l'emergere di $\Lambda_{\text{QCD}}$]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat e schema di sintesi duplicato in `5.8.1`; preservato il commento `% === CHECKPOINT FINE MODULO 5 (54/76 lezioni) ===` a chiusura della lezione `5.8`.
- **Refusi meccanici corretti**:
  - Corretto annidamento rotto di `\textbf{...}` nell'introduzione (`\textbf{$Z_3$\textbf{, ... }propagatore del gluone\textbf{ (}Sezione III.18}`).
  - Ripristinate parentesi quadre perse nelle tracce (2 occorrenze): `\text{Tr}t^a t^b` $\to$ `\text{Tr}[t^a t^b]` e `\text{Tr}T_A^a T_A^b` $\to$ `\text{Tr}[T_A^a T_A^b]`.
  - Riordinati in `\begin{enumerate}` l'elenco spezzato `1..8` dei 4 diagrammi a 1-loop e l'elenco `1..2` sulle conseguenze fisiche; annidati correttamente i sotto-punti di $Z_3$ nello schema di sintesi finale; ripristinati spazi mancanti dopo `:` e `!`; convertiti corsivi Markdown `*(...)*` in `\textit{...}` (3 occorrenze).

### Smoke-test `pdflatex` (Modulo 5 — Parte 2)

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_modulo5_p2.tex` (con `qft2/preamble.tex` e i 4 file fusi `5.5`--`5.8`).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_modulo5_p2.pdf` (21 pagine, 271969 byte). Unici warning innocui: `hyperref` sui simboli matematici nei titoli di sezione per i segnalibri PDF e `rerunfilecheck`.

---

## 8. Merge Modulo 6 — Parte 1 (`6.1`--`6.5`)

- **File risultanti**: `55_6_1_simmetrie_chirali.tex`, `57_6_2_simmetrie_quantistiche.tex`, `59_6_3_simmetria_spontanea.tex`, `61_6_4_simmetria_di_higgs.tex`, `63_6_5_massa_chirale.tex`.
- **File rimossi**: `56_6_1_1_simmetrie_chirali_e_qcd.tex`, `58_6_2_1_simmetrie_quantistiche.tex`, `60_6_3_1_simmetria_spontanea.tex`, `62_6_4_1_simmetria_spontanea.tex`, `64_6_5_1_il_modello_sigma.tex`.
- **Aggiornamento indice**: rimossi i 5 `\input` dei file `6.1.1`--`6.5.1` in `qft2/main.tex`.

### Tabella riepilogativa parole (`wc -w`) e box aggiunti

| Coppia | Base (prima) | Rallentato (prima) | Somma iniziale | Risultato (dopo) | Delta vs base | Delta vs somma | Box aggiunti |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `6.1` + `6.1.1` | 1931 | 1778 | 3709 | 2163 | +232 | -1546 | 2 `osservazione`, 0 `esempio` |
| `6.2` + `6.2.1` | 1335 | 1405 | 2740 | 1728 | +393 | -1012 | 2 `osservazione`, 0 `esempio` |
| `6.3` + `6.3.1` | 1587 | 1531 | 3118 | 1762 | +175 | -1356 | 2 `osservazione`, 0 `esempio` |
| `6.4` + `6.4.1` | 1241 | 1083 | 2324 | 1418 | +177 | -906 | 2 `osservazione`, 0 `esempio` |
| `6.5` + `6.5.1` | 1322 | 1323 | 2645 | 1472 | +150 | -1173 | 2 `osservazione`, 0 `esempio` |

### Dettaglio per coppia

#### 8.1 `6.1` + `6.1.1` (`55_6_1_simmetrie_chirali.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: esplicitati i proiettori chirali $P_{L,R} = \frac{1 \mp \gamma^5}{2}$ accanto alla relazione $\gamma^5\psi_{L,R} = \mp \psi_{L,R}$.
  - Sezione 2 (Gell-Mann--Nishijima): esplicitato il passaggio "moltiplicando tra $\bar{q}\gamma^\mu \dots q$ e integrando la componente $0$" e il motivo della conservazione esatta di $Q_{\text{em}}$ (né $m_u \neq m_d$ né l'elettromagnetismo rompono $J_3^\mu$ e $\bar{q}\gamma^\mu q$).
- **Box aggiunti (2 `osservazione`)**:
  - `[Simmetrie locali (di gauge) vs simmetrie globali]`
  - `[Il destino diverso dei quattro settori della simmetria chirale]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.1.1` (*"Rifacciamo tutto il Punto 6.1 ... usando solo \$ e \$\$..."*) e duplicazione parallela delle sezioni IV.1--IV.3 e dello schema di sintesi.
- **Refusi meccanici corretti**:
  - Corretto annidamento rotto di `\textbf{...}` in 2 occorrenze (isospin `SU(2)` a riga 67 e anomalia `U(1)_A` a riga 102).
  - Eliminati `\item` spuri sulle equazioni in display (Sezioni 1 e 2) e annidati correttamente i sotto-elenchi nei settori $U(1)$, $SU(2)$ e nello schema di sintesi finale.
  - Ripristinati spazi mancanti dopo `:` (Sezione 1, 2 occorrenze); convertiti corsivi Markdown `*(...)*` in `\textit{...}` (3 occorrenze); normalizzate virgolette tipografiche ```...''`.

#### 8.2 `6.2` + `6.2.1` (`57_6_2_simmetrie_quantistiche.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: esplicitata la verifica infinitesima completa $e^{-i\vec{\alpha}_L\cdot\vec{Q}_L}q_L e^{i\vec{\alpha}_L\cdot\vec{Q}_L} \simeq q_L - i[\vec{\alpha}_L\cdot\vec{Q}_L, q_L] + \dots = q_L + i\vec{\alpha}_L\cdot\frac{\vec{\tau}}{2}q_L + \dots \simeq e^{i\vec{\alpha}_L\cdot\vec{\tau}/2}q_L$; esplicitata la dimostrazione dell'identità $[AB, C] = ABC - CAB = (ABC+ACB) - (CAB+ACB) = A\{B, C\} - \{A, C\}B$ e l'applicazione ai campi $A = q_L^\dagger$, $B = q_L$, $C = q_L$ con $\{q_L(\mathbf{y},t), q_L(\mathbf{x},t)\} = 0$ e proiettore $P_L = \frac{1-\gamma^5}{2}$.
  - Sezione 2: esplicitati gli integrali $Q_i = \int d^3x(q^\dagger \frac{\tau_i}{2}q + \varepsilon_{ijk}\phi_j\partial^0\phi_k)$ e $Q_{5i} = \int d^3x(q^\dagger \gamma^5 \frac{\tau_i}{2}q + \sigma\partial^0\phi_i - \phi_i\partial^0\sigma)$.
  - Sezione 3 (Parte B, Eq. 29): esplicitati i passaggi $\frac{\tau_i}{2}[\gamma^5, \gamma^0] = \frac{\tau_i}{2}(\gamma^5\gamma^0 - \gamma^0\gamma^5) = \frac{\tau_i}{2}(-2\gamma^0\gamma^5)$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Dalla moltiplicazione classica all'operatore unitario quantistico]`
  - `[Il potere della formula (27): dai campi alle matrici $\Gamma$]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat in `6.2.1` e ripetizione parallela di Sez. IV.4, IV.7, Problema 16 e schema di sintesi.
- **Refusi meccanici corretti**:
  - **Parentesi quadre perse nei commutatori ripristinate in 26 occorrenze**: `[\vec{\alpha}_L\cdot\vec{Q}_L, q_L]`, `[Q_{iL}, q_L]`, `[Q_{iL}, \bar{q}_L]`, `[Q_{iL}, q_R]`, `[Q_{iL}, \bar{q}_R]`, `[AB, C]`, `[Q_{iL}, Q_{jL}]`, `[Q_i, \phi_j]`, `[Q_i, \sigma]`, `[Q_{5i}, \phi_j]`, `[Q_{5i}, \sigma]`, `[\Gamma_1, \Gamma_2]` (5 occorrenze), `[q_1^\dagger q_2, q_3^\dagger q_4] = q_1^\dagger[q_2, q_3^\dagger q_4] + [q_1^\dagger, q_3^\dagger q_4]q_2`, `[\tau_i, \tau_j]` (2 occorrenze), `[\gamma^5, \gamma^0]`, `[Q_i, \bar{q}q]` (2 occorrenze), `[Q_{5i}, \bar{q}q]` (2 occorrenze), `[Q_i, i\bar{q}\gamma^5\tau_j q]` (2 occorrenze), `[Q_{5i}, i\bar{q}\gamma^5\tau_j q]` (2 occorrenze), e commutatore completo di Eq. (27) nello schema di sintesi.
  - **Pedici persi nello schema di sintesi**: `\vec{Q}L` $\to$ `\vec{Q}_L` e `\varepsilon{ijk}` $\to$ `\varepsilon_{ijk}`.
  - Riordinato in `\begin{enumerate}` l'elenco spezzato `1..5` (Parte A) e l'elenco in testo piano `1..3` (Parte B); rimossi 3 doppi `\textbf{\textbf{...}}`; eliminati `\item` spuri sulle equazioni in display; corretto refuso `anticommute` $\to$ `anticommuta` e spazio mancante dopo `:` e `15`.

#### 8.3 `6.3` + `6.3.1` (`59_6_3_simmetria_spontanea.tex`)
- **Passaggi integrati in linea**:
  - Sezione 2: esplicitata l'ortogonalità completa $RR^T = R^T R = 1$ e i commutatori vettoriali $[Q_i, \phi_j] = i\varepsilon_{ijk}\phi_k$, $[Q_i, \sigma] = 0$ accanto a quelli assiali.
  - Sezione 3: esplicitata la sezione 1D del potenziale a doppio pozzo $V(\sigma) = -\frac{|m|^2}{2}\sigma^2 + \frac{\lambda}{4}\sigma^4$, la nota sullo scarto della costante $\frac{|m|^4}{4\lambda}$ e l'assenza del termine quadratico $\phi_i^2$.
  - Sezione 4: esplicitata la non-conservazione di $Q_{5i}$ in presenza di $-\varepsilon\sigma$ e le masse degli stati pesanti $m_{\sigma'}^2 = 2|m|^2 + 3\varepsilon/v_1 \simeq 2|m|^2$ e $m_q^2 = g^2 v_1^2 \simeq g^2 |m|^2/\lambda$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Simmetria delle equazioni vs simmetria del vuoto]`
  - `[Geometria del potenziale: direzione radiale vs valle piatta]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.3.1` e ripetizione parallela delle Sezioni IV.5, IV.6, IV.8 e dello schema di sintesi; la prosa intuitiva sul pozzo/valle in `6.3` è stata assorbita nel relativo box `osservazione`.
- **Refusi meccanici corretti**:
  - **Parentesi quadre perse nei commutatori ripristinate in 9 occorrenze**: `[H, Q_i]`, `[H, Q_{5i}]`, `[H, Q]` (3 occorrenze), `[Q, \phi_a(x)]`, `[Q, a^\dagger]`, `[Q_{5i}, \phi_j]`, `[Q_{5i}, \sigma]`.
  - Corretto refuso nel termine di massa fermionico: `-gq\bar{q}v` $\to$ `-g\bar{q}qv` (coerente con `= -\frac{g|m|}{\sqrt{\lambda}}\bar{q}q` sulla stessa riga).
  - Corretto annidamento rotto di `\textbf{...}` in 2 occorrenze (SSB a riga 19 e NGB a riga 126); riordinati in `\begin{enumerate}` l'elenco spezzato `1..5` (Sez. 1) e l'elenco in testo piano `1..3` (Sez. 3); eliminati `\item` spuri sulle equazioni in display e annidati correttamente i sotto-punti nello schema di sintesi; convertiti corsivi Markdown `*(...)*` in `\textit{...}` (2 occorrenze) e normalizzate virgolette tipografiche.
  - *Segnalato ma lasciato invariato per fedeltà al sorgente*: il coefficiente cubico `-\lambda|m|\sigma'(\vec{\phi}^2 + \sigma'^2)` nell'espansione di $-V$ (presente identicamente in tutti e quattro i sorgenti `6.3`, `6.3.1`, `6.5`, `6.5.1`; dimensionalmente con $v = |m|/\sqrt{\lambda}$ il prefattore è $\lambda v = \sqrt{\lambda}|m|$).

#### 8.4 `6.4` + `6.4.1` (`61_6_4_simmetria_di_higgs.tex`)
- **Passaggi integrati in linea**:
  - Passo 1: esplicitato il prodotto $\phi^*\phi = \left(\frac{\chi_1 - i\psi}{\sqrt{2}}\right)\left(\frac{\chi_1 + i\psi}{\sqrt{2}}\right)$ e il calcolo del coefficiente quartico $\frac{\lambda}{2}\cdot\left(\frac{1}{2}\right)^2 = \frac{\lambda}{8}$.
  - Passo 2: esplicitato il controllo sul coefficiente di $\chi^2$: $2v^2\chi^2 + 4v^2\chi^2 = 6v^2\chi^2$, che moltiplicato per $-\frac{\lambda}{8}$ dà $-\frac{6}{8}\lambda v^2\chi^2 = -\frac{3}{4}\lambda v^2\chi^2$.
  - Passo 3: esplicitato il segno $-\frac{\partial V}{\partial\chi_1}\chi$ dal legame $\mathcal{L} = T - V$.
  - Passo 4: esplicitato il confronto diretto tra $-\frac{1}{2}m_\chi^2\chi^2$ e $-m^2\chi^2$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Il ``cappello messicano'': instabilità nell'origine e fossato circolare]`
  - `[Oscillazioni radiali, oscillazioni angolari e conteggio dei gradi di libertà]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.4.1` e ripetizione parallela dei 4 passi del Problema 15 e dello schema di sintesi.
- **Refusi meccanici corretti**:
  - Riordinati in `\begin{enumerate}` i 3 elenchi numerati spezzati con equazioni numerate come voci (`1..5` nella Sez. 1, `1..10` nel Passo 2 e `1..6` nel Passo 4).
  - Rimossi 2 doppi `\textbf{\textbf{...}}`; eliminati `\item` spuri sulle equazioni in display del Passo 4 e annidati correttamente i sotto-punti nello schema di sintesi; convertiti corsivi Markdown `*(...)*` in `\textit{...}` (2 occorrenze) e normalizzate virgolette tipografiche.

#### 8.5 `6.5` + `6.5.1` (`63_6_5_massa_chirale.tex`)
- **Passaggi integrati in linea**:
  - Sezione 2: esplicitata la dipendenza esclusiva dalla lunghezza quadrata $\phi_\alpha\phi_\alpha = \vec{\phi}^2 + \sigma^2$.
  - Sezione 3B: esplicitato il meccanismo del doppio segno nel passaggio da $\delta q$ a $\delta\bar{q}$ (aggiunto di $-i\gamma^5 \to +i\gamma^5$, poi anticommutazione con $\gamma^0$ tramite $\{\gamma^5, \gamma^0\} = 0$) e la cancellazione esplicita a coppie dei due contributi ($-i\xi_i\bar{q}\gamma^5\tau_i q\sigma$ con $+i\xi_i\bar{q}\gamma^5\tau_i q\sigma$, e $-\xi_i\phi_i\bar{q}q$ con $+\xi_i\phi_i\bar{q}q$).
  - Sezione 4: esplicitata la sostituzione $-g\bar{q}q\sigma = -g\bar{q}q\left(\frac{|m|}{\sqrt{\lambda}} + \sigma'\right) = -g\frac{|m|}{\sqrt{\lambda}}\bar{q}q - g\bar{q}q\sigma'$ identificando il termine di massa di Dirac $-m_q\bar{q}q$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Il paradosso della massa dei nucleoni e la via d'uscita della SSB]`
  - `[Due modi equivalenti per verificare l'invarianza di Yukawa]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.5.1` e ripetizione parallela della costruzione della Lagrangiana, delle verifiche di invarianza, della SSB e dello schema di sintesi.
- **Refusi meccanici corretti**:
  - **Parentesi quadre perse nei commutatori ripristinate in 2 occorrenze**: `[\tau_i, \tau_j] = 2i\varepsilon_{ijk}\tau_k` e `([\tau_i,\tau_j] - 2i\varepsilon_{ijk}\tau_k)` nella Sezione 3A.
  - Riordinato in `\begin{enumerate}` l'elenco spezzato `1..5` della Sezione 2; eliminati gli `\item` spuri sulle equazioni in display (Sezioni 3A, 3B e 4) e annidati correttamente i sotto-elenchi nella Sezione 4 e nello schema di sintesi; ripristinati spazi mancanti dopo `:` (5 occorrenze); convertiti corsivi Markdown `*(...)*` in `\textit{...}` ripulendo `\textit{ }\textbf{pseudo-NGB}\textit{ }` rotto a riga 123; normalizzate virgolette tipografiche.
  - *Segnalato ma lasciato invariato per fedeltà al sorgente*: il prefattore cubico `-\lambda|m|\sigma'(\vec{\phi}^2 + \sigma'^2)` (come in `6.3`).

### Smoke-test `pdflatex` (Modulo 6 — Parte 1)

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_modulo6_p1.tex` (con `qft2/preamble.tex` e i 5 file fusi `6.1`--`6.5`).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_modulo6_p1.pdf` (23 pagine, 268050 byte). Unici warning innocui: `hyperref` sui simboli matematici nei titoli di sezione per i segnalibri PDF e `rerunfilecheck`.

---

## 9. Merge Modulo 6 — Parte 2A (`6.6`--`6.8`)

- **File risultanti**: `65_6_6_teorema_di_goldstone.tex`, `67_6_7_simmetria_chirale.tex`, `69_6_8_meccanismo_di_higgs.tex`.
- **File rimossi**: `66_6_6_1_teorema_di_goldstone.tex`, `68_6_7_1_simmetria_chirale.tex`, `70_6_8_1_meccanismo_di_higgs.tex`.
- **Aggiornamento indice**: rimossi i 3 `\input` dei file `6.6.1`--`6.8.1` in `qft2/main.tex`.

### Tabella riepilogativa parole (`wc -w`) e box aggiunti

| Coppia | Base (prima) | Rallentato (prima) | Somma iniziale | Risultato (dopo) | Delta vs base | Delta vs somma | Box aggiunti |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `6.6` + `6.6.1` | 1693 | 1593 | 3286 | 1999 | +306 | -1287 | 2 `osservazione`, 0 `esempio` |
| `6.7` + `6.7.1` | 1849 | 1647 | 3496 | 2116 | +267 | -1380 | 2 `osservazione`, 0 `esempio` |
| `6.8` + `6.8.1` | 1406 | 1416 | 2822 | 1718 | +312 | -1104 | 2 `osservazione`, 0 `esempio` |

### Dettaglio per coppia

#### 9.1 `6.6` + `6.6.1` (`65_6_6_teorema_di_goldstone.tex`)
- **Passaggi integrati in linea**:
  - Sezione 2 (Passo 1): separazione esplicita in due termini della derivata del $T$-prodotto (conservazione $\partial^\mu J_{5\mu}^i = 0$ e derivata dei gradini $\theta(\pm x^0)$); esplicitazione del prodotto $\delta(x^0)\delta^{(3)}(\mathbf{x}) = \delta^{(4)}(x)$ e del segno $-(-i) = +i$ nell'integrale.
  - Sezione 3 (Passo 2): risultato esplicito dell'integrale temporale con $\theta(-x^0)$ ($\frac{i}{-q^0 - E_n + i\epsilon} = -\frac{i}{q^0 + E_n - i\epsilon}$) e combinazione del prefattore $i \cdot i = -1$.
  - Sezione 4 (Passo 3): chiarimento sulla selezione degli stati a momento nullo da parte di $(2\pi)^3\delta^{(3)}(\mathbf{P}_n)$.
  - Sezione 5: passaggio esplicito della divergenza $\partial^\mu$ su $e^{-ip\cdot x}$ che porta giù $-ip^\mu$ con $(i)(-i) = +1$ e contrazione $p^\mu p_\mu = p^2 = m_\pi^2$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Strategia della dimostrazione: un oggetto calcolato in due modi]`
  - `[Corrente conservata, vuoto non invariante e ruolo di $f_\pi$]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.6.1` (*"Rifacciamo tutto il Punto 6.6 ... usando solo \$ e \$\$..."*), duplicazione parallela dei due modi, del confronto finale, della verifica con $f_\pi$ e dello schema di sintesi (evitando inoltre la frazione corrotta a riga 96--97 di `6.6.1`).
- **Refusi meccanici corretti**:
  - Eliminati `\item` spuri sulle equazioni in display e relative continuazioni nelle Sezioni 1, 3 e 5 (6 occorrenze).
  - Convertiti in `\begin{enumerate}` gli elenchi numerati in testo piano `1..2` nelle Sezioni 2 e 4.
  - Ripristinati 3 spazi mancanti dopo punteggiatura/chiusura graffa nella Sezione 4 (`):}Affinché`, `2.Ma`, `2.Un'energia`).

#### 9.2 `6.7` + `6.7.1` (`67_6_7_simmetria_chirale.tex`)
- **Passaggi integrati in linea**:
  - Sezione 2 (Verifica immediata): esplicitazione del termine quadratico $\frac{1}{2}(m^2 - \lambda v^2)\phi_i\phi_i = \frac{1}{2}(m^2 - m^2 - \delta m^2)\phi_i\phi_i = -\frac{\delta m^2}{2}\phi_i\phi_i$.
  - Sezione 2 (Passo 1): esplicitazione del $T$-prodotto $T J_{5\mu}^i(x) J_{5\nu}^j(0)$ con funzioni gradino $\theta(\pm x^0)$ e motivazione esplicita dell'uso dell'identità traslazionale (34) per far dipendere $J_{5\nu}^j$ da $x$.
  - Sezione 2 (Passo 2): collegamento esplicito tra $m_\pi \neq 0$ e regolarità di $\Pi_{5\mu\nu}^{ij}(q)$ per $q \to 0$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Dalla simmetria esatta agli pseudo-bosoni di Goldstone]`
  - `[Il ponte tra Problema 17 e relazione GMOR]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.7.1` e ripetizione parallela della Sez. IV.8, del Problema 17, della relazione GMOR e dello schema di sintesi.
- **Refusi meccanici corretti**:
  - **Parentesi quadre perse ripristinate in 11 occorrenze**: dimensione di massa $[\varepsilon] = 3$ (era $\varepsilon = 3$, riga 9) e 10 commutatori nel Problema 17 (`[J_{50}^i(x), J_{5\nu}^j(0)]` $\times 3$, `[\partial^\mu J_{5\mu}^i(0), J_{50}^j(-x)]` $\times 2$, `[J_{50}^i(t=0,\mathbf{x}), \partial^\mu J_{5\mu}^j(0)]`, `[\dot{\phi}_i(0,\mathbf{x}), \phi_j(0)]` $\times 2$, `[\dot{\sigma}(0,\mathbf{x}), \sigma(0)]` $\times 2$).
  - Eliminati `\item` spuri sulle equazioni in display e citazioni orfane (`\item 6, 8.`, `\item 2, 4.`), rimosso numero di citazione orfano isolato `3.` dopo $m_\pi^2 = \delta m^2$ (riga 195).
  - Convertito in `\begin{enumerate}` l'elenco numerato in testo piano `1..3` del Passo 2; rimossi 2 doppi `\textbf{\textbf{...}}` e annidati correttamente i sotto-punti del Problema 17 nello schema di sintesi; convertito corsivo Markdown `*(Nota sui segni: ...)*` in `\textit{...}`; ripristinati 2 spazi mancanti dopo `:` nel Passo 1.

#### 9.3 `6.8` + `6.8.1` (`69_6_8_meccanismo_di_higgs.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: esplicitata l'instabilità di $\phi = 0$, la condizione di minimo $-m^2 + \frac{\lambda}{2}\phi^*\phi = 0$ e la forma estesa $D_\mu\phi = (\partial_\mu - ig A_\mu)\phi = \partial_\mu\phi - ig A_\mu\phi$.
  - Sezione 2: esplicitata la cancellazione $e^{i\theta/v}e^{-i\theta/v} = 1$, la derivata di $e^{i\theta/v}$ che produce $\frac{i}{v}\partial_\mu\theta$ e la somma in quadratura della parte reale e immaginaria pura in $(D_\mu\phi)^*(D^\mu\phi)$.
  - Sezione 4: esplicitato il confronto con il caso $M = 0$ (non invertibile senza gauge-fixing) rispetto al termine $M^2 g^{\mu\nu}$ che rende direttamente invertibile l'operatore cinetico.
  - Sezione 5: esplicitata la dominanza di $k_\mu k_\nu / M^2$ che cancella $k^2$ al denominatore nel limite $k \gg M$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Simmetria globale vs locale: perché il NGB viene ``mangiato'']`
  - `[Gauge unitaria: trasparenza fisica vs problemi nei loop]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.8.1` e ripetizione parallela delle Sezioni 1--5 e dello schema di sintesi; la chiusa discorsiva sul "mangiare il NGB" in `6.8` è stata integrata nel primo box `osservazione`.
- **Refusi meccanici corretti**:
  - Riordinati in `\begin{enumerate}` i 2 elenchi numerati spezzati con equazioni numerate come voci (`1..7` nella Sezione 2 e `1..6` nella Sezione 5).
  - Eliminati `\item` spuri sulle equazioni in display e relative continuazioni nelle Sezioni 3 e 4 (5 occorrenze).
  - Rimosso doppio `\textbf{\textbf{Spettro e Gradi di Libertà:}}` e annidati correttamente i sotto-elenchi nello schema di sintesi finale; convertito corsivo Markdown `*(Nota: ...)*` in `\textit{...}`; ripristinato spazio mancante `10.La` $\to$ `10. La`; normalizzate virgolette tipografiche ```...''`.

### Smoke-test `pdflatex` (Modulo 6 — Parte 2A)

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_modulo6_p2a.tex` (con `qft2/preamble.tex` e i 3 file fusi `6.6`--`6.8`).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_modulo6_p2a.pdf` (15 pagine, 225163 byte). Unici warning innocui: `hyperref` sui simboli matematici nei titoli di sezione per i segnalibri PDF, `rerunfilecheck` e 2 `Overfull \hbox` minori su equazioni lunghe in display.

---

## 10. Merge Modulo 6 — Parte 2B (`6.9`--`6.11`, chiusura dispensa)

- **File risultanti**: `71_6_9_gauge_r_xi.tex`, `73_6_10_fisica_di_higgs.tex`, `75_6_11_bosoni_ed_higgs.tex`.
- **File rimossi**: `72_6_9_1_gauge_r_xi.tex`, `74_6_10_1_modello_georgi_glashow.tex`, `76_6_11_1_simmetria_elettrodebole.tex`.
- **Aggiornamento indice**: rimossi i 3 `\input` dei file `6.9.1`--`6.11.1` in `qft2/main.tex`.

### Tabella riepilogativa parole (`wc -w`) e box aggiunti

| Coppia | Base (prima) | Rallentato (prima) | Somma iniziale | Risultato (dopo) | Delta vs base | Delta vs somma | Box aggiunti |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `6.9` + `6.9.1` | 1546 | 1343 | 2889 | 1849 | +303 | -1040 | 2 `osservazione`, 0 `esempio` |
| `6.10` + `6.10.1` | 1426 | 1278 | 2704 | 1692 | +266 | -1012 | 2 `osservazione`, 0 `esempio` |
| `6.11` + `6.11.1` | 1571 | 1644 | 3215 | 1904 | +333 | -1311 | 2 `osservazione`, 0 `esempio` |

### Dettaglio per coppia

#### 10.1 `6.9` + `6.9.1` (`71_6_9_gauge_r_xi.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: esplicitata $\phi^*\phi = \frac{1}{2}\big[(v+\rho)^2 + b^2\big]$ (correggendo la parentesi quadra omessa in `6.9.1`) e chiarito a fine sezione perché il termine misto $-gv A_\mu \partial^\mu b$ impedisce l'inversione diretta della parte quadratica in propagatori separati.
  - Sezione 2: esplicitata in display la legge di variazione del Goldstone $b^\Lambda = b + \Lambda(v+\rho)$ e richiamato l'effetto di cancellazione del mescolamento tramite la derivata totale $-gv\partial_\mu(bA^\mu)$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Dalla gauge unitaria alla gauge $R_\xi$: il comportamento UV del propagatore]`
  - `[Perché i ghost non si disaccoppiano in una teoria abeliana con SSB]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.9.1` (*"Rifacciamo il Punto 6.9 (Sezione IV.11) da zero..."*) e ripetizione parallela dei 5 passi e dello schema di sintesi (evitando l'annidamento `\textbf{...}` rotto di riga 129 in `6.9.1`).
- **Refusi meccanici corretti**:
  - **Parentesi quadre aperte perse ripristinate in 2 occorrenze nella Sezione 3 (riga 106 di `6.9`)**: `\left(\square + M^2)g^{\mu\nu} - \left(1 - \frac{1}{\xi}\right)\partial^\mu\partial^\nu\right]` $\to$ `\left[(\square + M^2)g^{\mu\nu} - \left(1 - \frac{1}{\xi}\right)\partial^\mu\partial^\nu\right]` e `\left(-k^2 + M^2)g^{\rho\mu} + k^\rho k^\mu\left(1 - \frac{1}{\xi}\right)\right]` $\to$ `\left[(-k^2 + M^2)g^{\rho\mu} + k^\rho k^\mu\left(1 - \frac{1}{\xi}\right)\right]`.
  - Riordinati in `\begin{enumerate}` i 2 elenchi numerati spezzati con equazioni numerate come voci (`1..12` nella Sezione 1 e `1..5` nella Sezione 4); eliminati 2 `\item` spuri sul propagatore di $A_\mu$ e relativa nota nello schema di sintesi; convertito corsivo Markdown `*(Casi notevoli: ...)*` in `\textit{...}`.

#### 10.2 `6.10` + `6.10.1` (`73_6_10_fisica_di_higgs.tex`)
- **Passaggi integrati in linea**:
  - Sezione 1: esplicitata la scrittura vettoriale $\phi = (\phi^1, \phi^2, \phi^3)^T$ (scalare sotto Lorentz, rappresentazione aggiunta di $SU(2)$).
  - Sezione 2: esplicitata la condizione di minimo $-\frac{m^2}{2} + \frac{\lambda}{2}\phi^a\phi^a = 0$.
  - Sezione 3A e 3B: esplicitato lo sviluppo intermedio $\frac{\lambda}{4}(v^2 + 2\langle\phi^a\rangle\rho^a + \rho^a\rho^a)^2$ nel potenziale, la sostituzione $\langle\phi^a\rangle = v\delta^{a3}$ e il fatto che $\partial_\mu\langle\phi^c\rangle = 0$ nella derivata covariante.
  - Sezione 4: esplicitata la catena $-\lambda v^2(\rho^3)^2 = -m^2(\rho^3)^2 = -\frac{1}{2}(2m^2)(\rho^3)^2 \implies m_\rho^2 = 2m^2$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Rotazioni nello spazio interno: perché due generatori si rompono e uno sopravvive]`
  - `[Dal caso abeliano $U(1)$ alla rottura parziale non abeliana]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.10.1` e ripetizione parallela delle Sezioni 1--4 e dello schema di sintesi.
- **Refusi meccanici corretti**:
  - **Parentesi quadra invertita corretta nella Sezione 3B (riga 101 di `6.10`)**: `\frac{1}{2}\big]-ig(A_\mu^b T^b\langle\phi\rangle)^a\big]^2` $\to$ `\frac{1}{2}\big[-ig(A_\mu^b T^b\langle\phi\rangle)^a\big]^2`.
  - Eliminati 6 `\item` spuri sulle equazioni in display e continuazioni (5 nella Sezione 1 e 1 nella Sezione 4); annidati correttamente i sotto-elenchi di *Vuoto e generatori* e *Spettro in gauge unitaria* nello schema di sintesi; normalizzate le virgolette tipografiche ````mangiati''``.

#### 10.3 `6.11` + `6.11.1` (`75_6_11_bosoni_ed_higgs.tex`)
- **Passaggi integrati in linea**:
  - Sezione 2: esplicitata la relazione $\lambda v^2 = 4m^2$ e il confronto diretto $-\frac{1}{2}m_h^2 h^2$ vs $-m^2 h^2 \implies m_h = \sqrt{2}\,m$.
  - Sezione 3: esplicitate le tre matrici di Pauli $\tau^1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $\tau^2 = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}$, $\tau^3 = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ e il calcolo esplicito del modulo quadro $\left|-\frac{igv}{2\sqrt{2}}\sqrt{2}W_\mu^+\right|^2 = \frac{g^2 v^2}{4}W_\mu^+ W^{\mu -}$ e $(-W_\mu^3 + \tan\theta_W B_\mu)^2 = (W_\mu^3 - \tan\theta_W B_\mu)^2$.
  - Sezione 4: esplicitata la comparsa del termine misto $W_\mu^3 B^\mu$ nello sviluppo del quadrato $(W_\mu^3 - \tan\theta_W B_\mu)^2$.
  - Sezione 5: esplicitata la convenzione di normalizzazione del termine di massa del campo vettoriale reale $+\frac{1}{2}m_Z^2 Z_\mu Z^\mu$ a confronto con il campo vettoriale complesso $+m_W^2 W_\mu^+ W^{\mu -}$.
- **Box aggiunti (2 `osservazione`)**:
  - `[Ipercarica $U(1)_Y$ vs elettromagnetismo $U(1)_{\text{EM}}$]`
  - `[Perché la rotazione ortogonale di angolo $\theta_W$ isola il fotone]`
- **Duplicati e residui colloquiali rimossi**: apertura da chat di `6.11.1` (*"Rifacciamo il Punto 6.11 (Sezione IV.13) da zero..."*) e ripetizione parallela delle Sezioni 1--6 e dello schema di sintesi (evitando il doppio `\textbf{\textbf{...}}` di riga 27 in `6.11.1`). Verificata la coda di `6.11.1`: nessun residuo colloquiale testuale presente; preservato il commento strutturale `% === FINE RACCOLTA INTEGRALE (76/76 lezioni) ===` in chiusura di `75_6_11_bosoni_ed_higgs.tex`.
- **Refusi meccanici corretti**:
  - Rimossi 2 numeri di citazione orfani isolati dopo equazioni in display `$$...$$` (righe 7 e 195 di `6.11`, spostandoli inline sulla frase introduttiva).
  - Ripulito corsivo rotto `\textit{ }\textbf{ipercarica}\textit{ }(hypercharge)` $\to$ `\textbf{ipercarica} (\textit{hypercharge})` (riga 9).
  - Riordinato in `\begin{enumerate}` l'elenco numerato spezzato `1..4` nella Sezione 3; eliminati 8 `\item` spuri su equazioni in display e continuazioni (3 nella Sezione 1, 3 nella Sezione 5, 2 nello schema di sintesi); normalizzate le virgolette tipografiche ````mangiati''``.

### Smoke-test `pdflatex` (Modulo 6 — Parte 2B)

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_modulo6_p2b.tex` (con `qft2/preamble.tex` e i 3 file fusi `6.9`--`6.11`).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_modulo6_p2b.pdf` (14 pagine, 211026 byte). Unici warning innocui: `hyperref` sui simboli matematici nei titoli di sezione per i segnalibri PDF, `rerunfilecheck` e 5 `Overfull \hbox` minori su equazioni/formule lunghe ereditate dai sorgenti.

---

## 11. Pulizia Meccanica File Singoli (Moduli 1--3) e Fix Puntuali Modulo 6

Passata chirurgica di sola pulizia meccanica (nessuna riscrittura della prosa, nessun taglio di contenuto scientifico, nessun nuovo box `tcolorbox`, tutti i blocchi `\begin{verbatim}...\end{verbatim}` preservati intatti).

### A. Fix puntuali nel Modulo 6 (3 file)

1. **`59_6_3_simmetria_spontanea.tex`** (1 fix):
   - Verificato il potenziale $V(\sigma, \vec{\phi}) = \frac{m^2}{2}(\sigma^2 + \vec{\phi}^2) + \frac{\lambda}{4}(\sigma^2 + \vec{\phi}^2)^2$ con $v = |m|/\sqrt{\lambda}$: nello sviluppo di $-V$ attorno a $\sigma = v + \sigma'$, corretto il prefattore del termine cubico da $-\lambda|m|\sigma'(\vec{\phi}^2 + \sigma'^2)$ a $-\sqrt{\lambda}|m|\sigma'(\vec{\phi}^2 + \sigma'^2)$ (riga 129).
2. **`63_6_5_massa_chirale.tex`** (2 fix):
   - Verificata la medesima convenzione del potenziale con $v = |m|/\sqrt{\lambda}$: corretto il prefattore del termine cubico da $-\lambda|m|\sigma'(\vec{\phi}^2 + \sigma'^2)$ a $-\sqrt{\lambda}|m|\sigma'(\vec{\phi}^2 + \sigma'^2)$ in entrambe le occorrenze (sviluppo di $-V$ a riga 116 e Lagrangiana finale $\mathcal{L}$ a riga 127).
3. **`75_6_11_bosoni_ed_higgs.tex`** (3 fix):
   - Rimossi i 2 residui di citazione NotebookLM non matematici precedentemente spostati inline (`partendo dal gruppo di simmetria 1:` $\to$ `partendo dal gruppo di simmetria:` a riga 5; `dalla relazione 6:` $\to$ `dalla relazione:` a riga 191).
   - Rimosso il commento strutturale obsoleto `% === FINE RACCOLTA INTEGRALE (76/76 lezioni) ===` in chiusura del file.

### B. Pulizia meccanica sui 16 file singoli (Moduli 1--3)

1. **`01_1_1_campi_quantistici.tex`** (13 fix):
   - Ripristinate le parentesi quadre perse in 10 commutatori (ETCR, equazioni di Heisenberg, algebra $a, a^\dagger, b, b^\dagger$, $[Q, a^\dagger]$ e $[Q, b^\dagger]$).
   - Rimossi 2 `\item` spuri davanti a equazioni in display `$$...$$` nella Sez. 2B ($T^{00}$, $T^{0i}$).
   - Convertito lo schema di sintesi CSV (Sez. finale) in tabella LaTeX `tabularx` + `booktabs`.
2. **`02_1_2_campo_coulombiano.tex`** (8 fix):
   - Ripristinate le parentesi quadre perse in 4 commutatori (`[A^0, \Pi^0]`, `[A^0, 0]`, `[a, a]`, `[a^\dagger, a^\dagger]`, `[a^\dagger, a] = -[a, a^\dagger]`).
   - Corretti 2 pedici corrotti (`\hat{k}_j`, `\delta_{ij}`) e il grassetto/corsivo rotto `\textit{ }\textbf{proiettore trasverso}\textbf{...}` (riga 37).
   - Convertiti 2 corsivi Markdown `*(...)*` / `*"..."*` in `\textit{...}`.
3. **`03_1_3_gauge_covariante.tex`** (10 fix):
   - Convertiti 2 corsivi Markdown `*...*` in `\textit{...}` (testo del Problema 2).
   - Riordinati in `\begin{enumerate}` 3 elenchi numerati in testo semplice/spezzati (`1..8` nel Passo 1, `1..4` nel Passo 3, `1..12` nella Sez. 4).
   - Rimossi 4 `\item` spuri sulle equazioni in display nel Passo 3.
   - Convertita la tabella CSV di sintesi in `tabularx` + `booktabs` correggendo i pedici corrotti `\mathcal{L}_\xi` e `\partial_\mu`.
4. **`04_1_4_fermioni_e_spinori.tex`** (13 fix):
   - Ripristinate le parentesi quadre perse in 2 righe di commutatori dell'algebra di Lorentz ($[J_i, J_j]$, $[J_i, K_j]$, $[K_i, K_j]$, $[J^\pm_i, J^\pm_j]$, $[J^+_i, J^-_j]$).
   - Corretti pedici corrotti (`SU(2)_+`, `SU(2)_-` in 2 punti; `\bar{v}_r`, `\bar{u}_r`, `\delta_{rs}`) e rimossi 4 asterischi Markdown spuri attorno alle equazioni (righe 261--275).
   - Riordinato in `\begin{enumerate}` l'elenco numerato spezzato `1..21` della dimostrazione di completezza.
   - Convertite le 2 tabelle CSV finali in tabelle LaTeX `tabularx` + `booktabs`.
5. **`06_1_5_1_guida_problema_sette.tex`** (2 fix; blocco `verbatim` preservato intatto):
   - Convertito l'elenco numerato `1..3` in `\begin{enumerate}`.
   - Annidati correttamente i sotto-elenchi nella Sezione 2.
6. **`08_2_1_calcoli_qed.tex`** (11 fix; blocco `verbatim` preservato intatto):
   - Convertito l'elenco `1..2` in `\begin{enumerate}`; corretto `\textbf{...\textbf{...}}` annidato rotto (riga 21).
   - Convertiti 3 corsivi Markdown / asterischi spuri in `\textit{...}` (righe 60, 68--72, 146).
   - Ripristinate le parentesi quadre in 3 commutatori delle derivate covarianti (`[D_\mu, D_\nu]`) e nella traccia `\text{Tr}[\dots]`.
   - Rimossi 3 `\item` spuri sulle formule dei propagatori e corretti gli spazi mancanti dopo `:` nelle linee esterne (e refuso `fermiore` $\to$ `fermione`).
7. **`09_2_2_sezione_d_urto.tex`** (10 fix; blocco `verbatim` preservato intatto):
   - Convertiti in `\begin{enumerate}` l'elenco `1..3` iniziale (correggendo `\textbf{...\textbf{...}}`) e l'elenco spezzato `1..10` del Passo 3 (con spazi dopo `:`).
   - Corretti 4 pedici corrotti (`|\vec{p}_j|^2`, `P_{in}`, `\vec{p}_2`, `E_{tot}^2`), rimossi 6 asterischi spuri su formule e convertiti 2 corsivi Markdown nel testo del Problema 4 in `\textit{...}`.
8. **`10_2_3_indipendenza_di_gauge.tex`** (6 fix; blocco `verbatim` preservato intatto):
   - Convertito il corsivo Markdown nel testo del Problema 3 in `\textit{...}` e l'elenco `1..2` in `\begin{enumerate}`.
   - Ripristinate le parentesi quadre mancanti nei segni meno del Diagramma B (`[-(\not{p}_1 - \not{q}_5 - m)]` e `-[(p_1 - q_5)^2 - m^2]`, righe 105 e 109).
   - Rimossi gli `\item` spuri nella Sez. 3 e annidati i sotto-punti nella Sez. 4.
9. **`11_2_4_bhabha_scattering.tex`** (19 fix; blocco `verbatim` preservato intatto):
   - Convertiti 3 elenchi in testo semplice/spezzati (`1..2`, `1..8`, `1..3`) in `\begin{enumerate}`.
   - Rimossi 5 `\item` spuri su equazioni/continuazioni; convertiti 4 corsivi Markdown nel testo del Problema 5 in `\textit{...}`.
   - Ripristinata la parentesi quadra aperta mancante in `\left[(s+t)^2 \dots \right]` in 2 occorrenze (righe 65 e 188) e ripristinate le parentesi quadre in 8 occorrenze di `\text{Tr}[\dots]`.
   - Corretti gli spazi mancanti dopo punteggiatura/citazioni (righe 245 e 247).
10. **`12_2_5_fisica_qed.tex`** (13 fix; blocco `verbatim` preservato intatto):
    - Convertiti in `\begin{enumerate}` l'elenco iniziale `1..2` e l'elenco spezzato `1..6` del limite ultrarelativistico.
    - Corretti 2 `\textbf{...\textbf{...}}` annidati rotti (righe 5 e 87) e rimossi gli `\item` spuri sulle equazioni/continuazioni (Sez. 3 e Passo 4).
    - Convertiti 2 corsivi Markdown nel testo del Problema 6 in `\textit{...}`, corretti i pedici corrotti `\bar{\nu}_e \nu_\mu` e ripristinate le parentesi quadre in `\text{Tr}[\dots m_\mu \dots]`.
11. **`13_3_1_teorema_di_lehmann.tex`** (9 fix; entrambi i blocchi `verbatim` preservati intatti):
    - Convertiti in `\begin{enumerate}` l'elenco spezzato `1..4` iniziale e l'elenco `1..3` del Passo 1.
    - Convertito il corsivo Markdown con `\textit{ }` rotto a riga 26 in `\textit{...}`.
    - Rimossi gli `\item` spuri e corretti gli spazi mancanti dopo punteggiatura nelle Sezioni 3A e 3B.
12. **`16_3_3_polarizzazione_vuoto.tex`** (22 fix; blocco `verbatim` preservato intatto):
    - Convertiti 5 corsivi Markdown del testo del Problema 8 in `\textit{...}` e 2 elenchi (`1..6`, `1..2`) in `\begin{enumerate}`.
    - Ripristinate le parentesi quadre in 9 occorrenze di `\text{Tr}[\dots]` e in 6 formule chiave (`[(\not{q}+\not{k}-m)-(\not{k}-m)]`, `[xA+(1-x)B]^2`, `x[(q+k)^2-m^2]+(1-x)[k^2-m^2]`, `[k^2-\Delta+i\epsilon]^2`, `[m^2-x(1-x)q^2]`, `q^2[1-\Pi^R(q^2)]`).
    - Ripristinati gli intervalli corrotti `x \in 30` $\to$ `x \in [0, 1]` (3 occorrenze) e `y \in [-\beta/2, \beta/2]`; corretti spazi mancanti dopo punteggiatura.
13. **`23_3_7_rinormalizzazione_qed.tex`** (12 fix; blocco `verbatim` preservato intatto):
    - Convertiti in `\begin{enumerate}` l'elenco `1..3` iniziale e l'elenco spezzato `1..9` della Sez. 2.
    - Convertita la tabella CSV dei 7 diagrammi 1PI `(a)`--`(g)` in `tabularx` + `booktabs`.
    - Annidati i sotto-punti nella Sez. 5 e corretti 8 spazi mancanti dopo punteggiatura/formule.
14. **`24_3_8_teorie_efficaci.tex`** (24 fix; blocco `verbatim` preservato intatto):
    - Ripristinate le parentesi quadre delle dimensioni di massa in 16 espressioni (`[e]`, `[g]`, `[S]`, `[d^4x]`, `[\mathcal{L}]`, `[\partial_\mu]`, `[\phi]`, `[A_\mu]`, `[\psi]`, `[\mathcal{O}_i]`, `[g_i]`, `[m]`, `[\mu]`, `[\bar{\psi}i\not{D}\psi]`, `[(\bar{\psi}i\not{D}\psi)^2]`, `[\lambda]`, `[G_F]`).
    - Convertito l'elenco `1..3` in `\begin{enumerate}`, rimossi 7 `\item` spuri su equazioni/continuazioni e corretti 4 spazi mancanti dopo i punti.
15. **`27_3_10_gruppo_rinormalizzazione.tex`** (1 fix; blocco `verbatim` preservato intatto):
    - Inserito lo spazio mancante dopo `\textbf{L'intuizione fisica (Screening del Vuoto):}` (riga 134).
16. **`28_3_11_gruppo_rinormalizzazione_qcd.tex`** (25 fix; blocco `verbatim` preservato intatto):
    - Convertiti in `\begin{enumerate}` 3 elenchi in testo semplice/spezzati (`1..4`, `1..10`, `1..12`).
    - Convertiti 8 corsivi Markdown `*...*` del testo del Problema 13 in `\textit{...}`.
    - Ripristinate le parentesi quadre perse in 5 espressioni algebriche del Punto 2B (`[c_2 + c_1 b L]`, `[c_3 + 2c_2 b L + c_1\bar{b} L + c_1 b^2 L^2]`, `[b^2 L^2 - \bar{b} L]`).
    - Rimossi 10 `\item` spuri su equazioni in display e annidati correttamente i sotto-elenchi nei Punti 2B e 4.
    - Convertita la tabella numerica CSV comparativa del Punto 4 in `tabularx` + `booktabs` e corretti 3 spazi mancanti dopo `:`.

### Smoke-test `pdflatex` (19 file modificati)

- **Comando**: `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/qft2_smoke /tmp/qft2_smoke/test_cleanup.tex` (includendo `qft2/preamble.tex` e tutti i 19 file modificati).
- **Esito**: **OK (exit code 0, 0 errori fatali)** — prodotto `/tmp/qft2_smoke/test_cleanup.pdf` (109 pagine, 643336 byte).

---

## 12. Verifica strutturale, compilazione integrale e rifinitura margini

### Controllo 1:1 `qft2/lezioni/` vs `qft2/main.tex`

- **Lezioni totali**: **46** file `.tex` in `qft2/lezioni/`, tutti inclusi esattamente una volta in `qft2/main.tex` nell'ordine corretto (0 file orfani, 0 `\input` rotti, 0 duplicati).
- **Conteggio parole totale (`wc -w qft2/lezioni/*.tex`)**: **92.800** parole.

### Compilazione integrale e PDF finale

- **Comando**: `latexmk -pdf -outdir=build -interaction=nonstopmode -halt-on-error main.tex` (eseguito in `qft2/`).
- **Esito**: **OK (exit code 0)**.
- **PDF finale**: `qft2/QFT2_Dispensa.pdf` (copiato da `qft2/build/main.pdf`) — **271 pagine**, **1.391.591 byte (1,33 MB)**.

### Fix applicati agli `Overfull \hbox`

1. `qft2/lezioni/11_2_4_bhabha_scattering.tex`: convertita l'equazione isolata di $|\mathcal{M}_s|^2$ (riga 118) in ambiente `multline*` (eliminato sforamento da `58.15pt`).
2. `qft2/lezioni/14_3_2_campi_e_rinormalizzazione.tex`: spezzata con `align*` l'espansione di Dyson per $S(p)$ (riga 96; eliminato sforamento da `43.61pt`).
3. `qft2/lezioni/31_4_2_oscillatore_armonico.tex`: spezzata con `align*` l'equazione di $\dot{q}_{\text{cl}}(T)$ (riga 62; eliminato sforamento da `131.59pt`).
4. `qft2/lezioni/33_4_3_teoria_dei_campi.tex`: spezzate con `align*` e `multline*` 6 equazioni lunghe (righe 68, 71, 123, 152, 155, 165; eliminati sforamenti fino a `186.19pt`).
5. `qft2/lezioni/65_6_6_teorema_di_goldstone.tex`: spezzate con `multline*` le due espressioni di $\Delta_{5\mu}^{ij}(q)$ (righe 106 e 123; eliminati sforamenti da `25.75pt` e `40.11pt`).
6. `qft2/lezioni/71_6_9_gauge_r_xi.tex`: spezzate con `multline*` le equazioni per $\frac{\lambda}{4}(\phi^*\phi)^2$, $|D_\mu\phi|^2$ e $\mathcal{L}$ (righe 32, 47, 118) e sostituito `\left[...\right]` con `\bigl[...\bigr]` + `\allowbreak` nella formula inline del propagatore di $A_\mu$ (riga 138; eliminati sforamenti da `36.24pt`, `75.37pt`, `43.15pt` e `59.85pt`).

### Riepilogo errori e warning residui (`qft2/build/main.log`)

- **Errori fatali (`!`)**: **0**
- **`Missing character:`**: **0**
- **Riferimenti non risolti (`??` / `undefined`)**: **0**
- **`Overfull \hbox` > 20pt**: ridotti da **17** (di cui 12 > 40pt, massimo `186.19pt`) a **2** (0 > 40pt, massimo residuo **`32.45pt`** in `12_2_5_fisica_qed.tex` righe 20--21 e `23.04pt` in `02_1_2_campo_coulombiano.tex` righe 70--72).
- **Warning residui**: solo warning innocui di `hyperref` sui token matematici nei titoli di sezione per i segnalibri PDF.
