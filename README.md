# CRED Marketing & Lifecycle Retention Analytics

**Prepared by:** Adarsh Kumar  
**Portfolio:** Growth & Product Analytics  
**Project:** Project 8 — CRED Marketing & Lifecycle Retention Analytics

An end-to-end portfolio case study covering RFM segmentation, cohort retention, A/B experiment sizing, lifecycle CRM strategy, and incremental Contribution Margin 2 (CM2) modelling for a **synthetic population of 100,000 users**.

> **Data and interpretation note:** This is a synthetic portfolio simulation, not CRED internal data or a claim about CRED's actual performance. The headline outputs below are the figures supplied in the project brief. They should be treated as reported model outputs until the simulation script and input/output artefacts are committed and independently rerun.

## Executive summary

The model brief describes a segmented CRM lifecycle intervention intended to address post-onboarding inactivity and reward fatigue among credit-card bill-payment users.

| Metric | Reported value | Interpretation |
|---|---:|---|
| Simulated user base | 100,000 | Synthetic cohort; seed 42 |
| Incremental orders | +80,005 | Modelled incremental orders |
| Gross incremental CM2 | ₹60,00,375 | Before campaign spend |
| CRM, wallet and messaging cost | ₹15,76,500 | Modelled campaign cost |
| Net incremental CM2 | ₹44,23,875 | Gross CM2 less campaign cost |
| Net campaign ROI | 280.5% | Net incremental CM2 / campaign cost |

**Calculation check:** ₹60,00,375 − ₹15,76,500 = ₹44,23,875.  
Net ROI = (₹44,23,875 / ₹15,76,500) × 100 ≈ **280.5%**.

These figures are scenario outputs, not measured business results. Their validity depends on the assumptions and implementation in the pending simulation artefacts.

## 1. Business problem and analytical objective

The case study focuses on two lifecycle challenges:

- Users becoming inactive after onboarding or an initial bill payment.
- Reward fatigue, where repeated blanket cashback can increase costs without creating durable repeat behaviour.

The proposed approach uses RFM-based segmentation to vary the intervention by customer value and activity. The financial model then compares incremental contribution with CRM, wallet and messaging costs.

## 2. RFM segmentation and lifecycle strategy

Users are grouped using **Recency (R), Frequency (F), and Monetary bill value (M)**.

| Segment | Lifecycle interpretation | Proposed intervention |
|---|---|---|
| Champions | High R, high F, high M | Partner access, recognition and milestone streaks; avoid unnecessary cashback |
| Loyal / Potential Loyalists | High or mid R with rising F | Autopay nudges and multi-bill habit-building |
| At-Risk High-Value | Recency is declining, but historical monetary value is high | Time-bound bill-pay cashback, with a ₹75–₹150 cap, triggered at 35 days of inactivity |
| Hibernating / Churned | Low R and low F | Low-cost push/email reactivation; avoid heavy wallet subsidies |

The interventions are proposed strategies in the case study. Their actual effectiveness would need to be validated through controlled experiments.

## 3. A/B experimentation and sample sizing

The brief specifies a test of **60-day repeat bill-pay retention**.

| Design element | Brief specification |
|---|---|
| Primary metric | 60-day repeat bill-pay retention |
| Target sample | 17,500 users per arm |
| Statistical power | 80% |
| Significance level | α = 0.05 |
| Target detectable lift | +2.5 percentage points |
| Eligible users observed in each arm | Approximately 15,900 |
| Reported MDE at observed arm size | Approximately 2.62 percentage points |

**Guardrails**
- Redemption liability below 26.5% of gross CM2.
- P95 notification opt-out rate below 1.2%.

The sample-size and MDE values are transcribed from the project brief. The underlying baseline retention rate, test assumptions, allocation method and sizing calculation are not included in the repository yet; therefore, the sizing has not been independently reproduced here.

## 4. Repository structure and deliverables

The intended project package is:

| File | Purpose | Repository status |
|---|---|---|
| `README.md` | Project overview, methodology and interpretation | Published |
| `index.html` | Interactive executive dashboard with RFM, retention and ROI views | Published |
| `cred_marketing_analytics_dashboard.html` | Alternate dashboard filename | Not added; `index.html` is the GitHub Pages entry point |
| `cred_retention_simulation.py` | Reproducible synthetic simulation (seed 42, N=100,000) | Pending standalone file; a code excerpt is embedded in the dashboard |
| `cred_rfm_analytics.sql` | SQL for RFM scoring, cohort retention and attribution | Pending standalone file; a query excerpt is embedded in the dashboard |
| `create_cred_deck.gs` | Google Apps Script for an 8-slide executive deck | Pending source file |

## 5. Dashboard

The project brief describes an interactive dashboard containing:
- RFM segment distribution.
- Cohort retention curve.
- Incremental orders and CM2 summary.
- ROI / CM2 sensitivity simulator.

**Dashboard URL supplied in the brief:**  
[Open the interactive dashboard](https://adarshkumar9199.github.io/cred_marketing_analytics_dashboard/)

The dashboard source is committed as `index.html`. The supplied GitHub Pages URL still needs a browser-side deployment check before it can be guaranteed live.

## 6. Methodology and reproducibility

The stated simulation setup is:
- Population: 100,000 synthetic users.
- Random seed: 42.
- Analytical components: RFM segmentation, cohort retention, campaign lift, campaign costs and incremental CM2 / ROI.

To reproduce the synthetic user table, install `numpy` and `pandas`, then run `python cred_retention_simulation.py`. The script writes CSV and JSON outputs to an `outputs/` folder. The SQL file is a PostgreSQL reference and documents expected source tables. The Apps Script creates an editable 8-slide presentation when run from script.google.com. The headline A/B sample-size claim still requires its baseline retention and test assumptions to be supplied before it can be independently verified.

The Python script creates a reproducible synthetic cohort and reconciles aggregate scenario totals by design. Its generated user-level allocation is a modelling mechanism, not evidence that a real campaign would produce the same lift. The A/B sample-size calculation remains a stated design assumption rather than a verified statistical result.

## 7. Limitations

- All users and outcomes are synthetic; no CRED customer-level or internal company data is represented.
- The supplied brief does not include the simulation code, source dataset, assumptions file or raw outputs.
- Incremental orders, CM2 and ROI are modelled figures, not causal estimates from a live campaign.
- The A/B sizing cannot be fully audited without the baseline rate and calculation inputs.
- The proposed CRM interventions are hypotheses that require controlled testing and operational review.

## 8. Potential next steps

- Add and execute the Python simulation; reconcile its output with the summary table.
- Add SQL queries and document the expected tables and columns.
- Commit the dashboard and validate its charts against the simulation output.
- Publish the 8-slide deck and include a link in this README.
- Run sensitivity scenarios for cashback cost, repeat rate, incremental order volume and CM2 per order.

---

**Portfolio disclaimer:** This is an independently created, synthetic growth and product analytics case study for learning and portfolio demonstration. It is not affiliated with, endorsed by, or based on confidential information from CRED.


## Dashboard implementation notes

The committed dashboard uses Chart.js from jsDelivr and includes RFM segment CM2, a 60-day retention comparison, a campaign-cost sensitivity slider, and embedded Python/SQL code excerpts. The embedded snippets are illustrative excerpts, not yet a separately executable and validated analytics pipeline. In particular, the Python excerpt includes a calibrated-totals comment rather than code that independently reconciles those totals; the standalone simulation and SQL files remain necessary for full reproducibility.
