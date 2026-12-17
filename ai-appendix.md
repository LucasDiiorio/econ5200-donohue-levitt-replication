# AI appendix · ECON 5200 replication

**Draft.** Verify the disclosure, complete the entries using the course rubric, and include the full relevant transcripts before submission.

## Independent work

I completed Sections 1 and 2 without AI assistance. I supplied my completed notebook before requesting assistance on Section 3.

## P.R.I.M.E. entries

These draft entries summarize the process. Compare them with your original prompts and complete any missing details.

### Section 3 · Robustness

- **Prep** I supplied the completed Table IV notebook and the robustness rubric.
- **Request** I requested four additional checks and their interpretation.
- **Iterate** I reviewed suggested code and ran the regressions in Colab. I shared my results and opted to omit the regional plot.
- **Mechanism check** The 1985–1997 sample has no states awaiting legalization. The continuous exposure measure guided the choice of robustness exercises.
- **Evaluate** I compared the baseline estimates with Table IV and examined how the sign and precision changed. Murder was the least stable outcome.

### Section 4 · Assessment

- **Prep** I supplied the assessment question and raised a possible coding error involving murder.
- **Request** I asked whether the documented error affected the replicated table.
- **Iterate** I chose a written assessment and did not re-estimate Table VII.
- **Mechanism check** State-by-year effects can be estimated alongside age-varying exposure in Table VII. They would absorb the state-year exposure in Table IV.
- **Evaluate** The error has no direct effect on Table IV. The national attribution requires additional assumptions.

### Section 5 · External replication

[Insert the actual P.R.I.M.E. entry and transcript for this section. If you used no AI, describe that accurately.]

### Section 6 · Repository

- **Prep** I supplied the clean-checkout requirements and both notebook versions.
- **Request** I asked how to prepare and test the repository.
- **Iterate** ChatGPT prepared a draft runner, dependency pins, downloader, README and appendix. I authorized a full run of the updated notebook. The runner saves the Section 3 tables and figures.
- **Mechanism check** The runner discards saved output and checks recomputed estimates against the reported table.
- **Evaluate** ChatGPT's local clone passed in 10.6 seconds on Linux with Python 3.12.16. [Add my own clean-checkout test of the submitted repository.]

## Full transcripts for Sections 3–6

[Insert the full relevant conversation text, including prompts, assistant replies, code and corrections. Include relevant screenshots or transcribed outputs. Exclude unrelated chats and private credentials. The summary log below does not replace these transcripts.]

## Supporting interaction log

# AI use appendix
ECON 5200 · Donohue and Levitt (2001) replication

This log covers this ChatGPT conversation beginning December 16, 2026. It preserves student prompts verbatim and summarizes assistant responses.

## 1. Project introduction

**Student**

> I am currently replicating the economics paper " **Difference-in-differences — Donohue & Levitt (2001), legalized abortion and crime**". I am going to attach the un-aided section of the headline table in to the chat to begin with

**ChatGPT** agreed to track the code, variable definitions, regression specifications and results.

## 2. Documentation request

**Student** (attached `Replication.ipynb`)

> Please keep track of the chat log so we may create an AI.md appendix

**ChatGPT** inspected the notebook structure and started this log. The student identified the headline table work as unaided. The uploaded notebook already contained the six Table IV specifications, the Prais–Winsten correction, the comparison with published results and the discrepancy log.

**Scope of assistance** ChatGPT did not edit the notebook, run the regressions or independently verify the results in these exchanges.

## 3. Section 3 instructions

**Student**

> I will now give you the paramters for section 3

**ChatGPT** agreed to review the requirements against the notebook and document the discussion.

**Student**

> ## **Section 3: Robustness — Where You Go Beyond (28 pts)**
>
> At least **four** exercises the original did not run. Choose from, or justify alternatives to:
>
> - **Modern estimators.** If the paper uses TWFE on staggered adoption, re-estimate with a not-yet-treated comparison and report the difference. This is the single highest-value exercise available on the DiD paper.
> - **Specification curve.** Every defensible combination of controls, sample restriction and functional form, plotted with intervals.
> - **Sensitivity to unobserved confounding.** How strong would it have to be, benchmarked against an observed covariate?
> - **Inference.** Re-run with clustering at the level of treatment assignment, and with a wild cluster bootstrap if the cluster count is small.
> - **Bandwidth or instrument strength.** For RD, sensitivity across bandwidths and to the polynomial order. For IV, the first stage under alternative samples, and weak-instrument-robust intervals.
> - **Placebo.** An outcome that should not respond, or a period before treatment.
>
> For each: what you did, what you found, and **what it implies about the original claim**. That third part is what is being graded.

