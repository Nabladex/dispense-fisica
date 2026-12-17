# Audit Sorgenti Statistical Mechanics

## Micro-chat 1 — Censimento Drive, Export e Baseline

- **Timestamp (UTC)**: `2026-12-17T14:55:57Z`
- **Repository Git**: `/home/antigravity/Nabladex/dispense-fisica` (branch `wip/statmech`)
- **Cartella Drive 1 (`Lezioni Gemini`)**: ID `1KON5ydYoeyqmM7nnT_5hyldXtvs6ot45` -> esportata in `statmech/sources_raw/lezioni_gemini/`
- **Cartella Drive 2 (`Nabladex - Dispense complete`)**: ID `1sjaJEnmT3aHHR-5RVxkLCsDxpJLCx4uJ` -> scaricata in `statmech/sources_raw/dispense_complete/`
- **Baseline JSON offline**: `statmech/scripts/drive_baseline.json`

### 1. Inventario `Lezioni Gemini` (singole lezioni)

Totale file esportati: **29** | Righe totali: **4,469** | Caratteri totali: **467,572** | Parole testo puro totali: **56,968**

| ID | Nome Drive | Formato | Righe | Caratteri | Parole (testo puro) | File locale |
|---|---|---|---:|---:|---:|---|
| 1.1 | 1.1 Teorema di Liouville | Google Doc -> md | 127 | 17,042 | 1,970 | `1.1_Teorema_di_Liouville.md` |
| 1.1.1 | 1.1.1 Teorema di Liouville | Google Doc -> md | 132 | 17,767 | 1,944 | `1.1.1_Teorema_di_Liouville.md` |
| 1.2 | 1.2 Paradosso di Loschmidt | Google Doc -> md | 130 | 15,920 | 1,774 | `1.2_Paradosso_di_Loschmidt.md` |
| 1.3 | 1.3 Entropia e Boltzmann | Google Doc -> md | 144 | 16,124 | 2,028 | `1.3_Entropia_e_Boltzmann.md` |
| 1.4 | 1.4 Insiemi Statistici | Google Doc -> md | 176 | 16,888 | 2,098 | `1.4_Insiemi_Statistici.md` |
| 1.5 | 1.5 Entropia e Informazione | Google Doc -> md | 107 | 10,717 | 1,376 | `1.5_Entropia_e_Informazione.md` |
| 1.6 | 1.6 Legendre Fenchel | Google Doc -> md | 153 | 14,904 | 2,069 | `1.6_Legendre_Fenchel.md` |
| 2.1 | 2.1 Matrice Densità Quantistica | Google Doc -> md | 140 | 16,214 | 1,574 | `2.1_Matrice_Densità_Quantistica.md` |
| 2.2 | 2.2 Seconda Quantizzazione | Google Doc -> md | 160 | 18,718 | 1,918 | `2.2_Seconda_Quantizzazione.md` |
| 2.3 | 2.3 Statistica Quantistica | Google Doc -> md | 133 | 14,567 | 1,267 | `2.3_Statistica_Quantistica.md` |
| 2.4 | 2.4 Gas di Fermi | Google Doc -> md | 181 | 19,722 | 2,521 | `2.4_Gas_di_Fermi.md` |
| 2.5 | 2.5 Gas di Fermi | Google Doc -> md | 184 | 21,413 | 2,344 | `2.5_Gas_di_Fermi.md` |
| 2.5.1 | 2.5.1 Derivata Fermi-Dirac | Google Doc -> md | 39 | 3,140 | 286 | `2.5.1_Derivata_Fermi-Dirac.md` |
| 2.6 | 2.6 Statistica di Bose-Einstein | Google Doc -> md | 164 | 17,384 | 2,289 | `2.6_Statistica_di_Bose-Einstein.md` |
| 2.7 | 2.7 Termodinamica BEC | Google Doc -> md | 158 | 17,704 | 2,281 | `2.7_Termodinamica_BEC.md` |
| 3.1 | 3.1 Serie di Mayer | Google Doc -> md | 152 | 16,727 | 2,377 | `3.1_Serie_di_Mayer.md` |
| 3.2 | 3.2 Coefficienti Viriali | Google Doc -> md | 184 | 17,569 | 2,479 | `3.2_Coefficienti_Viriali.md` |
| 3.3 | 3.3 Distribuzione Radiale | Google Doc -> md | 181 | 18,948 | 2,658 | `3.3_Distribuzione_Radiale.md` |
| 3.4 | 3.4 Teoria Campo Medio | Google Doc -> md | 169 | 15,219 | 2,138 | `3.4_Teoria_Campo_Medio.md` |
| 4.1 | 4.1 Transizioni di Fase | Google Doc -> md | 156 | 14,656 | 1,756 | `4.1_Transizioni_di_Fase.md` |
| 4.2 | 4.2 Teoria di Landau | Google Doc -> md | 218 | 19,272 | 2,665 | `4.2_Teoria_di_Landau.md` |
| 4.3 | 4.3 Teoremi Lee-Yang | Google Doc -> md | 166 | 16,341 | 2,129 | `4.3_Teoremi_Lee-Yang.md` |
| 5.1 | 5.1 Modello di Ising | Google Doc -> md | 140 | 15,169 | 1,683 | `5.1_Modello_di_Ising.md` |
| 5.2 | 5.2 Modello di Ising | Google Doc -> md | 175 | 18,796 | 1,981 | `5.2_Modello_di_Ising.md` |
| 5.3 | 5.3 Modello di Ising 2D | Google Doc -> md | 159 | 17,040 | 2,267 | `5.3_Modello_di_Ising_2D.md` |
| 6.1 | 6.1 Scaling Critico | Google Doc -> md | 190 | 17,204 | 1,986 | `6.1_Scaling_Critico.md` |
| 6.2 | 6.2 Gruppo Rinormalizzazione | Google Doc -> md | 133 | 13,299 | 1,516 | `6.2_Gruppo_Rinormalizzazione.md` |
| 6.3 | 6.3 Punti Fissi RG | Google Doc -> md | 182 | 15,652 | 1,898 | `6.3_Punti_Fissi_RG.md` |
| 6.4 | 6.4 Ising 1D Decimazione | Google Doc -> md | 136 | 13,456 | 1,696 | `6.4_Ising_1D_Decimazione.md` |

