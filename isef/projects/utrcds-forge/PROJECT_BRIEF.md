# Project Brief: Joint 5′UTR + CDS Co-Design for Therapeutic mRNA Expression

**Working title:** `UTRCDS-Forge` *(rename later)*  
**Category:** Computational Biology and Bioinformatics *(primary)* / Biomedical Engineering *(alternate)*  
**Mode:** Fully **in silico** (no student wet lab)  
**Duration:** 2 competition seasons (ICOR-style deepen-and-prove arc)  
**Inspiration:** Rishab Jain / ICOR — sequence-design tool that beats industry baselines on a real biotech bottleneck

---

## 1. One-sentence pitch

Current tools optimize mRNA **5′UTRs or coding sequences separately**, so therapeutic sequences still under-express; this project builds a **joint 5′UTR + CDS co-design system** trained and validated on public experimental translation datasets, then benchmarks it against CAI, Optimus 5-Prime, and LinearDesign.

---

## 2. What problem / “disease” you are targeting

### Problem (the real target)
**Inefficient expression of therapeutic mRNAs and recombinant proteins** caused by bad synonymous sequence design.

This is a **manufacturing / platform bottleneck**, not a claim that you cured one disease.

### Why that framing wins (same as ICOR)
Rishab did **not** win by curing COVID in a lab. He won by attacking:

> “recombinant vaccine and pharmaceutical manufacturing fails when DNA codon choice is wrong.”

You attack the next layer of the same bottleneck:

> “mRNA / gene therapies fail when 5′UTR and CDS are optimized independently.”

### Application areas (use-cases, not cure claims)
Showcase the tool on sequences relevant to:

1. **mRNA vaccines** (viral antigen CDS + strong initiation UTR)
2. **Protein therapeutics / biologics** (hard-to-express enzymes, antibodies, replacement proteins)
3. Optional third case study: **cancer vaccine neoantigen-style CDS** (as a design example only)

**Judges hear:** platform tool for vaccines & biologics manufacturing.  
**You do not claim:** patient treatment, wet-lab efficacy, or disease cure.

---

## 3. Biological failure reason (Criterion 1)

Translation is controlled by **at least two coupled regions**:

| Region | What it controls | Common tool behavior |
|---|---|---|
| **5′UTR** | ribosome recruitment / initiation / uORFs / structure near start | Optimus-style UTR-only models |
| **CDS** | elongation speed, tRNA demand, local structure, rare codon runs | CAI / GeneOptimizer / LinearDesign |

**Why existing tools fail:**
- CAI maximizes “preferred codons” but ignores initiation context and can create bad local structure.
- UTR-only optimizers assume a fixed CDS.
- CDS structure tools (LinearDesign family) do not co-optimize the UTR that sets initiation.
- Separately “good” UTR + “good” CDS can still be jointly bad (start-proximal structure, codon ramps, motif clashes).

**Your novelty:** treat the molecule as one design object: **5′UTR ⊕ CDS**, with shared objectives and constraints.

---

## 4. Constraints (your setting)

- No wet lab
- Public data only
- Python / deep learning feasible on a laptop or free Colab/cloud GPU
- Must remain academically honest: never claim you measured protein titers yourself

This is compatible with ICOR. ICOR’s core proof was:
- public training genes
- in silico metric bake-off vs industry tools
- orthogonal check on published heterologous expression gene sets

You will use **even stronger experimental labels** (MPRA ribosome load + Ribo-seq TE).

---

## 5. Hypothesis

Jointly optimizing 5′UTR and CDS under a multi-objective model of initiation + elongation + structure will produce sequences with **higher predicted translation efficiency** than:
1. CAI / frequency codon optimization alone,
2. Optimus 5-Prime UTR design alone,
3. LinearDesign-style CDS design alone,
and will do so while satisfying GC, motif, and structure constraints.

---

## 6. Specific aims

### Aim 1 — Predict
Build and evaluate:
- `f_UTR(sequence) → mean ribosome load (MRL)`
- `f_CDS(sequence, context) → translation efficiency (TE)`