**ChatGPT** compared the notebook with the [published paper](https://pricetheory.uchicago.edu/levitt/Papers/DonohueLevittTheImpactOfLegalized2001.pdf). Table IV uses continuous exposure after all states had legalized abortion. ChatGPT recommended jurisdiction-clustered inference, a specification curve, sensitivity to omitted variables and a leave-one-region-out analysis. These are proposals pending the student's decision. No robustness results were computed.

## 4. Methodological ambiguities to revisit

**Student**

> Also make a note of the methodological ambiguities for later

**ChatGPT** recorded two issues already identified by the student in Section 2 of the uploaded notebook.

1. **Standard errors.** HC1 reproduces the published standard errors to three decimal places. Check whether the authors documented the exact heteroskedasticity correction elsewhere. A match at published precision cannot uniquely identify the correction.
2. **The 50% headline claim.** Trace how the authors translated category-specific estimates into a share of the 1991–1997 national crime decline. Identify the counterfactual, aggregation weights and denominator before assessing that share. Replicating Table IV alone does not establish it.

Both questions remain open.

## 5. Section 3 workflow

**Student**

> Perfect now lets follow your format for Section 3 Robustness

**Student**

> I would like to do the coding for the robustness myself

**ChatGPT** inspected the saved Table IV results and checked data availability in the replication archive. The student will write the robustness code. ChatGPT provided guidance on comparing HC1 and jurisdiction-clustered inference while holding the fitted model fixed. No robustness code was written or run and the original notebook was unchanged.

## 6. Section 3.1 code review before execution

**Student**

> You may write the code just do not under go any calculation without my knowledge I want to see exactly what you want me to input in case I have questions

**ChatGPT** supplied an unexecuted Colab cell for the three fully controlled specifications. The proposed cell reuses the saved estimates of serial correlation, checks the coefficients and HC1 standard errors against Section 2, and reports jurisdiction-clustered inference. The student will review the code before any calculation. No notebook changes or calculations were made in this exchange.

## 7. Section 3.1 results

**Student** supplied the following Colab output.

```text
Crime category	Coefficient	HC1 SE	Clustered SE	SE ratio	P-value	CI lower	CI upper	Observations	Clusters
0	Violent crime	-0.1286	0.0241	0.0308	1.2758	0.0001	-0.1904	-0.0667	663	51
1	Property crime	-0.0909	0.0178	0.0229	1.2862	0.0002	-0.1368	-0.0450	663	51
2	Murder	-0.1206	0.0468	0.0506	1.0815	0.0211	-0.2223	-0.0189	663	51
```

**ChatGPT** drafted the interpretation using the student's output. Clustering increased all three standard errors. All three associations remained negative and significant at 5%. The exercise assesses uncertainty around the coefficients and leaves causal identification and the national 50% attribution unresolved. No independent calculations were run.

## 8. Section 3.2 specification curve

**Student**

> Alright we may proceed to the specification curve

**ChatGPT** proposed crossing four control sets with three samples and two exposure functions. The proposed code compares slopes at a common population-weighted exposure mean for each outcome, re-estimates serial correlation for each specification, checks the baseline against Section 3.1 and plots pointwise jurisdiction-clustered intervals. The new exercise is the systematic comparison across combinations. Some individual specifications overlap with the paper. Code and plots remain unexecuted pending student review.

## 9. Section 3.2 sample verification and proposed estimation

**Student**

Control specifications: 4 Sample restrictions: 3 Functional forms: 2 Specifications per crime category: 24 Total regressions: 72&#x20;

|       |           **Sample** | **Observations** | **Jurisdictions** | **First year** | **Last year** |
| ----: | -------------------: | ---------------: | ----------------: | -------------: | ------------: |
| **0** |          Full sample |              663 |                51 |           1985 |          1997 |
| **1** |           Exclude DC |              650 |                50 |           1985 |          1997 |
| **2** | Exclude early states |              598 |                46 |           1985 |          1997 |

**ChatGPT** reviewed the reported sample counts and supplied the next Colab cells for estimation, baseline verification and plotting. Centering exposure at the full-sample weighted mean makes the linear term in each quadratic model the slope at that reference value. The student has not yet supplied the regression results. ChatGPT did not run calculations or modify the notebook.

## 10. Interpreting the sample table

**Student**

> Wait what is the interpretation of thos results?

**ChatGPT** explained that the table verifies the sample restrictions and common time period. The counts describe planned models. The table contains no estimated effects or evidence of coefficient stability. No calculations were run.

## 11. Section 3.2 estimation and verification

**Student**

> Ok let us continue make sure you are maintaining the agreed formatting

**ChatGPT** supplied a methodology paragraph followed by one Colab cell combining estimation and verification. The proposed code checks the panel structure, estimates each specification and compares the full-sample linear models with Section 3.1. The assistant did not execute any regressions. Interpretation and implications await the student's results.

## 12. Section 3.2 baseline verification

**Student**

Total regressions completed: 72 Baseline verification passed.&#x20;

|        | **Crime category** | **Coefficient** | **Standard error** | **P-value** | **CI lower** | **CI upper** |
| -----: | -----------------: | --------------: | -----------------: | ----------: | -----------: | -----------: |
| **18** |      Violent crime |         -0.1286 |             0.0308 |      0.0001 |      -0.1904 |      -0.0667 |
| **42** |     Property crime |         -0.0909 |             0.0229 |      0.0002 |      -0.1368 |      -0.0450 |
| **66** |             Murder |         -0.1206 |             0.0506 |      0.0211 |      -0.2223 |      -0.0189 |

**ChatGPT** explained that the three baseline fits reproduce Section 3.1. The other specifications still require examination. ChatGPT supplied an unexecuted summary cell reporting the spread, direction and significance of the estimated slopes by outcome. No independent calculations were run.

## 13. Section 3.2 specification summary

**Student**

```text
Crime category	Specifications	Minimum	Median	Maximum	Negative	Significant	Negative (%)	Significant (%)	Negative and significant (%)
0	Violent crime	24	-0.1858	-0.1244	-0.0462	24	14	100.0000	58.3333	58.3333
1	Property crime	24	-0.1271	-0.0839	-0.0272	24	14	100.0000	58.3333	58.3333
2	Murder	24	-0.2612	-0.1207	0.0424	20	8	83.3333	33.3333	33.3333
```

**ChatGPT** interpreted the stability of the negative slopes for violent and property crime and the greater sensitivity of the murder estimates. The summary alone cannot identify which choices account for changes or quantify the share of the national decline. ChatGPT supplied unexecuted plotting code for ranked slopes, pointwise clustered intervals, baseline markers and a specification matrix. No independent calculations were run.

## 14. Section 3.2 figure interpretation

**Student** supplied six screenshots showing the ranked estimates and specification matrices for violent crime, property crime and murder.

**ChatGPT** matched each curve to its matrix. All four positive murder slopes occur in quadratic models excluding DC, one per control set. Each interval includes zero. The same combination yields the weakest negative violent crime estimates. Property crime stays negative. The baseline sits near the middle of each curve. ChatGPT drafted the interpretation and implications using the supplied figures and summary only. No regressions or calculations were run.

## 15. Section 3.2 plotting warning

**Student**

> How should I clean that?

**ChatGPT** suggested passing NumPy arrays to Matplotlib for both error-bar calls to avoid implicit conversion of a single-element pandas Series. Only the plotting cell needs to be rerun. The proposed fix has not been tested in the student's Colab session.

## 16. Section 3.3 sensitivity to unobserved confounding

**Student**

> I believe we have to do the sensitivity test?

**ChatGPT** distinguished specification sensitivity from omitted-variable sensitivity. Proposed a point-estimate robustness value following [Cinelli and Hazlett (2020)](https://carloscinelli.com/files/Cinelli%20and%20Hazlett%20%282020%29%20-%20Making%20Sense%20of%20Sensitivity.pdf) on the weighted, transformed baseline models with fixed serial correlation. Unemployment provides an illustrative partial R-squared benchmark. ChatGPT supplied unexecuted Colab code. No results have been calculated or interpreted.

## 17. Section 3.3 robustness values and proposed unemployment benchmark

**Student**

| **Crime category** | **Coefficient** | **Residual DF** | **Partial R-squared** | **Robustness value** | **Robustness value (%)** |         |
| -----------------: | --------------: | --------------: | --------------------: | -------------------: | -----------------------: | ------- |
|              **0** |   Violent crime |         -0.1286 |                 591.0 |               0.0717 |                   0.2420 | 24.1961 |
|              **1** |  Property crime |         -0.0909 |                 591.0 |               0.0966 |                   0.2779 | 27.7854 |
|              **2** |          Murder |         -0.1206 |                 591.0 |               0.0290 |                   0.1586 | 15.8558 |

**ChatGPT** interpreted the equal-strength thresholds for eliminating the point estimates and distinguished them from significance thresholds. Proposed a hypothetical confounder with partial R-squared values matching unemployment in the exposure and outcome regressions, with bias directed toward zero. The student will run the benchmark. No independent calculations were performed.

## 18. Section 3.3 unemployment benchmark results

**Student**

| **Crime category** | **Original coefficient** | **Robustness value (%)** | **Unemployment R2 abortion (%)** | **Unemployment R2 crime (%)** | **Estimated bias magnitude** | **Adjusted coefficient** |         |
| -----------------: | -----------------------: | -----------------------: | -------------------------------: | ----------------------------: | ---------------------------: | -----------------------: | ------- |
|              **0** |            Violent crime |                  -0.1286 |                          24.1961 |                        3.7686 |                       0.0051 |                   0.0007 | -0.1279 |
|              **1** |           Property crime |                  -0.0909 |                          27.7854 |                        5.3267 |                       3.0943 |                   0.0116 | -0.0793 |
|              **2** |                   Murder |                  -0.1206 |                          15.8558 |                        7.0790 |                       0.2331 |                   0.0093 | -0.1113 |

**ChatGPT** interpreted the student’s results. All adjusted estimates remain negative. Property crime shows the largest change under the unemployment benchmark, while murder has the lowest equal-strength robustness value. The exercise concerns point estimates and does not establish adjusted significance, causality or the share of the national decline. No independent calculations were performed.

## 19. Section 3.4 leave-one-region-out analysis

**Student**

> Alright Lets do the fourth!

**ChatGPT** verified the [U.S. Census Bureau regional classifications](https://www2.census.gov/geo/pdfs/maps-data/maps/reference/us_regdiv.pdf) and proposed omitting each region in turn while retaining the fully controlled Table IV specification. Supplied an unexecuted Colab cell to match shortened state labels, validate the panel and create four restricted samples. No regional counts or regressions were computed by ChatGPT.

## 20. Section 3.4 regional composition and estimation

**Student**

Unmatched jurisdictions: []  Regional composition:&#x20;

|       | **Region** | **Jurisdictions** | **Observations** | **First_year** | **Last_year** |
| ----: | ---------: | ----------------: | ---------------: | -------------: | ------------: |
| **0** |    Midwest |                12 |              156 |           1985 |          1997 |
| **1** |  Northeast |                 9 |              117 |           1985 |          1997 |
| **2** |      South |                17 |              221 |           1985 |          1997 |
| **3** |       West |                13 |              169 |           1985 |          1997 |

svg

svg

Leave-one-region-out samples:&#x20;

|       | **Excluded region** | **Remaining jurisdictions** | **Remaining observations** | **First year** | **Last year** |
| ----: | ------------------: | --------------------------: | -------------------------: | -------------: | ------------: |
| **0** |           Northeast |                          42 |                        546 |           1985 |          1997 |
| **1** |             Midwest |                          39 |                        507 |           1985 |          1997 |
| **2** |               South |                          34 |                        442 |           1985 |          1997 |
| **3** |                West |                          38 |                        494 |           1985 |          1997 |

**ChatGPT** interpreted the sample checks and explained how changes in precision can affect significance. Supplied unexecuted code for 12 regional exclusions with re-estimated serial correlation and jurisdiction-clustered intervals. The code also checks full-sample results against Section 3.1. No independent calculations were performed.

## 21. Section 3.4 regional results and Section 3 synthesis

**Student**

Baseline verification passed. Total regressions completed: 15 Alternative regressions: 12&#x20;

|        | **Crime category** | **Excluded region** | **Coefficient** | **Standard error** | **P-value** | **CI lower** | **CI upper** | **Change** | **Absolute change** | **Significant** | **Observations** |
| -----: | -----------------: | ------------------: | --------------: | -----------------: | ----------: | -----------: | -----------: | ---------: | ------------------: | --------------: | ---------------: |
|  **0** |      Violent crime |     None (Baseline) |         -0.1286 |             0.0308 |      0.0001 |      -0.1904 |      -0.0667 |     0.0000 |              0.0000 |            True |              663 |
|  **1** |      Violent crime |           Northeast |         -0.0982 |             0.0401 |      0.0188 |      -0.1792 |      -0.0171 |     0.0304 |              0.0304 |            True |              546 |
|  **2** |      Violent crime |             Midwest |         -0.1161 |             0.0333 |      0.0012 |      -0.1835 |      -0.0487 |     0.0125 |              0.0125 |            True |              507 |
|  **3** |      Violent crime |               South |         -0.1445 |             0.0250 |      0.0000 |      -0.1954 |      -0.0936 |    -0.0159 |              0.0159 |            True |              442 |
|  **4** |      Violent crime |                West |         -0.1469 |             0.0349 |      0.0002 |      -0.2176 |      -0.0761 |    -0.0183 |              0.0183 |            True |              494 |
|  **5** |     Property crime |     None (Baseline) |         -0.0909 |             0.0229 |      0.0002 |      -0.1368 |      -0.0450 |     0.0000 |              0.0000 |            True |              663 |
|  **6** |     Property crime |           Northeast |         -0.0792 |             0.0357 |      0.0321 |      -0.1514 |      -0.0071 |     0.0117 |              0.0117 |            True |              546 |
|  **7** |     Property crime |             Midwest |         -0.0856 |             0.0271 |      0.0031 |      -0.1405 |      -0.0307 |     0.0053 |              0.0053 |            True |              507 |
|  **8** |     Property crime |               South |         -0.1097 |             0.0228 |      0.0000 |      -0.1562 |      -0.0632 |    -0.0188 |              0.0188 |            True |              442 |
|  **9** |     Property crime |                West |         -0.0758 |             0.0245 |      0.0038 |      -0.1255 |      -0.0261 |     0.0152 |              0.0152 |            True |              494 |
| **10** |             Murder |     None (Baseline) |         -0.1206 |             0.0506 |      0.0211 |      -0.2223 |      -0.0189 |     0.0000 |              0.0000 |            True |              663 |
| **11** |             Murder |           Northeast |         -0.0664 |             0.0786 |      0.4030 |      -0.2252 |       0.0924 |     0.0541 |              0.0541 |           False |              546 |
| **12** |             Murder |             Midwest |         -0.0784 |             0.0499 |      0.1246 |      -0.1795 |       0.0227 |     0.0421 |              0.0421 |           False |              507 |
| **13** |             Murder |               South |         -0.1834 |             0.0369 |      0.0000 |      -0.2585 |      -0.1084 |    -0.0629 |              0.0629 |            True |              442 |
| **14** |             Murder |                West |         -0.1354 |             0.0517 |      0.0127 |      -0.2401 |      -0.0307 |    -0.0149 |              0.0149 |            True |              494 |

**ChatGPT** interpreted the differences in coefficient magnitude and precision, supplied an unexecuted plot cell and drafted a synthesis of all four exercises. The regional estimates do not test equality across samples. The 50% attribution remains unverified. No independent calculations were performed.

## 22. Overall Section 3 conclusion

**Student**

> Lets just do the overall conclusion since we know that murder is the least robust parameter

**ChatGPT** drafted a conclusion from the four reported exercises at the student's request, skipping the regional plot. The synthesis distinguishes the stability of the negative associations from the uncertainty surrounding the 50% national attribution. No new calculations were performed.

## 23. Section 4 assessment and coding error

**Student**

> So now on to section 4
> We want to know if the original findings finding hold? Options are not limited to yes and no: it may hold in a narrower population, at a smaller magnitude, or under an assumption the authors did not state.
>
> Be specific and be fair. The paper was written with the tools of its time, and the standard is whether the claim survives, not whether the authors used methods published after them. Further more there is a coding error let us see if we can find it. I suspect it may have to do with the murder rate

**ChatGPT** inspected the notebook, the crime CSV header and the archived Stata comparisons in fg_mar07/regs/styrage/orig_dl/dlabo.do (lines 116–124). The archived comparisons contain models with and without the intended state-by-year interactions. The documented omission affected Table VII violent and property arrests. Murder was excluded from Table VII. A separate per-capita outcome change matters for interpreting cohort size. Page 414 clarifies the counterfactual underlying the national attribution. The student’s Table IV evidence supports a narrower conclusion. No regressions were run, no raw rate reconciliation was performed and no notebook edits were made.

**Sources** [Donohue and Levitt (2001)](https://pricetheory.uchicago.edu/levitt/Papers/DonohueLevittTheImpactOfLegalized2001.pdf), [Foote and Goetz (2008) and replication archive](https://www.bostonfed.org/publications/research-department-working-paper/2005/the-impact-of-legalized-abortion-on-crime-comment.aspx), [Donohue and Levitt (2008) reply](https://doi.org/10.1162/qjec.2008.123.1.425).

## 24. Does the Table VII error affect Table IV?

**Student**

> Would the original coding error affect our reproduced headline table

**ChatGPT** explained that Table IV has one observation per jurisdiction and year. State-by-year fixed effects would absorb all variation in effective abortion exposure. The omission in Table VII affects separate age-specific evidence for the causal interpretation. No change to Table IV or Section 3 follows from this error alone.

## 25. Scope of the Section 4 verdict

**Student**

> Ok well then we can identifiy when talking about whether or not our results held up and say it has no impact

**ChatGPT** incorporated the documented Table VII error into the verdict on Table IV. It had no direct effect on the replicated coefficients or the four robustness exercises. The distinction matters when evaluating the broader causal claim. No new calculations were performed.

## 26. Section 4 discussion

**Student**

> Yeah we should just be discussing at this point no coding

**ChatGPT** drafted a prose assessment of the replication, the four robustness exercises, the scope of the coding error and the counterfactual behind the national claim. No analytical code or calculations were added.

## 27. Section 6 repository preparation

**Student**

## **Section 6: Your Own Repository (12 pts)**

Section 5 grades whether you can test somebody else's reproducibility. This one grades your own, and it is graded the same way: from a clean checkout, on a machine with none of your files on it.

Do it yourself before you submit. Clone your own repository into an empty directory, build the environment from `requirements.txt`, and run it end to end. Whatever breaks there is exactly what will break for the person grading it.

Ship:

- `requirements.txt` with pinned versions
- the data, or a `download_data.py` that fetches it — whichever the licence permits, and say which and why
- a `README.md` naming the **one command** that reproduces your headline table, and the runtime to expect. "Run the notebooks in order" is not reproducible unless the order is stated and the notebooks tolerate it
- `ai-appendix.md` — the P.R.I.M.E. entries and full transcripts for your Sections 3 to 6 work, plus an explicit statement that Sections 1 and 2 were unaided

The number your README claims must be the number the clean checkout produces. A repo that reproduces a *different*number from the one in your report scores zero here, however good the code is.

How do I do this?

**ChatGPT** prepared a draft repository around the uploaded Sections 1–2 notebook. Verified the data downloads and Python dependency installation. A kernel launch failed in this environment, so the runner uses a Python process for standard notebook cells. No analysis was executed. The latest notebook, full relevant transcripts, Section 5 disclosure and measured run time still require completion.

## 28. Section 6 clean local run

**Student** uploaded Replication(2).ipynb.

**ChatGPT** asked, “You asked to review calculations first. May I run `python reproduce.py` on a fresh local clone of the updated repository? It will execute all notebook cells, including the Table IV and Section 3 regressions, and record the runtime. Your instructor still asks you to test your own checkout.”

**Student** “Yes, run the full local check”

**ChatGPT** used the updated notebook unchanged under the filename Replication.ipynb in a fresh local Git clone. Python 3.12.16 on Linux x86_64 installed the pinned dependencies and passed pip check. Starting with no data directory, the reproduction command verified both downloads and ran the notebook. The runner matched all six Table IV coefficients and standard errors to four decimal places, checked 663 observations and saved the robustness tables and three plots. The run took 10.6 seconds excluding installation. No remote repository was accessed or changed. The student still needs to test the submitted checkout.