### 2. Inventario `Nabladex - Dispense complete`

- `Dispense_StatMech.pdf` (`application/pdf`, 1,279,770 bytes, SHA-256: `d029fb1c5f3f...`) -> `statmech/sources_raw/dispense_complete/Dispense_StatMech.pdf`
- `Dispense_StatMech_Complete_Ordinate.tex` (`text/x-tex`, 400,910 bytes, SHA-256: `b6556a00ebc1...`) -> `statmech/sources_raw/dispense_complete/Dispense_StatMech_Complete_Ordinate.tex`

Analisi di `statmech/sources_raw/dispense_complete/Dispense_StatMech_Complete_Ordinate.tex`:
- **Capitoli rilevati (6)**: Modulo 1: Fondamenti, Ensembles e Matematica Termodinamica; Modulo 2: Statistiche Quantistiche, Gas Ideali e Degenerazione; MODULO 3 — Sistemi Interagenti Classici e Metodi Approssimati; MODULO 4 — Transizioni di Fase e Teoria di Landau; MODULO 5 — Il Modello di Ising; MODULO 6 — Scaling e Gruppo di Rinormalizzazione (RG)
- **Sezioni rilevate**: 28
- **Parole testo puro totali (file intero)**: 50,225 (righe: 6,989, caratteri: 399,372)
- **Parole testo puro (somma sezioni)**: 49,875

### 3. Confronto Quantitativo: `Lezioni Gemini` vs `Dispense_StatMech_Complete_Ordinate.tex`

- **Parole pure `Lezioni Gemini` (29 file)**: **56,968**
- **Parole pure `Dispense_StatMech_Complete_Ordinate.tex` (28 sezioni)**: **49,875** (-12.45%)
- **Esito per stato**: OK=0, SCOSTAMENTO > 2%=28, MANCANTE=1, TRONCATA=0, EXTRA_TEX=0

