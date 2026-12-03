# CRED Marketing & Lifecycle Retention Analytics

**Prepared by:** Adarsh Kumar  
**Portfolio area:** Growth & Product Analytics  
**Project type:** End-to-end synthetic analytics case study

An end-to-end portfolio project covering RFM segmentation, 60-day retention scenarios, lifecycle CRM strategy, experiment design, and contribution-margin economics for a **synthetic population of 100,000 users**.

> **Data integrity:** This is an independently created portfolio simulation. It does not use CRED customer data, internal metrics, or confidential information. The financial and retention figures are illustrative scenario inputs/outputs, not measured business impact or causal lift.

## Project deliverables

| File | What it contains |
|---|---|
| [Interactive dashboard](./index.html) | Executive KPIs, illustrative segment allocation, 60-day retention scenario, campaign-cost sensitivity simulator, and project caveats |
| [Python simulation](./cred_retention_simulation.py) | Reproducible synthetic users, RFM scoring/segment assignment, randomized scenario-arm assignment, order and campaign-cost allocation, CSV/JSON outputs |
| [PostgreSQL reference queries](./cred_rfm_analytics.sql) | 60-day RFM features, cohort retention, segment economics, and experiment-arm retention query templates |
| [Google Apps Script deck generator](./create_cred_deck.gs) | Creates an editable 8-slide Google Slides summary |

## Executive scenario

| Metric | Scenario value |
|---|---:|
| Synthetic user population | 100,000 |
| Incremental orders allocated by the model | 80,005 |
| Gross incremental CM2 | ₹60,00,375 |
| Campaign cost | ₹15,76,500 |
| Net incremental CM2 | ₹44,23,875 |
| Net campaign ROI | 280.5% |

**Calculation:** Net CM2 = ₹60,00,375 − ₹15,76,500 = ₹44,23,875. Net ROI = net CM2 ÷ campaign cost × 100 ≈ 280.5%.

These are calibrated scenario totals. The simulation allocates an assumed number of incremental order events to the treatment arm and allocates a scenario budget across treated users. This is not a causal experiment and must not be presented as CRED's actual performance.

## Methodology

### 1. Synthetic user generation and RFM

The Python script creates a seeded user population with:
- Recency in days since the last simulated bill payment.
- Frequency of bill payments in the 60-day observation window.
- Average bill value as the monetary feature.
- Quintile-based R, F, and M scores.
- RFM segment labels derived from those scores using documented priority rules.

The segment labels are model-generated classifications. The resulting segment populations are determined by the generated data and scoring rules; they are not forced to match fixed percentage targets.

### 2. Retention scenario

The dashboard shows a supplied illustrative control/treatment retention curve at D0, D15, D30, D45 and D60. It is a scenario comparison, not a retention curve calculated from the generated user-level order events in the Python script.

### 3. Campaign economics

The model allocates a target number of incremental order events among treatment users, values each at an assumed ₹75 CM2, and distributes the campaign budget across treated users using segment cost weights. These are modelling assumptions used to demonstrate unit economics.

### 4. SQL analysis

The SQL file contains PostgreSQL query templates. It documents expected table structures and requires an authorized dataset with the referenced columns. The SQL is not executed against CRED systems and no source database is included.

## Run the Python simulation

Requirements: Python 3.10+ and NumPy and pandas.

Command:
**python -m pip install -r requirements.txt**

Then run:
**python cred_retention_simulation.py**

Optional arguments:
**python cred_retention_simulation.py --users 100000 --seed 42 --out outputs**

The script writes:
- outputs/synthetic_users.csv
- outputs/retention_curve.csv
- outputs/summary.json

The seed makes the generated data and scenario allocation reproducible for the same Python/library behaviour. Re-running the script is the appropriate way to verify the reported totals.

## Dashboard interactions

- Inspect the RFM lifecycle playbook.
- Compare the illustrative 60-day retention curves.
- Move the campaign-cost slider to see the effect on spend, net CM2, and net ROI.
- Review the project code and methodology links.

The segment contribution chart is explicitly an illustrative allocation and is not a segment-level output from the Python simulation. The retention chart is also a supplied scenario input rather than a user-level simulation result.

## Experiment design: what remains unverified

The project brief describes a 60-day repeat bill-pay retention test with a target of 17,500 users per arm, 80% power, α = 0.05, and a +2.5 percentage-point target MDE. The baseline retention rate and full calculation inputs are not included, so the sample-size claim has **not** been independently reproduced. Treat it as a proposed design assumption, not a validated statistical result.

Suggested guardrails include reward liability as a share of gross CM2, notification opt-out rate, complaint rate, and incremental repeat bill-pay rate. Thresholds should be set using actual business constraints before a real test.

## Limitations

- All user records and outcomes are synthetic.
- Scenario totals are calibrated assumptions, not measured CRED results.
- The model does not establish causal campaign lift.
- The dashboard's segment allocation and retention curve are illustrative and are not generated from the same user-level events.
- SQL templates require a compatible PostgreSQL schema and authorized source data.
- A/B sample sizing requires baseline and design assumptions before it can be validated.
- The Apps Script creates a Google Slides deck when run by the user in Google Apps Script; no live Google Slides URL is embedded.

## Suggested interview explanation

"I built a synthetic lifecycle analytics case study for a bill-payment product. I generated 100,000 users, created RFM scores and segments, modelled a treatment-arm campaign scenario, and calculated contribution margin after campaign costs. I also wrote PostgreSQL templates for RFM, cohort retention and experiment reporting. The key limitation is that the uplift and retention curves are illustrative assumptions, not results from a live experiment."

## Disclaimer

Independent educational portfolio project by Adarsh Kumar. Not affiliated with, endorsed by, or based on confidential information from CRED.
