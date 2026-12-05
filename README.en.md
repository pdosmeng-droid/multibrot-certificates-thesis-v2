# multibrot-certificates-thesis-v2

> **Authorship**: Author **DiSi Zhu** (principal investigator, accountable for all content); mathematical research and paper-authoring **GPT**; independent final review **Claude** (complex-dynamics expert / graduate-thesis defense standard); independent verification, blind review and repository maintenance **Gemini**. See [§II.1 Authorship and Contribution Statement](#ii-collaboration-roles-attribution-conventions-and-infrastructure-changes) for each party's contributions.

> **Provenance**: This repository is the **complete authoritative public archive** of the complex-dynamics and Mandelbrot-set research, packaged in full from the former research repository `oma-research-artifacts` (containing all Phase 0/1 deepened results and three rounds of final-review closure). Because the former thesis repository `multibrot-certificates-thesis` did not incorporate these deepened results in its text, this repository serves as the final authoritative entry point; the former thesis repository has been archived read-only.

This repository (`pdosmeng-droid/multibrot-certificates-thesis-v2`) archives all mathematical derivations, peer-review revisions, literature comparisons, computational verifications, and Lean 4 formalization artifacts across **two parallel workstreams** in complex dynamics and Mandelbrot set research. This document is the sole authoritative entry point for the entire repository. Two readable full-document PDFs are also provided: [Chinese edition `README.zh.pdf`](README.zh.pdf) and [English edition `README.en.pdf`](README.en.pdf). The English source is `README.en.md`, translated by Gemini from the Chinese entry point; the two editions correspond section by section.


## Results at a Glance

**Notation.** For each integer $q\ge 1$, write $F_q(c)=f_c^{\circ q}(0)$ for the $q$th iterate of the critical point and $Z(F_q)$ for its root set. The exact-period factors $Q_q$ satisfy $F_q=\prod_{d\mid q}Q_d$, with $Q_3(c)=c^3+2c^2+c+1$. The explicit constant in Theorem B is $C_q=2^{(5q-1)/2}$. In §4, $C_q^*$ is the optimal residual-to-distance constant, the smallest nonnegative constant $K$ for which $\operatorname{dist}(c,Z(F_q))\le K\,|F_q(c)|$ holds for every $c\in\mathbb C$. The table distinguishes $C_q^*$ from $C_q$ and does not directly recast an inequality for one constant as an inequality for the other.

**Theorem A.** Given a parent center $a$ of exact period $p$, a primitive $k$th root of unity $\zeta$, and a candidate center $r$ of exact period $q=pk$, a distance criterion based on a finite-order Taylor truncation determines whether $r$ is the corresponding satellite center without requiring path tracking.

**Theorem B.** For every integer $q\ge 1$ and every $c\in\mathbb C$, the bound $\operatorname{dist}(c,Z(F_q))\le 2^{(5q-1)/2}|F_q(c)|$ holds, where $F_q(c)=f_c^{\circ q}(0)$ and $Z(F_q)$ is its root set.

**Interpretation of status labels.** **Proved** means that the main text gives a proof or that the conclusion follows from the cited rigorous certificates. **Conditional** means that an implication has been proved and its application depends on the stated conditions. **Numerically checked** means that the log supports the listed examples without providing a rigorous proof. **Proposed procedure** means that verification steps are specified, with no claim that they have been carried out successfully. **Open** means that the stated proposition remains unresolved. **Count check** distinguishes center counts from acceptance benchmarks. **Combinatorial label** refers only to ray angles and does not certify the identity of an approximate root. Each status applies to the specific conclusion in its row.

| Conclusion | Location | Status | Evidence (location of the statement, proof, certificate, or record) |
|---|---|---|---|
| Theorem A (satellite identification criterion) | [Original statement of Theorem A](phase0_revision/Mandelbrot_Research_Revision_Plan.md) | Conditional (the endpoint variant of Theorem A awaits verification) | [phase0_revision/proof_audit.md](phase0_revision/proof_audit.md) — final audit verdict for Theorem A is MINOR_GAP |
| Theorem B (residual-to-distance bound) | [Original statement of Theorem B](phase0_revision/Mandelbrot_Research_Revision_Plan.md) | Proved (Theorem B passed independent audit) | [phase0_revision/proof_audit.md](phase0_revision/proof_audit.md) — independent audit verdict for Theorem B is PASS |
| $C_q^*\le 4^{q+1}$ | §4 | Proved unconditionally | Final text of §4, proof of the upper bound |
| For $q\ge 3$, both inequalities in $C_q^*<S_q<C_q$ are strict. For $q=1,2$, equality holds in the first inequality, with values 1 and 2, respectively. | §4 | Proved | Final text of §4, proof by cases |
| Weighted estimate $\beta_q\le\sqrt{3/(q-1)}$ | §4 | Proved | Final text of §4, proof of the weighted estimate |
| Bound from the exact-period factorization and two types of lower bounds | §4 | Proved | Final text of §4, proof of the factorization bound and constructions for the two lower bounds |
| Correctness of root isolation on a closed disk using divided differences, period filtering using prime divisors, and the three-valued decision procedure (with a worked example for $q=3$). An undecided case does not yield a negative verdict. | §5 | Proved (criteria) | Final text of §5, proofs of the criteria and worked example |
| Whole-disk Rouché certificate for root identification at $q=3$ | §6 | Proved (only for the objects specified in the certificate) | Final text of §6, whole-disk certificate and its justification |
| Center counts for $q=1,\ldots,6$, respectively, are 1,1,3,6,15,27. Acceptance values for $q=4,5,6$, respectively, are (3,15), (4,56), (7,182). | §6 | Count check | Final text of §6, paragraph on counts |
| Pairs of ray-angle denominators from external-ray tuning are (22,25), (38,41), (10,17), (46,53), (28,35). | §6 | Combinatorial label | Final text of §6, derivation of the labels |
| mpmath check of low-period examples at 90-digit precision yielded 6/6 PASS, without a rigorous QQbar/AA certificate. | Low-period verification log | Numerically checked | [phase1_revision/low_period_verify_result.log](phase1_revision/low_period_verify_result.log) |


## I. Overview of the Two Workstreams (Final Status)

| Workstream | Directory | Objective | Final Status | Key Deliverables |
|---|---|---|---|---|
| **Workstream A: 68-Point Open Problem Attack** | Repository root | `Mandelbrot.volume_frontier_multibrotSet_eq_zero` (zero area of the Multibrot set boundary for $n \ge 2$) | **Archived, unsubmitted, discontinued** | Direction assessment + 6 rounds of attack + retrospective; 6 local lemmas compiled with Lean 4.33.1 + Mathlib (`RC=0`, axiom-clean); core open gap remains unclosed |
| **Workstream B: Major Revision Execution** | `phase0_revision/`, `phase1_revision/` | Execute Phase 0 and Phase 1 of the revision plan `Mandelbrot_Research_Revision_Plan.md` | **Phase 0 & Phase 1 fully completed ✅** | Phase 0: audit of Theorems A/B, errata for Issues A/B/C, literature comparison, compilation and axiom audit of 7 Lean files; Phase 1: 8 mathematical/protocol/mapping deliverables covering §3.1–§7; each reviewed by GPT and Gemini (agreement is not proof), with actual machine computation limited to §3.1/§3.2 (sympy symbolic) and §4 low-period assertions (mpmath numerical); Gemini final review + bidirectional GPT↔Gemini adjudication loop, then Claude opus 5.5 expert block-wise + full-text final review (all 44 improvements accepted by GPT), deterministic fixes and all 44 style-enhancement items fully merged into the draft via unified integration |

---

## II. Collaboration Roles, Attribution Conventions, and Infrastructure Changes

### 1. Authorship and Contribution Statement (four parties, strictly fixed)

All mathematical content and documents in this repository were produced by the four parties below. **The human author DiSi Zhu is the sole author accountable for the content**, responsible for formulating the research questions, deciding which conclusions to accept, and finalizing the draft; GPT, Claude, and Gemini are AI systems that participated in research and review, credited below for their contributions, which do not constitute authorship in the copyright sense. `runner` is a pure execution tool and is not credited as an author.

| Party | Role | Specific contributions | Primary model / reasoning tier |
|---|---|---|---|
| **DiSi Zhu (author, principal investigator)** | Problem formulation, direction decisions, final adjudication and release | Formulated the research goals and acceptance criteria of both workstreams; approved `Mandelbrot_Research_Revision_Plan.md`; decided model selection, API-endpoint migration and anti-truncation strategy; made the final triage of review findings (MATH → GPT, REPO → Gemini) and the accept/contest decisions; unified and finalized the draft, handled repository security (key redaction and git-history purge) and released it publicly; bears authorial responsibility for all mathematical conclusions and honesty-boundary statements. | — |
| **GPT** | Mathematical research and paper-authoring assistant | Led the Phase 0 audit of Theorems A/B and the errata for referee Issues A/B/C, and all Phase 1 mathematical derivations in §3.1–§7 (exact multiplicity theorem, local root separation, quantitative transversality, residue–distance bounds, unified certification theorem, experimental protocol, formalization mapping); completed Workstream A's six attack rounds and direction assessment; produced IMPROVE text for all 25+19 review findings from referees and Claude, with 0 contests; integrated all 44 patches into the final draft field by field under a unified notation table. | `gpt-6.2-astra` (`xhigh`) |
| **Claude** | Independent final reviewer (complex-dynamics expert / graduate-thesis defense standard) | Performed a three-stage expert final review: block-wise review of §4–§7 (25 findings), full-text review (8 must_fix plus global/integrity/structure issues, 19 findings), and whole-public-repository final audit (5 blocks, 44 findings: 19 MATH / 25 REPO, including 4 MAJOR); adjudicated GPT/Gemini contests as upheld/overruled. Review texts and item-by-item records are in `phase1_revision/claude_review/` and `phase1_revision/final_audit/`. | `claude-opus-5-5-thinking` (`xhigh`) |
| **Gemini** | Independent mathematical verification, blind review and repository maintenance | Phase 0 cross-check of core conclusions 8/8 and reverse-uniqueness verification; literature novelty search and comparison (Levin 2002/2007, Lau–Schleicher); Phase 1 §4–§7 independent final review and the bidirectional GPT↔Gemini adjudication loop; read the entire public repository and handled all 25 REPO findings (corrections and contests); translated and maintains the English README, keeping both editions section-aligned. | `gemini-4-neon` / `gemini-4-hydrogen` / `gemini-3.1-pro-preview` (Max / `xhigh`) |

Relay aliases appearing in early troubleshooting logs all belong to the corresponding models' review/research channels above. **`runner` (pure execution tool)** only runs Lean compilations, sympy scripts, fetches primary literature PDFs/HTMLs, and commits/pushes archival artifacts via git; it **makes no mathematical judgments, does not alter mathematical conclusions, and is not credited as an author**.

### 2. Distinction Between Mathematical Literature Identifiers and AI Attribution
- Identifiers such as `ClaudesCycles` and `claudeAlpogeHowell31` that may appear in the repository are **proper names from the mathematical literature, preserved verbatim, and are not AI attributions or role labels**.

### 3. API Channel Migration and Anti-Truncation Protocol (2026-12-05)
- **Channel Outage and Switchover**: The original relay `kx-api.top` exhausted its account pool (as of 2026-12-05 14:05, the `models` endpoint returned 200 while all inference requests returned 503). Operations have been migrated to the new endpoint `https://api.blanka.cc` (parameters `GEMINI_BASE_URL` / `GEMINI_API_KEY` / `GEMINI_MODEL` / `GEMINI_REASONING`; real keys are never committed, are injected from runtime environment variables, and are excluded by `.gitignore`).
- **Gemini Model Selection**: Following live blind testing across 45 variants on the new endpoint, `[抗截断][特价纯血]gemini-4-hydrogen` (free-form reasoning, Max thinking), `[vertex]gemini-3.1-pro-preview` (structured output, Max thinking), and `gemini-4-neon` (`xhigh` + unlimited tokens, used for the Phase 1 §4–§7 final review) were selected.
- **GPT Anti-Truncation Protocol**: The new endpoint enforces a silent hard truncation at roughly 126 seconds for long single-request reasoning (`ttfb≈126s, completion_tokens=0`), and the new base does not support the `max` reasoning tier. Accordingly, for §4–§7, generation was **split by JSON field into independent requests**, retaining the highest available reasoning tier `xhigh` + `max_tokens=None` + streaming consumption of `reasoning_content` (900s read timeout) + automatic retries; all fields were produced completely and merged (logs in `phase1_revision/gpt_p1_split_run.log`).

---

## III. Index of Accompanying Files

This table lists the files in the final snapshot that accompany §4–§7. The main text refers to this table by section number.

| Section | Path relative to the repository root | Purpose |
|---|---|---|
| §4 | `phase1_revision/residue_distance_improvement.md` | Proves an unconditional upper bound on the distance to the root set in terms of the residual, gives weighted estimates, and analyzes low-period cases. |
| §4 | `phase1_revision/gemini_finalcheck_task5.md` | Records Gemini’s final review comments on the residual–distance bound. |
| §5 | `phase1_revision/unified_certificate.md` | States the unified certification theorem and specifies the conditions for each of the three possible outcomes of the root isolation, exact period, identity, and distance error checks. |
| §5 | `phase1_revision/gemini_finalcheck_task6.md` | Records Gemini’s final review comments on the unified certification theorem. |
| §6 | `phase1_revision/experiment_report.md` | Gives the experimental protocol, labels, criteria, and fields to record for periods 3 through 6. It contains no end-to-end measurements. |
| §6 | `phase1_revision/low_period_verify_mpmath.py` | Uses mpmath at 90-digit precision to independently verify the numerical claims in §4 for periods 3, 4, and 5. |
| §6 | `phase1_revision/low_period_verify_result.log` | Records the script’s results (6/6 PASS). The run provides a high-precision numerical check without a rigorous QQbar/AA certificate. |
| §6 | `phase1_revision/gemini_finalcheck_task7.md` | Records Gemini’s final review comments on the experimental protocol. |
| §7 | `phase1_revision/formalization_matrix.md` | Matches the paper’s theorems to the six target Lean declarations and lists the corresponding mathematical objects and assumptions to be verified for each. |
| §7 | `phase1_revision/gemini_finalcheck_task8.md` | Records Gemini’s final review comments on the mapping from theorems to Lean declarations and the scope of verification. |
| §4–§7 | `phase1_revision/claude_review/improvement_dossier.md` | Collects the 44 textual revisions the authors supplied after Claude’s final review and identifies where each patch appears in the final version. |
| §4–§7 | `phase1_revision/bicheck/gpt_vs_gemini_reconciliation.md` | Matches each of Gemini’s 12 final review comments with GPT’s response and records the rulings on the two disputed points. |

---

## IV. Workstream A: 68-Point Problem Attack Archive (Archived)

### 1. Problem and Final Verdict
- **Objective**: Prove `volume (frontier (multibrotSet n)) = 0`. The case $n=2$ encompasses the celebrated open conjecture in complex dynamics that the boundary of the Mandelbrot set has two-dimensional Lebesgue measure zero.
- **Final Verdict**: **Archived, unsubmitted, discontinued**. All existing outputs constitute "locally conditional lemmas and technical reorganizations," not a proof of the target problem. Under current tools, libraries, and workflows, the subjective probability of obtaining the full 68 points within several months is assessed as **well below 1%**.

### 2. Direction Assessment and Six-Round Attack Log

| Stage | Source File | Core Mathematical Progress and Verdict |
|---|---|---|
| Direction assessment | `gpt_direction_assessment.md` | Verdict: **SKIP (0 points)**. The Lebesgue density theorem supplies a proof-by-contradiction framework but no area loss; "holes everywhere" does not imply measure zero (fat Cantor set $\times$ itself is a counterexample); infinite products require whole-level quantitative area loss with $\sum \delta_k = \infty$; invoking Avila–Lyubich–Shen (ALS) yields only $\mu(E_n \setminus R_n)=0$, leaving positive measure of the infinitely renormalizable locus $R_n$ unexcluded. |
| Round 2 | `gpt_breakthrough_result.md` | Certified a parameter disk of radius $s = 1/(4B^2)$ ($s=1/36$ at $h=-1$) inside $M_2$ from finite periodic-orbit data; obtained a pathwise divergence criterion $\sum (|P_h|\cdot |A_h v_p|^2)^{-1}=\infty$ via Tonelli + multiplier coordinates; combined with the PLY multiplier inequality to unconditionally exclude extreme satellite denominator-blowup subclasses. |
| Round 3 | `gpt_breakthrough2_result.md` | Resolved the key weight by proving a **two-sided area certificate** $\pi/64 \le |P_h|\cdot |A_h v_p|^2 \le 25\pi$ for certified quadratic-like return boxes via Rouché's theorem and the maximum modulus principle (the upper bound guarantees a per-level contribution $\ge 1/(25\pi)$); constructed an infinitely nested primitive path passing the certificate at every level. |
| Round 4 | `gpt_breakthrough3_result.md` | Finite-escape-layer area inequality: disk averaging + $5r$ covering shows that relative radius losses belong to $\ell^q$ ($q>2$) for a.e. parameter, yielding escape-rate bound $\log(1/r_N)=o(N^{1/2+\varepsilon})$; identified $\sum \sqrt{|E_m|}<\infty$ as an unproved sufficient condition and noted that $\ell^q(q>2)$ cannot replace $\ell^1$. |
| Round 5 | `gpt_finalattack_result.md` | Linked center and escape scales: proved on paper $1/4 \le \rho_{p^2}(h)\cdot |2A_h v_p| \le 10$ for period-$p$ ($p \ge 2$) centers $h$; eliminated the $\varepsilon$ from Round 4 to obtain a.e. $\log(1/r_N)=o(\sqrt{N})$; excluded fast-approaching paths entering $B(h, e^{-a p^{2/3}})$ infinitely often. |
| Five-round retrospective | `gpt_five_round_review.md` | Verdict: **SKIP**. Honestly characterized as "valuable technical reorganization, with no basis to claim a seminal breakthrough." The core gap is $\mu((E \cap R)\setminus G)=0$ (with typical unhandled regimes such as $-\log|c-h_p|=O(\log p)$), likely requiring research-level new results; formalizing ALS/PLY/multiplier coordinates/Koebe in Lean is estimated at multiple person-years. |
| Round 6 | `gpt_iterate_partial.md`, `gpt_iterate_result.md` | **Conditional theorem** on satellite-tower area decay: relative periods 2/3/4 correspond to 1/3/6 slots with weight sum $1/4+3/9+6/16=23/24<1$, yielding whole-level area decay $(23/24)^n$ under a dynamical covering hypothesis; simultaneously constructed a four-corner narrow-slit counter-check showing that polynomial-scale "slow approach" alone does not imply measure zero. The core gap was not unconditionally narrowed. |

### 3. Six Compiled Local Lean Lemmas (Lean 4.33.1 + Mathlib)
All 6 files below compiled cleanly via runner (`RC=0`, free of `sorry`/`axiom`/`admit`/`native_decide`), but each is solely a **standalone lemma under local hypotheses**, not a proof of the main theorem:

| File | Verified Content | Uncovered Scope (Honesty Boundary) |
|---|---|---|
| `area_decrease_scratch.lean` | General measure-theoretic lemma: if levelwise areas decay by factors $q_k$ with infimum 0, then $S$ has measure zero | Does not prove that actual parameter pieces satisfy the decay hypothesis |
| `orbit_tube.lean` | Finite-step perturbation bound $\|z_c(k)-z_h(k)\| \le 2 s b_k$ under given center orbit and radius control | Does not establish a fixed-proportion hole near an arbitrary boundary point |
| `return_box.lean` | `orbit_error`: recursive return-error control under smallness hypotheses | Does not guarantee the occurrence of such return segments for general parameters |
| `escape_layers.lean` | `next_two` ($>5/2$ escapes radius 3 in two steps) and `tail_bound` (telescoping bound for monotone radii) | Area integration and $5r$ covering are outside this file |
| `center_jet.lean` | `step_prod`, `return_prod` (purely algebraic product identities over commutative rings) | Complex parameter-plane escape-radius estimates are not formalized |
| `tower_weight.lean` | Conditional zero-measure theorem derived from weight sum $23/24<1$ under the satellite-tower covering hypothesis | Lacks a proof placing actual dynamical parameters under the covering hypothesis |

### 4. Derived Paper Potential Assessment (Bridge to Workstream B)
- `gemini_paper_final_answer.md` and `paper_novelty_check_excerpts.md` evaluated the novelty and publication feasibility of the standalone "explicit hyperbolic-component certificates, companion lemma, and residue–distance bounds" distilled from the above investigation:
  - Explicitly downgraded the priority claim on the companion lemma to **no priority claim** (`downgrade_to_no_claim`), positioning the contribution as "self-contained proofs + explicit certificates and distance bounds + Lean formalization";
  - Noted that the internal-address algorithm of Lau–Schleicher (math/9411238) runs in the opposite direction (parameter $\to$ address) from path-free algebraic certification (algebraic candidate $\to$ identity determination), that the identity in Levin 2007 (math/0702011) concerns $\rho'/\rho$ rather than the partial-fraction expansion of $1/F_q$, and flagged the need to inspect the full text of Levin 2002 (Fund. Math. 171) (completed in Phase 0).

---

## V. Workstream B: Major Revision Execution Archive (Fully Completed ✅)

This workstream was executed strictly in accordance with `phase0_revision/Mandelbrot_Research_Revision_Plan.md`, covering **Phase 0** (review audit and baseline cleanup) and **Phase 1** (core research advancement §3.1–§7).

### 1. Phase 0: `phase0_revision/` (Fully Completed ✅)

| Deliverable | Status | File(s) | Core Conclusion |
|---|---|---|---|
| Independent mathematical correctness audit | ✅ Completed | `proof_audit.md` (raw logs `p0_thm_audit.*`) | **Theorem A: `MINOR_GAP`** (reverse quantifier for satellite bifurcations shifted to literature verification; endpoint variant supplemented with proof that a nonzero resultant can still be constant); **Theorem B: `PASS`** (monicity, simple roots, period reduction, companion identity, area summation, and residue estimate all `VERIFIED`). |
| Errata for referee Issues A/B/C | ✅ Completed | `errata.md` (raw logs `p0_issues_ABC.*`) | All referee criticisms upheld, with drop-in English revision text provided; for Issue C, proved $\mu \ge p \cdot \operatorname{ord}_{c_0}(\lambda_p^k - 1) \ge p$ and **formally withdrew the original conjecture that "$\mu$ depends only on $k$."** |
| Originality literature comparison | ✅ Completed (two versions preserved) | `literature_novelty_review.md` (official Gemini review version), `literature_novelty_review.GPT_fallback.md` (historical GPT fallback during channel outage) | Re-fetched full text of Levin 2002 (20-page PDF) from impan.pl, and Lau–Schleicher (math/9411238) and Levin 2007 (math/0702011) from arXiv into `sources/`. Gemini review located Corollary 1(b) verbatim in Levin 2002, classifying Theorem B as a "quantitative strengthening" (medium confidence), while honestly marking most other items "unable to determine"; Milnor, Douady–Hubbard, and Basu–Pollack–Roy, whose full texts were not retrieved, were excluded from comparison by protocol. |
| Independent Gemini cross-check & reverse uniqueness | ✅ Completed | `gemini_crosscheck.answer.md`, `gemini_inverse_unique.answer.md`, `gemini_lit_ls/lev07/lev02.answer.md` | Cross-check of Phase 0 core conclusions achieved **8/8 agreement**; completed reverse-uniqueness verification and 4 literature comparison reports. |
| Lean compilation reproduction & axiom audit | ✅ Completed | `lean_build.log`, `axiom_audit.txt` | **All 7 Lean files exited with `exit_code=0`**, and all declarations are axiom-clean (using only `propext`, `Classical.choice`, `Quot.sound`), including the supplemental audits of `SatelliteFiberGate.oneFiber` and `m12_endpoint_cert`. Boundary: the code is a premise-guarded skeleton, not a full formalization of Theorems A/B. |

*(Note: The paper-theorem-to-Lean-declaration mapping table `formalization_matrix.md`, originally listed as pending in the Phase 0 table, was completed in Phase 1 §7 and archived at `phase1_revision/formalization_matrix.md`.)*

### 2. Phase 1: `phase1_revision/` (Fully Completed ✅)

| Section / Task | Status | Core Deliverable File(s) | Main Mathematical Results and Verification Summary |
|---|---|---|---|
| **§3.1** Period multiplicity obstruction of unreduced resultants | ✅ Completed | `multiplicity_obstruction.md`, `compute_dynatomic.out` | Proved the **exact multiplicity theorem** (stronger than the Phase 0 lower bound): at a genuine satellite $q=pk$ ($\operatorname{ord}(\zeta)=k \ge 2$), the zero multiplicity of the unreduced $Q$ is exactly **$p+q$** (using the Leau–Fatou flower theorem + unique critical point + transversality $\lambda'_e(b) \ne 0$); factor structure $M_q(c,T)=\prod_{d \mid q} U_{d,q/d}(c,T)^d$; the reduced equation $R = U_{p,k}\Delta_q$ has exact endpoint multiplicity 2 at genuine satellites. **Verified by sympy**: $Q_4$ contains the factor $(4c+5)^6$, matching the $p=2,k=2$ prediction $p+q=6$ ✓. |
| **§3.2** Local root separation and error control | ✅ Completed | `root_separation.md`, `compute_task2_check.log` | Derived a strict path-free threshold $T_0(d) = A(\Delta/2)^{D-M} d^M$, improving on the original $A d^D$ by a factor of $(\Delta/2d)^{D-M}$ without requiring endpoint coordinates (sympy check confirmed $T_0=2^{-14}$ vs $d^5=2^{-20}$, a 64x improvement); constructed a non-circular argument via the maximum modulus principle; same-endpoint separation $<2d$, distinct-endpoint separation $>6d$, with closed error budget. |
| **§3.3** Quantitative transversality of the multiplier map | ✅ Completed | `transversality.md` | Lower bound on the parent multiplier derivative, parabolic bifurcation analysis, endpoint continuity, and path-free separation conditions. |
| **§3.4** Complexity analysis | ✅ Completed | `complexity_analysis.md` | Complexity breakdown and conditional bounds for the path-free algebraic certification pipeline. |
| **§4** Residue–distance bound improvement | ✅ Completed | `residue_distance_improvement.md` | Proved the strict path-free bound $\operatorname{dist}(c, Z(F_q)) \le 4^{q+1}|F_q(c)|$ (exponential slope reduced from $5/2$ to $2$, strictly improving on the original constant for $q \ge 6$); pinpointed both amplification steps in $C_q^* \le S_q \le C_q$ and proved strict inequalities for $q \ge 3$; weighted area estimate $\beta_q \le \sqrt{3/(q-1)}$; exact values $C_1^*=1, C_2^*=2$, and bracketing $1.42 < C_3^* < 1.43$ for $q=3$ (**independently numerically verified, see §6**). Existence of a polynomial or period-independent bound remains open. |
| **§5** Unified theorem | ✅ Completed | `unified_certificate.md` | Established an end-to-end three-valued (`ACCEPT` / `REJECT` / `INCONCLUSIVE`) isolation–period–identity–error certification pipeline and halting conditions for A/B; conditional uniqueness requires witness disk radius $R < \min\{d_2, \rho - e\}$; explicitly documented the honest obstruction that the path-free version cannot distinguish bifurcation angles. |
| **§6** Experimental protocol | ✅ Completed | `experiment_report.md` | Algebraic labeling, independent ground-truth construction, strict error acceptance/rejection criteria, 20-field logging schema (field names and order follow the [original task sheet](phase0_revision/Mandelbrot_Research_Revision_Plan.md)), and runner-executable checklist targeting $q=3$ (rabbit / conjugate rabbit / airplane) and $q=4,5,6$. **Note: This document is an experimental protocol, not measured experimental data.** |
| **§7** Formalization mapping | ✅ Completed | `formalization_matrix.md` | Section 7 compares six Lean targets with the corresponding propositions in the paper. Phase 0 compilation and axiom-audit results are reported as recorded; this final-review round additionally performed a real full compilation of the archived source in the locked environment (13/13 passing, see `phase1_revision/final_audit/lean_audit/`). The Section 7 table gives the implementation status of each target in the archived source and the scope of each implemented declaration. Passing builds/axiom audits do not constitute a full formalization of Theorems A/B. |

### 3. Tripartite Verification and Final-Review Closure
- **Machine computational evidence (runner sympy)**: `compute_dynatomic.out` (exact factorizations of $Q_2, Q_4$ matching $p+q=6$), `compute_task2_check.log` (numerical verification of the 64x threshold improvement in §3.2).
- **Gemini blind review and final review** (summarized in `phase1_revision/gemini_review_summary.md`):
  - Phase 0 cross-check: **8/8 agreement** (`phase1_revision/crosscheck_gemini.md` / `phase0_revision/gemini_crosscheck.answer.md`);
  - Phase 1 early-section theorem blind review: **5/5 correct** (`phase1_revision/gemini_p1_review.answer.md`);
  - Phase 1 §4–§7 independent final review (`gemini-4-neon` / `xhigh` + unlimited tokens): task5 (§4), task6 (§5), and task8 (§7) initially rated `MINOR_ISSUES`, and task7 (§6) rated `PASS`; **all `must_fix` items were subsequently corrected by Gemini and committed**, closing the 7/7 review loop.
  - **Bidirectional review loop (GPT↔Gemini → adjudication, see `phase1_revision/bicheck/`)**: the 12 final-review opinions were returned to the author (GPT) for item-by-item response — **10 ACCEPT / 2 CONTEST**. Both contests did not overturn the review but identified newly introduced residual errors in Gemini's applied corrections (§5 REJECT closed-/open-disk boundary; §7 `native_decide` axiom over-assertion). These were returned to Gemini for independent adjudication; **both were ACCEPT_ANTI (author's correction accepted)** and precisely written back. The three-way loop is fully converged with no outstanding mathematical conflict. Ledger: `phase1_revision/bicheck/gpt_vs_gemini_reconciliation.md`.
  - **Independent numerical verification of low-period bounds**: an mpmath 90-digit reimplementation of the embedded SageMath script passed all 6 assertions — $C_3^*=1.4231122...\in(1.42,1.43)$, $q=3$ root-pair midpoint ratio $1.365<1.4$, and for $q=4,5$, $\min|z+\tfrac12|=0.5$ with $S_4=3.371<4,\ S_5=2.484<6$ (script/log: `low_period_verify_mpmath.py` / `low_period_verify_result.log`). This is high-precision numerical verification, **not a QQbar/AA exact certificate**.
  - **Claude expert final-review round (2026-12-05, see `phase1_revision/claude_review/`)**: on the new endpoint `[高价稳定次kiro]claude-opus-5-5-thinking` / `xhigh`, acting as a complex-dynamics expert with a graduate-thesis standard.
    - **Block-wise review**: all four blocks §4–§7 rated `MINOR_REVISION`, 25 opinions raised (mathematical rigor, thesis style, integrity); all returned to the author (GPT) — **25 IMPROVE texts, 0 contests** (`claude_vs_gpt_reconciliation.md`, `claude_review{5..8}.answer.md`).
    - **Full-text review**: the whole draft was rated `MINOR_REVISION`, `public_repo_ready=false`, with 8 must_fix plus global/integrity/structure issues (`fulltext/fulltext_review.md`) — notably a typo in the README round-6 weight identity, the 25 patches being archived but not merged, the inaccurate "three-way verified" label for all eight blocks, symbol drift, and an API-key leak. All returned to GPT — **19 IMPROVE, 0 contests** (`fulltext/gpt_improve/`).
    - **Merge & security**: deterministic text fixes merged into the draft — README weight identity corrected to $1/4+3/9+6/16=23/24$ (runner verified `tower_weight.lean`'s `towerQ` weights are $1/2^2,1/3^2,1/4^2$); §5 "equivalent→in particular", "$R=\min$ is always $b$", example title normalized; mpmath verification status written into §4. The remaining 39 patches were integrated into the draft field-by-field by the GPT author on 2026-12-05 under a unified notation table (relay `gpt-6.2-astra`/`xhigh`, single-field anti-truncation requests); all 44 patches are now merged. Per-patch texts, the unified notation table and the patch→draft-location ledger are in `improvement_dossier.md` and `landing/`. The API key was redacted from the working tree and purged from git history with a force-push. All review texts, improvements and the dossier are in `phase1_revision/claude_review/`.
    - **Unified integration complete (2026-12-05)**: all 44 patches merged into the §4–§7 draft and both READMEs; a Results-at-a-Glance section, references and an accompanying-file index were added, and notation unified under a single symbol table. Both PDFs were re-rendered. All merge-related `must_fix` items from the full-text review are resolved, qualifying the draft for re-review toward PASS.

---

## VI. Key Honesty Boundaries and Unexecuted-Item Disclosures

To prevent any misinterpretation, readers and citers of any result in this repository must strictly observe the following boundaries:

1. **Proved vs. Open (Workstream A)**:
   - The 68-point problem `volume(frontier(multibrotSet n)) = 0` is **unsolved and unsubmitted**; the 6 compiled `.lean` files are local lemmas only and do not contain the main theorem; the core gap $\mu((E \cap R)\setminus G)=0$ and the extension to $n>2$ remain open.
2. **Inherent Boundaries of Path-Free Certification (Workstream B)**:
   - The constructions in §3.1–§5 **do not track bifurcation paths and do not pre-identify the correct satellite**; when two candidates share the same endpoint, a pure root-separation threshold cannot distinguish their dynamical identities; the path-free version likewise does not distinguish bifurcation angles (which require additional dynamical input).
3. **Conditional Results and Undecided Questions (Workstream B)**:
   - §5 is a conditional combination of the Phase 0 interfaces A and B, not an independent proof of A or B. Each invocation presupposes the original statement of the relevant interface; for a concrete input, its conclusion may be cited only after all applicability conditions of the original statement have been verified. The closed-disk difference-quotient isolation and prime-factor period filtering in §5 still hold under their stated hypotheses. If the conditions required by a particular invocation are unverified, that invocation yields no decision; absent an independent criterion, the result remains `INCONCLUSIVE` and cannot be used to exclude a candidate.
   - The §3.4 complexity analysis and §5 uniqueness theorem carry explicit hypotheses (such as witness disk radius $R < \min\{d_2, \rho - e\}$); §4 has not settled whether a polynomial or period-independent residue–distance constant bound exists.
4. **Protocol-Only / Unexecuted Items (Do Not Treat Projections as Measurements)**:
   - `phase1_revision/experiment_report.md` (§6) is an **executable experimental protocol containing no measured experimental data**; the embedded code in §5 and §6 (sympy elimination, Python exact-front-end self-check) is self-reported as unrun. Actual machine computation in Phase 1 is limited to: sympy symbolic computation for §3.1/§3.2 (`compute_dynatomic.out`, `compute_task2_check.log`) and mpmath numerical verification of §4 low-period assertions ($q=3,4,5$); no full CAS benchmarks or end-to-end numerical experiments were run. GPT/Gemini text/derivation review is **model review**; agreement does not constitute machine verification or certification.
   - The §4 numerical claims — $1.42<C_3^*<1.43$, $q=3$ midpoint ratio $<1.4$, and for $q=4,5$, $\min|z+\tfrac12|=1/2$ and $S_4<4,S_5<6$ — have **passed independent high-precision numerical verification** with mpmath at 90 digits (see `low_period_verify_result.log`, 6/6 PASS). This is **not** an exact QQbar/AA algebraic certification: the floating-point check gives no rigorous error enclosure for the roots and candidate values. Therefore GPT and Gemini jointly maintain that, until exact-comparison certificates exist, the text must keep the wording "independently numerically verified, pending rigorous certification" rather than calling these proven.
5. **Lean Formalization Boundaries**:
   - All compiled Lean files (6 in Workstream A + 7 in Workstream B) are axiom-clean (free of `sorry`/`axiom`/`admit`/`native_decide`), but all take certain underlying complex-dynamics theorems or endpoint/truncation conditions as hypotheses; `formalization_matrix.md` is **a mapping and to-be-verified list of 6 target declarations, with only `main_skeleton`'s dependency structure confirmed**; the other five cannot be taken as having discharged their obligations from names alone, for lack of complete type signatures. It does not constitute an end-to-end formalization of Theorems A/B or the 68-point problem.
6. **Literature Novelty-Check Boundaries**:
   - Full-text verification was restricted to the sources actually retrieved into `phase0_revision/sources/`: Levin 2002, Levin 2007, and Lau–Schleicher (math/9411238); full texts of Milnor, Douady–Hubbard, and Basu–Pollack–Roy were not obtained, and priority/comparison claims relative to them remain explicitly open.

---

## References

- [Levin 2002] G. Levin, *On an analytic approach to the Fatou conjecture*, *Fundamenta Mathematicae* **171** (2002) (page range not confirmed from the stored PDF; not filled in).
- [Levin 2007] G. Levin, *Multipliers of periodic orbits of quadratic polynomials and the parameter plane*, [arXiv:math/0702011](https://arxiv.org/abs/math/0702011) (2007).
- [Lau–Schleicher] E. Lau and D. Schleicher, *Internal addresses of the Mandelbrot set and Galois groups of polynomials*, [arXiv:math/9411238](https://arxiv.org/abs/math/9411238) (1994/2012).
- [Douady–Hubbard, external coordinates and rays for the quadratic family] A. Douady and J. H. Hubbard, *Étude dynamique des polynômes complexes*, parts I–II, Publications Mathématiques d’Orsay 84-02 and 85-04 (1984–1985).
- [Douady–Hubbard, straightening theorem] A. Douady and J. H. Hubbard, *On the dynamics of polynomial-like mappings*, Ann. Sci. École Norm. Sup. (4) **18** (1985), 287–343.
- [Leau–Fatou petal theorem] A classical result on the local dynamics of parabolic points, cited through Levin 2002 and the Douady–Hubbard references above; the original manuscripts were not independently checked.
- [PLY multiplier inequality] The Pommerenke–Levin–Yoccoz inequality relating multipliers and parameter position, cited via Levin 2002/2007.
- [Avila–Lyubich–Shen] Results on rigidity/uniqueness in the quadratic family, cited as background; the full text was not independently checked.
- [Milnor] J. Milnor, *Dynamics in One Complex Variable*, cited as a standard reference on quadratic-family dynamics; the full text was not independently checked.
- [Basu–Pollack–Roy] S. Basu, R. Pollack, and M.-F. Roy, *Algorithms in Real Algebraic Geometry*, cited as a classical source for real algebraic decomposition and quantifier elimination; the full text was not independently checked.

The main text identifies the specific classical propositions used and the objects to which they apply. Citations distinguish published results (such as those on external rays or straightening) from literature not independently verified in full and from the verification of specific labels in the examples considered here; the latter entries serve only as background and are not used as the basis of any conclusion in this paper.