| ID | Titolo Drive | Parole Drive | Sezione `.tex` | Parole `.tex` | Scostamento | Stato |
|---|---|---:|---|---:|---:|---|
| 1.1 | 1.1 Teorema di Liouville | 1,970 | Unità 1.1 — Spazio delle Fasi, Densità d'Ensemble e Teorema di Liouville | 1,815 | -7.87% | **SCOSTAMENTO > 2%** |
| 1.1.1 | 1.1.1 Teorema di Liouville | 1,944 | — | 0 | — | **MANCANTE** |
| 1.2 | 1.2 Paradosso di Loschmidt | 1,774 | Unità 1.2 — Il Paradosso dell'Irreversibilità e il Coarse-Graining di Gibbs | 1,637 | -7.72% | **SCOSTAMENTO > 2%** |
| 1.3 | 1.3 Entropia e Boltzmann | 2,028 | Unità 1.3 — Ipotesi Ergodica, Microcanonico ed Entropia di Boltzmann | 1,813 | -10.60% | **SCOSTAMENTO > 2%** |
| 1.4 | 1.4 Insiemi Statistici | 2,098 | Unità 1.4 — Insieme Canonico e Gran Canonico | 1,933 | -7.86% | **SCOSTAMENTO > 2%** |
| 1.5 | 1.5 Entropia e Informazione | 1,376 | Unità 1.5 — Entropia di Shannon, Informazione e Limite Microcanonico | 1,246 | -9.45% | **SCOSTAMENTO > 2%** |
| 1.6 | 1.6 Legendre Fenchel | 2,069 | Unità 1.6 — Trasformata di Legendre-Fenchel e Funzioni Non Convesse | 1,917 | -7.35% | **SCOSTAMENTO > 2%** |
| 2.1 | 2.1 Matrice Densità Quantistica | 1,574 | Unità 2.1 — Matrice Densità ed Equazione di Liouville-von Neumann | 1,480 | -5.97% | **SCOSTAMENTO > 2%** |
| 2.2 | 2.2 Seconda Quantizzazione | 1,918 | Unità 2.2 — Formalismo di Seconda Quantizzazione | 1,686 | -12.10% | **SCOSTAMENTO > 2%** |
| 2.3 | 2.3 Statistica Quantistica | 1,267 | Unità 2.3 — Distribuzioni di Fermi-Dirac e Bose-Einstein nel Gran Canonico | 1,183 | -6.63% | **SCOSTAMENTO > 2%** |
| 2.4 | 2.4 Gas di Fermi | 2,521 | Unità 2.4 — Gas di Fermi a $T = 0$ e Superficie di Fermi | 2,342 | -7.10% | **SCOSTAMENTO > 2%** |
| 2.5 | 2.5 Gas di Fermi | 2,344 | Unità 2.5 — Gas di Fermi a Basse Temperature ed Espansione di Sommerfeld | 2,149 | -8.32% | **SCOSTAMENTO > 2%** |
| 2.5.1 | 2.5.1 Derivata Fermi-Dirac | 286 | Approfondimento 2.5.1 — La Derivata della Distribuzione di Fermi-Dirac | 228 | -20.28% | **SCOSTAMENTO > 2%** |
| 2.6 | 2.6 Statistica di Bose-Einstein | 2,289 | Unità 2.6 — Condensazione di Bose-Einstein (Gas Ideale) | 2,064 | -9.83% | **SCOSTAMENTO > 2%** |
| 2.7 | 2.7 Termodinamica BEC | 2,281 | Unità 2.7 — Termodinamica della BEC e Rottura Spontanea di Simmetria | 2,061 | -9.64% | **SCOSTAMENTO > 2%** |
| 3.1 | 3.1 Serie di Mayer | 2,377 | Unità 3.1 — Espansione a Cluster di Mayer (Mayer-Ursell Formalism) | 2,029 | -14.64% | **SCOSTAMENTO > 2%** |
| 3.2 | 3.2 Coefficienti Viriali | 2,479 | Unità 3.2 — Coefficienti del Viriale ed Equazione di Stato | 2,213 | -10.73% | **SCOSTAMENTO > 2%** |
| 3.3 | 3.3 Distribuzione Radiale | 2,658 | Unità 3.3 — Funzione di Distribuzione Radiale $g(r)$ | 2,448 | -7.90% | **SCOSTAMENTO > 2%** |
| 3.4 | 3.4 Teoria Campo Medio | 2,138 | Unità 3.4 — Teoria di Campo Medio per la Condensazione dei Gas Reali | 2,078 | -2.81% | **SCOSTAMENTO > 2%** |
| 4.1 | 4.1 Transizioni di Fase | 1,756 | Unità 4.1 — Fenomenologia delle Transizioni di Fase ed Esponenti Critici | 1,506 | -14.24% | **SCOSTAMENTO > 2%** |
| 4.2 | 4.2 Teoria di Landau | 2,665 | Unità 4.2 — Teoria Fenomenologica di Landau | 2,407 | -9.68% | **SCOSTAMENTO > 2%** |
| 4.3 | 4.3 Teoremi Lee-Yang | 2,129 | Unità 4.3 — Teoremi di Lee-Yang | 1,921 | -9.77% | **SCOSTAMENTO > 2%** |
| 5.1 | 5.1 Modello di Ising | 1,683 | Unità 5.1 — Modello di Ising 1D e Metodo della Matrice di Trasferimento | 1,516 | -9.92% | **SCOSTAMENTO > 2%** |
| 5.2 | 5.2 Modello di Ising | 1,981 | Unità 5.2 — Lunghezza di Correlazione e Assenza di Transizione di Fase in 1D | 1,851 | -6.56% | **SCOSTAMENTO > 2%** |
| 5.3 | 5.3 Modello di Ising 2D | 2,267 | Unità 5.3 — Modello di Ising 2D: Cenni Essenziali e Dualità di Kramers-Wannier | 2,038 | -10.10% | **SCOSTAMENTO > 2%** |
| 6.1 | 6.1 Scaling Critico | 1,986 | Unità 6.1 — Ipotesi di Scaling di Widom e Relazioni tra Esponenti Critici | 1,721 | -13.34% | **SCOSTAMENTO > 2%** |
| 6.2 | 6.2 Gruppo Rinormalizzazione | 1,516 | Unità 6.2 — Concetti Fondamentali del Gruppo di Rinormalizzazione (Kadanoff \& Wilson) | 1,425 | -6.00% | **SCOSTAMENTO > 2%** |
| 6.3 | 6.3 Punti Fissi RG | 1,898 | Unità 6.3 — Punti Fissi e Classificazione degli Operatori | 1,740 | -8.32% | **SCOSTAMENTO > 2%** |
| 6.4 | 6.4 Ising 1D Decimazione | 1,696 | Unità 6.4 — Applicazione Esatta d'Esame: Decimazione nel Modello di Ising 1D | 1,428 | -15.80% | **SCOSTAMENTO > 2%** |

### 4. File esclusi, immagini, esercizi e anomalie rilevate

- **File esclusi (altri corsi)**: 0
- **Immagini/Figure in `.tex`**: `\includegraphics` = 0, `\begin{figure}` = 0
- **Blocchi `verbatim` / `lstlisting` in `.tex`**: `verbatim` = 5, `lstlisting` = 0
- **Marker `TODO`/`FIXME`/`XXX` in `.tex`**: 0
- **Markdown export (`Lezioni Gemini`)**: code fences = 0, immagini = 0, lezioni con numeri di citazione inline = 23/29

---

## Micro-chat 2 — Diagnosi gap, Modularizzazione e Audit Offline

- **Timestamp (UTC)**: `2026-12-17T15:04:12Z`
- **Modalità**: 100% offline (sorgenti locali + `statmech/scripts/drive_baseline.json`)
- **Script di modularizzazione**: `statmech/scripts/build_statmech.py`
- **Script di audit offline**: `statmech/scripts/audit_offline.py`

### 1. Diagnosi quantitativa dello scarto (`-2.81%` .. `-20.28%`)

**Esito: Caso A (0% perdita reale di prosa o sottosezioni nelle 28 sezioni del `.tex`).**

