# Legalized abortion and crime
ECON 5200 · Donohue and Levitt (2001), Table IV

## Reproduce Table IV

Use Python 3.12 with internet access. From the repository root on macOS or Linux, set up the environment once.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

Run the following single command in that environment.

```bash
python reproduce.py
```

**Expected runtime** was 27.0 seconds on macOS (Apple silicon) and 10.6 seconds on Linux x86_64. Both runs used Python 3.12.16 and included downloads, data checks, estimation and plot generation. Package installation is separate. Times vary with hardware and network speed.

### Clean checkout verification

I cloned GitHub commit `6b8f0d034b5c83ed37cd97ca1d9a791f7700ba41` into a new directory on macOS. I used a fresh Conda environment with Python 3.12.16, installed the pinned requirements and ran `python -m pip check`. It reported no broken requirements. Running `python reproduce.py` verified both downloads and reproduced all six Table IV coefficients and HC1 standard errors to four decimal places on 663 observations. The specification curve and regional exclusion baseline checks also passed.

The command downloads and checks the inputs, runs every standard Python cell in Replication.ipynb in file order and writes outputs/table_iv.csv. It ignores stored output, redirects the original URLs to verified local files in memory, prints displayed objects and uses a noninteractive plotting backend. The runner saves the three specification curves as PNG files. No Colab session or Drive mount is required. The runner does not support Colab magics or shell directives.

## Outputs

A successful run creates the following files in the ignored outputs directory.

| File | Contents |
|---|---|
| table_iv.csv | Six Table IV estimates, published values, standard errors and discrepancies |
| robustness_1.csv | State-clustered inference |
| robustness_2.csv and specification_summary.csv | Specification estimates and summary |
| curve_violent_crime.png, curve_property_crime.png and curve_murder.png | Ranked estimates with intervals and specification matrices |
| robustness_3.csv and unemployment_benchmark.csv | Sensitivity analysis |
| robustness_4.csv | Regional exclusions and full-sample checks |
| runtime.txt | Wall time in seconds |

The runner uses one BLAS thread where supported. Only trust output from a successful run. The checks compare every Table IV coefficient and standard error to the report at the displayed precision. The notebook also checks the three baseline models across the robustness exercises.

## Reported results

The target is the association between an increase of 100 effective abortions per 1,000 live births and log crime rates. The 1985–1997 sample covers 663 state-year observations. The original Table IV replication uses population weights, state and year fixed effects, a Prais–Winsten transformation and HC1 standard errors. The table below gives the report targets from the saved notebook. The runner checks all six coefficients and standard errors to four decimal places and exits with an error on disagreement.

| Crime category | Controls | Corrected coefficient | HC1 SE |
|---|---|---:|---:|
| Violent crime | No | −0.1369 | 0.0231 |
| Violent crime | Yes | −0.1286 | 0.0241 |
| Property crime | No | −0.0947 | 0.0178 |
| Property crime | Yes | −0.0909 | 0.0178 |
| Murder | No | −0.1080 | 0.0357 |
| Murder | Yes | −0.1206 | 0.0468 |

The fully controlled specifications are rows 2, 4 and 6. The paper's national attribution of up to half the crime decline is a separate extrapolation. The program reproduces the regression table and robustness exercises. It does not estimate the national attribution.

## Data and credit

The repository uses download_data.py because permission to redistribute both third-party datasets together has not been established. Raw files are excluded from Git. The downloader verifies SHA-256 checksums and stops on unexpected changes. Use is subject to the providers' terms.

- [Scott Cunningham's Mixtape repository](https://github.com/scunning1975/mixtape) provides abortion.dta for preliminary inspection.
- [Foote and Goetz, Federal Reserve Bank of Boston](https://www.bostonfed.org/publications/research-department-working-paper/2005/the-impact-of-legalized-abortion-on-crime-comment.aspx) provides the replication archive wp0515_fg_mar07.zip. The Table IV estimation input is fg_mar07/DLdata/dlabo.dta.
- [Donohue and Levitt (2001), The Impact of Legalized Abortion on Crime](https://doi.org/10.1162/00335530151144050), Quarterly Journal of Economics 116(2), 379–420.

See ai-appendix.md for AI use.