### Aim 2 — Explain failure modes
Quantify when strong single-region baselines fail jointly (ablation + error analysis).

### Aim 3 — Design
Build an optimizer that searches synonymous CDS + UTR candidates to maximize a joint score.

### Aim 4 — Benchmark & case studies
Beat named baselines on held-out experimental sets and redesign 5–10 therapeutic-relevant sequences as case studies.

---

## 7. Datasets (Criterion 2)

### Primary experimental labels

| Dataset | What it gives you | Access | Role |
|---|---|---|---|
| **Optimus 5-Prime MPRA** | ~280,000 random 50-nt 5′UTRs with measured **mean ribosome load** in HEK293T | GEO **GSE114002**; code: [pjsample/human_5utr_modeling](https://github.com/pjsample/human_5utr_modeling) | Train/test UTR model; design-target for initiation |
| **Paired Ribo-seq + RNA-seq** | transcript-level **TE = Ribo RPKM / RNA RPKM** across human cell lines/tissues | GEO / SRA collections used by Cao et al., RiboDecode-style papers | Train/test CDS / transcript TE model |
| **Endogenous human 5′UTRs** | natural UTR sequences with expression/TE labels (HEK, PC3, muscle) | Cao et al. / UTR-Insight supplementary sets | Generalization beyond random MPRA UTRs |

### Sequence / annotation resources
- GENCODE / RefSeq transcript annotations (UTR + CDS coordinates)
- Codon usage tables (Kazusa / high-expression gene subsets)
- Optional: RPFdb / GWIPS-viz derived processed tables if available

### Case-study sequence set (not training labels)
Curate 5–10 public therapeutic-relevant CDS examples, e.g.:
- reporter standards (Fluc, eGFP) for method sanity checks
- published vaccine-antigen / recombinant-protein CDS used in prior codon-optimization papers
- 1–2 hard-to-express biologics from literature (antibody fragment, enzyme)

**Important:** case studies are for demonstration of the *designer*, not disease claims.

### Data splits (required for rigor)
- MPRA: random split **and** length/composition-matched split
- Transcript TE: gene-level split (no transcript leakage across isoforms of same gene)
- Never tune on the final holdout
- Report train / val / test sizes explicitly

---

## 8. Baselines you will beat (Criterion 3)

You must implement or call all of these:

1. **CAI / highest-frequency codon choice** (classic industry proxy)
2. **Optimus 5-Prime** (UTR-only deep model; Sample et al., Nat Biotechnol 2019)
3. **LinearDesign** (structure-aware CDS design; compare CDS-only designs)
4. *(Optional fourth)* GeneOptimizer / GenSmart outputs if accessible via published examples or public tools
5. *(Optional fifth)* UTR-only genetic algorithm using Optimus as oracle (Sample-style) to show joint > UTR-only search

### Comparison protocol
For each test protein / transcript:
- generate designs from each baseline
- score all designs with the **same frozen evaluation metrics**
- compare with paired statistics (Wilcoxon / bootstrap CIs)

---

## 9. Methods overview

### 9.1 Representation
- One-hot or k-mer / embedding sequences for UTR and CDS
- Synonymous CDS encoding (amino-acid constrained token space)
- Optional features: local MFE windows, uORF flags, GC%, codon rarity, ramp features

### 9.2 Model A — UTR → MRL
Start simple, then upgrade:
- Season 1 baseline: reproduce / retrain Optimus-like 1D CNN on GSE114002
- Extension: deeper CNN / Transformer; transfer to endogenous UTRs

**Metric:** Spearman / Pearson vs measured MRL; MSE

### 9.3 Model B — CDS / transcript → TE
- Input: CDS (± flanking UTR context if used carefully)
- Target: TE from matched Ribo-seq/RNA-seq
- Architecture options: CNN, BiLSTM (ICOR-like), or Transformer codon model

**Metric:** Spearman vs TE; stratified by expression bins

### 9.4 Joint objective
Define a scalar or multi-objective score, e.g.:

```text
Score = w1 * z(MRL_hat)
      + w2 * z(TE_hat)
      - w3 * StructurePenalty(start_window)
      - w4 * MotifPenalty(cryptic_donor, polyA-like, unstable motifs)
      - w5 * ConstraintViolation(GC out of range)
```

Keep weights interpretable; tune on validation only.

### 9.5 Optimizer (the product)
Given amino-acid sequence (+ optional seed UTR):
1. sample / mutate synonymous CDS codons
2. mutate / generate 5′UTR candidates (fixed length first, e.g. 50 nt like Optimus)
3. rank by joint score
4. return Pareto front (expression vs structure vs GC)

Algorithms:
- genetic algorithm / simulated annealing (Season 1)
- learned policy or beam search (Season 2)

### 9.6 Constraint checks (must-have)
- GC content band
- avoid restriction sites / BsaI etc. if relevant to synthesis demos
- penalize strong start-proximal hairpins
- soft filter for cryptic splice-ish motifs (optional; do not become a SpliceAI wrapper)

---

## 10. Evaluation & rigor (Criterion 4 without wet lab)

### Tier A — experimental public holdouts (strongest)
- Held-out Optimus MPRA sequences (measured MRL)
- Held-out Ribo-seq TE transcripts
- Endogenous UTR generalization set

### Tier B — baseline bake-off
On shared case-study proteins, show joint designs beat:
- CAI-only
- Optimus-only
- LinearDesign-only
on predicted MRL/TE **and** constraint satisfaction rate

### Tier C — orthogonal literature checks
Like ICOR’s ~40-gene heterologous set:
- collect published sequences with known relative expression outcomes
- test whether your ranking agrees with published trends better than CAI alone

### Tier D — ablations (judges love these)
- UTR-only optimization
- CDS-only optimization
- joint optimization
- remove structure penalty
- remove codon-ramp / local features

### Statistics
- report effect sizes, not only p-values
- multiple-testing awareness across proteins
- confidence intervals via bootstrap
- seed robustness (3+ random seeds)

### Honesty rules
- Label every wet-derived number as **from public experiments**, not yours
- Never say “we observed 236% higher protein in cells” unless you personally measured it
- Preferred language: “predicted MRL/TE,” “held-out experimental concordance,” “baseline-relative gain”

---

## 11. Two-season plan (Criterion 5)

### Season 1 — “Can I predict and expose the failure mode?”
**Deliverables**
- cleaned datasets + reproducible splits
- UTR-MRL model matching/approaching Optimus on GSE114002
- CDS-TE model with nontrivial Spearman on held-out transcripts
- failure-mode analysis: cases where UTR-best or CDS-best loses jointly
- first genetic-algorithm joint designer (prototype)
- preprint-quality methods notes + code repo

**Success bar**
- clear, significant held-out correlations
- at least one ablation showing joint signal > single-region

### Season 2 — “Can I design and beat industry-style baselines?”
**Deliverables**
- hardened optimizer (`UTRCDS-Forge`)
- full baseline bake-off tables/figures
- 5–10 therapeutic case-study redesigns
- named tool + docs + demo notebook
- ISEF board story: bottleneck → insight → model → beat baselines → impact

**Success bar**
- joint method wins on primary metrics vs all three baselines
- robust ablations
- clean software artifact judges can understand in 60 seconds

---

## 12. Suggested project title options

1. **UTRCDS-Forge: Joint 5′UTR–CDS Co-Design to Improve Therapeutic mRNA Translation Efficiency**
2. **Context-Aware mRNA Sequence Engineering: Coupled Optimization of Initiation and Coding Regions**
3. **Beyond Codon Adaptation: A Multi-Objective Framework for Joint UTR and CDS Design in Vaccine and Biologic Manufacturing**

Pick one voice and keep the named tool consistent everywhere.

---

## 13. ISEF category fit

**Best fit:** Computational Biology and Bioinformatics  
Because the core contribution is predictive modeling + sequence design on biological datasets.

**Alternate:** Biomedical Engineering  
If you emphasize the manufacturing/tool-for-biologics angle (closer to ICOR’s category).

Choose based on local fair rules and which judges you want; do not split identity mid-year.

---

## 14. Tools & stack

- Python 3.10+
- PyTorch or TensorFlow/Keras
- NumPy / Pandas / SciPy / scikit-learn
- Biopython
- ViennaRNA or LinearFold/LinearDesign tooling for structure baselines
- Git + Jupyter/Quarto for reproducibility
- Optional: Weights & Biases / simple CSV logs for runs

Hardware: CPU fine for Season 1 prototypes; one free GPU runtime helps Season 2 Transformers.

---

## 15. Risks and how to handle them

| Risk | Why it matters | Mitigation |
|---|---|---|
| Too close to ICOR | Judges may say “already done” | Your unit is **UTR+CDS joint design**, not E. coli codon RNN alone |
| Too close to Optimus / RiboDecode | Novelty questioned | Contribution is **coupled design + baseline-beating optimizer**, not only another predictor |
| Overclaiming disease impact | Credibility hit | Frame as manufacturing platform; case studies only |
| Data leakage | Fatal to rigor | gene-level splits; freeze test set early |
| Metric hacking | Weak science | pre-register primary metric: held-out Spearman + baseline win-rate |
| Scope creep (splicing, chromatin, delivery) | Never finishes | Freeze v1 objectives: MRL + TE + structure/GC constraints |

---

## 16. Ethics / dual-use note

This project designs **expression of known therapeutic-style sequences**, not pathogen enhancement.
- Use public vaccine/biologic/reporter sequences
- Avoid optimizing virulence factors
- Keep README ethics statement short and clear

---

## 17. Milestone checklist

### Month 0–1
- [ ] Download GSE114002 and reproduce Optimus training curve
- [ ] Write project README + data cards
- [ ] Lock primary metrics and baselines

### Month 2–3
- [ ] Build CDS/TE dataset from public Ribo-seq/RNA-seq
- [ ] Train first TE model
- [ ] Complete failure-mode analysis notebook

### Month 4–5 (end Season 1)
- [ ] Prototype joint optimizer
- [ ] Ablation figures
- [ ] Regional/fair draft paper + board outline

### Month 6–8 (Season 2)
- [ ] Improve optimizer; add constraints
- [ ] Full baseline bake-off
- [ ] Case-study redesign pack

### Month 9–10
- [ ] Polish software + docs
- [ ] Statistics hardening
- [ ] Final ISEF materials

---

## 18. What “done” looks like for ISEF

You can defend this sentence under questioning:

> “Therapeutic mRNA expression is limited because industry tools optimize UTRs and codons separately. I trained models on public MPRA and Ribo-seq experiments, built a joint 5′UTR+CDS designer, and showed it beats CAI, Optimus 5-Prime, and LinearDesign on held-out experimental metrics and therapeutic case-study redesigns — entirely in silico, with all wet-derived labels coming from published assays.”

That is ICOR-shaped, disease-relevant, and honest for no-wet-lab work.

---

## 19. Key references (starter set)

1. Sample et al., *Nat Biotechnol* (2019) — Optimus 5-Prime / GSE114002  
2. Jain & Jain, *BMC Bioinformatics* (2023) — ICOR codon optimization with BiLSTM  
3. LinearDesign paper (structure-aware mRNA CDS design)  
4. Cao et al. / related UTR engineering papers using Ribo-seq + RNA-seq TE  
5. Welch et al., *PLoS One* (2009) — classic synonymous-variant expression benchmark mindset  
6. RiboDecode / recent deep generative codon papers — know them so you can differentiate

---

## 20. Immediate next actions (this week)

1. Create repo folder `isef/utrcds-forge/`
2. Download GSE114002 CSVs and reproduce a minimal Optimus-like baseline
3. Write a 1-page “failure mode” figure from literature + toy joint examples
4. Freeze title + category
5. Start a lab notebook (dated entries) from day one