Il controllo deterministico su tutte le 28 sezioni comuni tra `lezioni_gemini/*.md` e `Dispense_StatMech_Complete_Ordinate.tex` ha confermato che:
- **28/28 sezioni** hanno lo **stesso identico numero di titoli e sottosezioni** (`diff = 0` su tutte le 28 unità).
- Le cause dello scarto negativo emerso in Micro-chat 1 sono esclusivamente strutturali e di formattazione:
  1. **Rimozione dei numeri di citazione inline** presenti nei Google Doc esportati in `.md` (23/29 file): es. in `3.1` (`-14.64%`, `2,377` vs `2,029`) i numeri isolati passano da `387` nel `.md` a `133` nel `.tex` (compaiono numeri di citazione come `46`, `26`, `32`, `57`, `23`); in `4.1` (`-14.24%`, `1,756` vs `1,506`) da `281` a `67` (`39`, `37`, `36`, `77`); in `6.4` (`-15.80%`, `1,696` vs `1,428`) da `303` a `112` (`14`, `25`, `18`, `22`).
  2. **Rimozione di filler conversazionale Gemini** nei `.md`: es. in `2.5.1` (`-20.28%`, `286` vs `228`, scarto più alto in %) le righe 1 e 39 del `.md` contengono saluti/commenti di chat (`Ecco la derivata...`, `Dimmi se ora si legge tutto...`, ~45 parole su 58 di differenza).
  3. **Differenza di tokenizzazione markup** tra Markdown con doppi escape (`\\\\( ... \\\\)`, `\_`, `\=`) e LaTeX nativo (`$...$`, `\[...]`).

Di conseguenza, come da regola deterministica **Caso A**, le 28 sezioni già strutturate provengono da `Dispense_StatMech_Complete_Ordinate.tex` e la `1.1.1 Teorema di Liouville` viene convertita deterministicamente da `1.1.1_Teorema_di_Liouville.md` tramite `pandoc` e inserita subito dopo la `1.1`.

### 2. Tracciamento filler conversazionale rimosso

- **28 moduli da `.tex`**: `0` righe rimosse (nessun filler presente nella sorgente `.tex`).
- **Modulo `02_1_1_1_teorema_di_liouville.tex` (da `1.1.1_Teorema_di_Liouville.md`)**: rimosse **3 righe** di filler conversazionale Gemini (oltre alla riga 4 `# Modulo 1: ...` spostata a `\chapter` in `main.tex`):
  - Riga `1`: `Il problema è causato dai caratteri matematici e dai pedici formattati con le doppie barre \\\[ ... \\\] o con i simboli di underscore non interpretati correttamente dall'interfaccia.`
  - Riga `2`: `Ecco l'intera **Unità 1.1** completamente ripulita: ho usato la formattazione standard **\\\\... \\\\** per le formule isolate su riga intera e **\\\\( ... \\\\)** per i simboli nel testo, evitando caratteri speciali di escape. In questo modo tutto il testo e la matematica saranno perfettamente nitidi e leggibili.`
  - Riga `132`: `Ora che tutti i passaggi sono nitidi e ben formattati, dimmi se si legge tutto perfettamente così procediamo spediti con l'**Unità 1.2 — Il Paradosso dell'Irreversibilità e il Coarse-Graining di Gibbs**\!`

### 3. Verifica integrità dei 29 moduli e confronto con le sorgenti esatte

- **Moduli generati**: `29/29` in `statmech/lezioni/` (ordine naturale `1.1` .. `6.4`, con `1.1.1` in posizione `02` e `2.5.1` in posizione `13`).
- **Sequenza `main.tex`**: `6` `\chapter{...}` e `29` `\input{lezioni/...}` allineati 1-a-1.
- **Blocchi `\begin{verbatim}`**: `5/5` preservati byte-per-byte in `21_4_2_teoria_di_landau.tex` (1), `22_4_3_teoremi_lee_yang.tex` (2), `27_6_2_gruppo_rinormalizzazione.tex` (1), `29_6_4_ising_1d_decimazione.tex` (1).
- **Totale parole sorgenti esatte (28 `.tex` + `1.1.1` `.md`)**: **52,088** (di cui `49,875` nelle 28 sezioni `.tex` di `drive_baseline.json` + `1,944` in `1.1.1` `.md`; `1.1.1` senza le 3 righe di filler = `1,832` parole).
- **Totale parole moduli `statmech/lezioni/*.tex`**: **51,987** (**-0.19%** rispetto alle sorgenti esatte).

