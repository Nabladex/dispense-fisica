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