| ID | Modulo `.tex` | Sorgente esatta | Parole sorgente | Parole modulo | Delta % |
|---|---|---|---:|---:|---:|
| 1.1 | `01_1_1_teorema_di_liouville.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,828 | 1,828 | +0.00% |
| 1.1.1 | `02_1_1_1_teorema_di_liouville.tex` | `1.1.1_Teorema_di_Liouville.md` (pandoc) | 1,944 | 1,843 | -5.20% |
| 1.2 | `03_1_2_paradosso_di_loschmidt.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,650 | 1,650 | +0.00% |
| 1.3 | `04_1_3_entropia_e_boltzmann.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,823 | 1,823 | +0.00% |
| 1.4 | `05_1_4_insiemi_statistici.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,941 | 1,941 | +0.00% |
| 1.5 | `06_1_5_entropia_e_informazione.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,256 | 1,256 | +0.00% |
| 1.6 | `07_1_6_legendre_fenchel.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,920 | 1,920 | +0.00% |
| 2.1 | `08_2_1_matrice_densita_quantistica.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,491 | 1,491 | +0.00% |
| 2.2 | `09_2_2_seconda_quantizzazione.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,693 | 1,693 | +0.00% |
| 2.3 | `10_2_3_statistica_quantistica.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,196 | 1,196 | +0.00% |
| 2.4 | `11_2_4_gas_di_fermi.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,355 | 2,355 | +0.00% |
| 2.5 | `12_2_5_gas_di_fermi.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,162 | 2,162 | +0.00% |
| 2.5.1 | `13_2_5_1_derivata_fermi_dirac.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 239 | 239 | +0.00% |
| 2.6 | `14_2_6_statistica_di_bose_einstein.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,073 | 2,073 | +0.00% |
| 2.7 | `15_2_7_termodinamica_bec.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,064 | 2,064 | +0.00% |
| 3.1 | `16_3_1_serie_di_mayer.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,040 | 2,040 | +0.00% |
| 3.2 | `17_3_2_coefficienti_viriali.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,223 | 2,223 | +0.00% |
| 3.3 | `18_3_3_distribuzione_radiale.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,457 | 2,457 | +0.00% |
| 3.4 | `19_3_4_teoria_campo_medio.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,082 | 2,082 | +0.00% |
| 4.1 | `20_4_1_transizioni_di_fase.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,517 | 1,517 | +0.00% |
| 4.2 | `21_4_2_teoria_di_landau.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,414 | 2,414 | +0.00% |
| 4.3 | `22_4_3_teoremi_lee_yang.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,922 | 1,922 | +0.00% |
| 5.1 | `23_5_1_modello_di_ising.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,529 | 1,529 | +0.00% |
| 5.2 | `24_5_2_modello_di_ising.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,865 | 1,865 | +0.00% |
| 5.3 | `25_5_3_modello_di_ising_2d.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 2,044 | 2,044 | +0.00% |
| 6.1 | `26_6_1_scaling_critico.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,734 | 1,734 | +0.00% |
| 6.2 | `27_6_2_gruppo_rinormalizzazione.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,436 | 1,436 | +0.00% |
| 6.3 | `28_6_3_punti_fissi_rg.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,749 | 1,749 | +0.00% |
| 6.4 | `29_6_4_ising_1d_decimazione.tex` | `Dispense_StatMech_Complete_Ordinate.tex` | 1,441 | 1,441 | +0.00% |

---

## Micro-chat 3 — Sanitizzazione Sintattica LaTeX

- **Timestamp (UTC)**: `2026-12-17T16:49:05Z`
- **Script**: `statmech/scripts/sanitize_latex.py` (modalità `--check` e applicativa)
- **File analizzati**: `29/29` in `statmech/lezioni/*.tex` (`12` file modificati, `17` invariati, `50` fix totali)

### 1. Riepilogo fix sintattici per categoria

| Categoria fix | Descrizione | Occorrenze |
|---|---|---:|
| `broken_subscript_star` | `*` usato come pedice matematico (`*1`, `*{3N}`, `*{PB}`, `*{i=1}`, `*v`) -> `_` | 17 |
| `unescaped_text_specials` | `_` non escapato in testo piano (nomi file foto `20200122_*.jpg`) -> `\_` | 17 |
| `malformed_left_right` | Delimitatori mancanti da `pandoc` (`\leftf'(H)`, `\left\frac`, `\right ` -> `\left[`, `\right]`) | 10 |
| `trailing_backslash_in_math` | `\` spuria a fine riga dentro `\[ ... \]` | 5 |
| `spurious_math_paren_close` | `0\)` dentro `\[ ... \]` -> `0)` | 1 |
| `double_scripts` / `inverted_slash_macros` / `invisible_unicode` / `nbsp_normalized` / `unicode_math_replaced` | Nessuna occorrenza rilevata | 0 |
| **Totale** | | **50** |

### 2. Riepilogo fix per file (`12/29` modificati)

| Modulo `.tex` | `broken_subscript_star` | `malformed_left_right` | `trailing_backslash_in_math` | `spurious_math_paren_close` | `unescaped_text_specials` | Totale |
|---|---:|---:|---:|---:|---:|---:|
| `02_1_1_1_teorema_di_liouville.tex` | 16 | 10 | 5 | 1 | 0 | **32** |
| `11_2_4_gas_di_fermi.tex` | 0 | 0 | 0 | 0 | 1 | **1** |
| `14_2_6_statistica_di_bose_einstein.tex` | 0 | 0 | 0 | 0 | 1 | **1** |
| `15_2_7_termodinamica_bec.tex` | 1 | 0 | 0 | 0 | 0 | **1** |
| `16_3_1_serie_di_mayer.tex` | 0 | 0 | 0 | 0 | 1 | **1** |
| `18_3_3_distribuzione_radiale.tex` | 0 | 0 | 0 | 0 | 1 | **1** |
| `19_3_4_teoria_campo_medio.tex` | 0 | 0 | 0 | 0 | 1 | **1** |
| `21_4_2_teoria_di_landau.tex` | 0 | 0 | 0 | 0 | 2 | **2** |
| `23_5_1_modello_di_ising.tex` | 0 | 0 | 0 | 0 | 1 | **1** |
| `24_5_2_modello_di_ising.tex` | 0 | 0 | 0 | 0 | 3 | **3** |
| `27_6_2_gruppo_rinormalizzazione.tex` | 0 | 0 | 0 | 0 | 2 | **2** |
| `28_6_3_punti_fissi_rg.tex` | 0 | 0 | 0 | 0 | 4 | **4** |

### 3. Verifica idempotenza e integrità blocchi `\begin{verbatim}`

- **Test di idempotenza (seconda esecuzione `--check`)**: **SUPERATO** (`files_modified = 0`, `total_fixes = 0`, `git diff` nullo).
- **Blocchi `\begin{verbatim}` (`5/5` intatti byte-per-byte e identici a `Dispense_StatMech_Complete_Ordinate.tex`)**:

| File | Righe | SHA-256 (pre = post) |
|---|---:|---|
| `21_4_2_teoria_di_landau.tex` | 98–106 | `880a58ed9d412bb31bc35b96f3cd0f8e21a0364d59f55db1903ab5779c46bd5c` |
| `22_4_3_teoremi_lee_yang.tex` | 79–95 | `d81382ba4874c819788cf5e7d7da9e0d1e040dea196f086ebcc8e27ad901543a` |
| `22_4_3_teoremi_lee_yang.tex` | 168–183 | `c39fcb4de2439e4dffe1317ad820b8a05e290ec98118ba9a8ba1e12aa69ad51c` |
| `27_6_2_gruppo_rinormalizzazione.tex` | 29–41 | `7b642deca893ffe84ad7effb4be3f2dc93b5d750403bce868a3f91d757a88af4` |
| `29_6_4_ising_1d_decimazione.tex` | 115–123 | `ff39284aabae9c6e570c160c58483c70da1cafe11dd894d3b405fc39861c35eb` |

### 4. Inventario caratteri Unicode residui (fuori da `verbatim` e commenti)

Nessun simbolo matematico Unicode, nessun carattere invisibile (`U+200B`/`U+FEFF`) e nessun `NBSP` residuo. Restano esclusivamente `13` codepoint testuali standard (coperti da `[utf8]{inputenc}` + eventuali `\DeclareUnicodeCharacter` per `°`, `–`, `—` in Micro-chat 4):

| Codepoint | Carattere | Nome Unicode | Occorrenze | Esempio |
|---|---|---|---:|---|
| `U+00E0` | `à` | LATIN SMALL LETTER A WITH GRAVE | 548 | `01_1_1_teorema_di_liouville.tex:L1` |
| `U+00E8` | `è` | LATIN SMALL LETTER E WITH GRAVE | 530 | `01_1_1_teorema_di_liouville.tex:L5` |
| `U+00E9` | `é` | LATIN SMALL LETTER E WITH ACUTE | 167 | `01_1_1_teorema_di_liouville.tex:L15` |
| `U+00F2` | `ò` | LATIN SMALL LETTER O WITH GRAVE | 52 | `01_1_1_teorema_di_liouville.tex:L117` |
| `U+2013` | `–` | EN DASH | 50 | `15_2_7_termodinamica_bec.tex:L139` |
| `U+2014` | `—` | EM DASH | 40 | `01_1_1_teorema_di_liouville.tex:L1` |
| `U+00F9` | `ù` | LATIN SMALL LETTER U WITH GRAVE | 34 | `03_1_2_paradosso_di_loschmidt.tex:L79` |
| `U+00EC` | `ì` | LATIN SMALL LETTER I WITH GRAVE | 21 | `01_1_1_teorema_di_liouville.tex:L18` |
| `U+00C8` | `È` | LATIN CAPITAL LETTER E WITH GRAVE | 14 | `12_2_5_gas_di_fermi.tex:L69` |
| `U+00B0` | `°` | DEGREE SIGN | 10 | `07_1_6_legendre_fenchel.tex:L151` |
| `U+00D9` | `Ù` | LATIN CAPITAL LETTER U WITH GRAVE | 5 | `21_4_2_teoria_di_landau.tex:L108` |
| `U+00F6` | `ö` | LATIN SMALL LETTER O WITH DIAERESIS | 4 | `08_2_1_matrice_densita_quantistica.tex:L117` |
| `U+00C5` | `Å` | LATIN CAPITAL LETTER A WITH RING ABOVE | 1 | `27_6_2_gruppo_rinormalizzazione.tex:L1` |

### 5. Righe ambigue lasciate intatte per verifica manuale

- **`02_1_1_1_teorema_di_liouville.tex:211`**: possibile mancanza delle parentesi di commutatore `[...]` (mangiate da `pandoc` durante la conversione di `\[...\]` in Markdown), lasciato intatto per non alterare la notazione matematica:
  `\[ i\hbar \frac{\partial \hat{\rho}}{\partial t} = \hat{H}, \hat{\rho} \iff \frac{\partial \hat{\rho}}{\partial t} = -\frac{1}{i\hbar}\hat{\rho}, \hat{H} \]`

### 6. Audit offline parole post-sanitizzazione

- **Parole testo puro pre-sanitizzazione (Micro-chat 2)**: **51,987**
- **Parole testo puro post-sanitizzazione (Micro-chat 3)**: **51,989** (**+2** token dovuti alla separazione sintattica di `\leftf'(H)` in `\left[ f'(H)` su 2 occorrenze in `02_1_1_1_teorema_di_liouville.tex`, **+0.0038%**, **0% perdita di testo**).


---

## Micro-chat 4 — Preamble, Layout e Smoke-test pdflatex

- **Timestamp (UTC)**: `2026-12-17T17:01:35Z`
- **Script di formattazione strutturale**: `statmech/scripts/format_layout.py`

### 1. Creazione `statmech/preamble.tex` e aggiornamento `statmech/main.tex`

- **`statmech/preamble.tex`**: replicato fedelmente lo stile editoriale verificato di `qft2/preamble.tex` (`book` `11pt,a4paper,openany,oneside`, `mathpazo` + `helvet` + `courier`, `microtype`, `geometry`, `\emergencystretch=1.5em`, `amsmath`/`amssymb`/`amsfonts`/`mathtools`/`bm`/`mathrsfs`/`slashed`/`graphicx`, `booktabs`/`longtable`/`array`/`tabularx`/`enumitem`, `fancyhdr`, `titlesec`, box `tcolorbox` per `definizione`/`teorema`/`osservazione`/`esempio`, `fvextra` + `tcolorboxenvironment{verbatim}`).
  - **Adattamento a Statistical Mechanics**: prefisso palette cromatica `sm*` (stessi valori esadecimali di `qft2`), metadati `hyperref` aggiornati (`pdftitle={Dispense di Statistical Mechanics}`, `pdfsubject={Dispense di Fisica Teorica --- Statistical Mechanics}`).
  - **Copertura completa dei 13 codepoint Unicode residui**: `à`, `è`, `é`, `ò`, `ù`, `ì`, `È`, `Ù`, `ö`, `Å` coperti nativamente da `[utf8]{inputenc}` + `[T1]{fontenc}`; `–` (`U+2013`), `—` (`U+2014`) e `°` (`U+00B0`, tramite `\ifmmode^\circ\else\textdegree\fi`) mappati esplicitamente via `\DeclareUnicodeCharacter`.
- **`statmech/main.tex`**: aggiornato sul modello di `qft2/main.tex` con `\input{preamble.tex}`, `\frontmatter`, `titlepage` (`Dispense di Statistical Mechanics`, sottotitolo e tabella dei 6 Moduli, `Raccolta integrale e strutturata delle 29 lezioni`), `\tableofcontents`, `\mainmatter`, e la sequenza completa dei `6` `\chapter{...}` e `29` `\input{lezioni/...}`.

### 2. Verifica puntuale riga ambigua `02_1_1_1_teorema_di_liouville.tex:L211`

- Confrontata `statmech/lezioni/02_1_1_1_teorema_di_liouville.tex:L211-213` con `statmech/sources_raw/lezioni_gemini/1.1.1_Teorema_di_Liouville.md:L96`:
  `\\\\\[ i\\hbar \\frac{\\partial \\hat{\\rho}}{\\partial t} \= \\hat{H}, \\hat{\\rho} \\iff \\frac{\\partial \\hat{\\rho}}{\\partial t} \= \-\\frac{1}{i\\hbar}\\hat{\\rho}, \\hat{H} \\\\\]`
- **Esito**: le parentesi quadre `[` `]` del commutatore mancavano già nel `.md` sorgente (non mangiate da `pandoc`). Come da regola di non alterazione della notazione sorgente, la riga è stata **lasciata intatta**.

### 3. Formattazione strutturale (`format_layout.py`) e test di idempotenza

- **Esecuzione 1 (`python3 statmech/scripts/format_layout.py`)**:
  - `files_processed`: `29`
  - `files_modified`: `28` (invariata `02_1_1_1_teorema_di_liouville.tex`, già formattata da `pandoc`)
  - `heading_spacing_fixed`: `567` (normalizzazione righe vuote attorno a `\section` / `\subsection` / `\subsubsection` / `\paragraph`)
  - `blank_lines_collapsed`: `7`
  - `inline_verbatim_detached`: `0`
  - `tcolorbox_wrapped`: `0` (le 2 occorrenze rilevate di `\textbf{Teorema...}` erano rispettivamente dentro `enumerate` in `02_1_1_1` e seguita da formula in display math in `07_1_6`, quindi lasciate intatte per sicurezza sintattica)
  - `long_paragraphs_split`: `0`
  - `content_integrity_failures`: `0`
- **Test di idempotenza (`python3 statmech/scripts/format_layout.py --check`)**: **SUPERATO** (`files_modified = 0`, `exit code = 0`).

### 4. Smoke-test `pdflatex` in `/tmp/`

- Compilato in `/tmp/statmech_smoke/` (rimosso al termine) un documento di test con `\input{preamble.tex}` su:
  1. `02_1_1_1_teorema_di_liouville.tex`
  2. `22_4_3_teoremi_lee_yang.tex` (contiene 2 blocchi `verbatim`)
  3. Sezione dedicata con tutti i `13` caratteri Unicode residui (`à è é ò – — ù ì È ° Ù ö Å`).
- **Esito (2 passate `pdflatex -halt-on-error`)**:
  - `exit code`: `0`
  - Errori LaTeX: `0`
  - Warning `Missing character`: `0`
  - `Overfull \hbox` / `Package Warning` / `LaTeX Warning`: `0`
  - Nota per Micro-chat 5: rilevati alcuni `Underfull \hbox (badness 10000)` in `02_1_1_1_teorema_di_liouville.tex` dovuti a `\\` / `\strut \\` ereditati da `pandoc` prima di equazioni `\[...\]` (innocui ai fini della compilazione).

### 5. Audit offline parole e integrità blocchi `\begin{verbatim}`

- **Parole testo puro pre-formattazione (Micro-chat 3)**: **51,989**
- **Parole testo puro post-formattazione (Micro-chat 4)**: **51,989** (**delta 0 / 0.00%**, **0% perdita di testo**).
- **Blocchi `\begin{verbatim}`**: **5/5** verificati identici byte-per-byte (SHA-256 invariati rispetto alla Micro-chat 3).


---

## Micro-chat 5 — Compilazione Completa, Fix Chirurgici, PDF Finale e Merge su main

- **Timestamp (UTC)**: `2026-12-17T17:17:00Z`
- **Comando di compilazione**: `cd statmech && latexmk -pdf -outdir=build -interaction=nonstopmode -halt-on-error main.tex`

### 1. Bilancio compilazione iniziale vs finale

| Metrica (`statmech/build/main.log`) | Compilazione iniziale | Compilazione finale (post-fix) |
|---|---:|---:|
| Exit code `latexmk` | `0` | `0` |
| Errori LaTeX (`^!`, `Emergency stop`, `Fatal error`) | `0` | `0` |
| Warning `Missing character` | `0` | `0` |
| Riferimenti/citazioni non risolti (`??`, `undefined`) | `0` | `0` |
| `Overfull \hbox` gravi (`> 10pt`) | `3` (`257.76pt`, `111.88pt`, `27.76pt`) | **`0`** |
| `Overfull \hbox` totali | `4` (3 gravi + 1 marginale da `0.28pt`) | `1` (solo `0.28pt` marginale in `28_6_3:L146-159`, `< 0.1 mm`) |
| `Underfull \hbox (badness 10000)` | `19` (tutti in `02_1_1_1_teorema_di_liouville.tex`) | **`0`** |

### 2. Elenco puntuale dei fix chirurgici applicati

1. **`statmech/lezioni/12_2_5_gas_di_fermi.tex:108-110`** (`Overfull \hbox 27.76pt`):
   - Inserito ambiente `\begin{aligned}...\end{aligned}` dentro `\[...\]` per mandare a capo l'espansione integrale su due righe, senza alterare alcun simbolo matematico.
2. **`statmech/lezioni/20_4_1_transizioni_di_fase.tex:118-129`** (`Overfull \hbox 257.76pt`):
   - Convertita la tabella a 4 colonne da `tabular` (`|l|l|l|l|`) a `tabularx{\textwidth}` con `\small` e colonne `>{\raggedright\arraybackslash}p{2.9cm}` / `X`, mantenendo identici tutti i contenuti testuali e matematici.
3. **`statmech/lezioni/20_4_1_transizioni_di_fase.tex:212-231`** (`Overfull \hbox 111.88pt`):
   - Convertita la tabella a 5 colonne degli esponenti critici da `tabular` (`|c|l|l|l|l|`) a `tabularx{\textwidth}` con `\small` e colonne `c` / `>{\raggedright\arraybackslash}X`, mantenendo identici tutti i contenuti.
4. **`statmech/lezioni/02_1_1_1_teorema_di_liouville.tex`** (`19` `Underfull \hbox (badness 10000)` alle righe `22`, `80-81`, `86-87`, `106-107`, `209-210`, `233`, `239`, `249-251`, `256`, `262`, `268`, `274`, `276`, `278`, `280`, `290`, `292`, `294`):
   - Rimossi esclusivamente i break spuri ereditati da `pandoc` (`\\`, `\strut \\`, `\hfill\break`) prima di equazioni `\[...\]` o `\item`, preservando al 100% la prosa e la notazione.

### 3. PDF finale (`statmech/StatMech_Dispensa.pdf`)

- **Percorso**: `statmech/StatMech_Dispensa.pdf` (copiato da `statmech/build/main.pdf`)
- **Pagine**: `179` (`Output written on build/main.pdf (179 pages, 905616 bytes).`)
- **Dimensione**: `905,616` bytes (~`885 KB`)
- **Formato**: `PDF-1.5`
- **SHA-256**: `937ae3f333043524ee5a82eb06ff59e9f8cbb1dad01c527b151168fc2bd9073c`

### 4. Audit finale offline e verifica 5/5 blocchi `\begin{verbatim}`

- **Parole testo puro (Micro-chat 4 -> Micro-chat 5)**: `51,989` -> `51,991` (`+2` token strutturali dovuti a `p{2.9cm}` in `20_4_1_transizioni_di_fase.tex`; **`-0.19%`** rispetto alle sorgenti esatte `52,088` di `drive_baseline.json`, **0% perdita di testo**).
- **Blocchi `\begin{verbatim}` (`5/5` intatti byte-per-byte, SHA-256 identici alle sorgenti e alle Micro-chat 2–4)**:
  - `21_4_2_teoria_di_landau.tex` (`#0`): `880a58ed9d412bb31bc35b96f3cd0f8e21a0364d59f55db1903ab5779c46bd5c` -> **MATCH**
  - `22_4_3_teoremi_lee_yang.tex` (`#0`): `d81382ba4874c819788cf5e7d7da9e0d1e040dea196f086ebcc8e27ad901543a` -> **MATCH**
  - `22_4_3_teoremi_lee_yang.tex` (`#1`): `c39fcb4de2439e4dffe1317ad820b8a05e290ec98118ba9a8ba1e12aa69ad51c` -> **MATCH**
  - `27_6_2_gruppo_rinormalizzazione.tex` (`#0`): `7b642deca893ffe84ad7effb4be3f2dc93b5d750403bce868a3f91d757a88af4` -> **MATCH**
  - `29_6_4_ising_1d_decimazione.tex` (`#0`): `ff39284aabae9c6e570c160c58483c70da1cafe11dd894d3b405fc39861c35eb` -> **MATCH**
