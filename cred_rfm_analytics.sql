-- CRED Lifecycle Retention Analytics — PostgreSQL reference queries
-- Synthetic portfolio schema. Replace table names/columns only when using
-- an authorized dataset. No CRED internal data is included in this project.

-- Expected source tables:
-- bill_payments(user_id, txn_id, txn_date, bill_amount_inr, cm2_margin_inr, status)
-- crm_experiment_exposure(user_id, experiment_arm, exposure_date,
--                         reward_and_msg_cost_inr)

-- 1) User-level 60-day RFM features as of a fixed analysis date.
WITH params AS (
    SELECT DATE '2026-12-01' AS as_of_date
),
user_txns AS (
    SELECT
        p.user_id,
        (SELECT as_of_date FROM params) - MAX(p.txn_date)::date AS recency_days,
        COUNT(DISTINCT p.txn_id) AS frequency_60d,
        SUM(p.bill_amount_inr) AS monetary_60d_inr,
        SUM(p.cm2_margin_inr) AS observed_cm2_inr
    FROM bill_payments p
    CROSS JOIN params x
    WHERE p.txn_date >= x.as_of_date - INTERVAL '60 days'
      AND p.txn_date <  x.as_of_date + INTERVAL '1 day'
      AND p.status = 'SUCCESS'
    GROUP BY p.user_id
),
rfm_scores AS (
    SELECT *,
        NTILE(5) OVER (ORDER BY recency_days ASC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency_60d ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary_60d_inr ASC) AS m_score
    FROM user_txns
),
rfm_segments AS (
    SELECT *,
        CASE
            WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
            WHEN r_score >= 3 AND f_score >= 3 THEN 'Loyalists'
            WHEN r_score >= 4 AND f_score <= 2 THEN 'Potential Loyalists'
            WHEN r_score <= 2 AND m_score >= 4 THEN 'At-Risk High Value'
            ELSE 'Hibernating'
        END AS rfm_segment
    FROM rfm_scores
)
SELECT rfm_segment, COUNT(*) AS users,
       AVG(recency_days) AS avg_recency_days,
       AVG(frequency_60d) AS avg_frequency_60d,
       AVG(monetary_60d_inr) AS avg_monetary_60d_inr
FROM rfm_segments
GROUP BY rfm_segment
ORDER BY users DESC;

-- 2) Cohort retention by first successful bill-pay month.
WITH first_payment AS (
    SELECT user_id, DATE_TRUNC('month', MIN(txn_date))::date AS cohort_month
    FROM bill_payments
    WHERE status = 'SUCCESS'
    GROUP BY user_id
),
activity AS (
    SELECT DISTINCT user_id, DATE_TRUNC('month', txn_date)::date AS activity_month
    FROM bill_payments
    WHERE status = 'SUCCESS'
),
cohort_activity AS (
    SELECT f.cohort_month, a.activity_month,
           (
             EXTRACT(YEAR FROM AGE(a.activity_month, f.cohort_month)) * 12
             + EXTRACT(MONTH FROM AGE(a.activity_month, f.cohort_month))
           )::int AS month_number,
           COUNT(DISTINCT f.user_id) AS active_users
    FROM first_payment f
    JOIN activity a ON a.user_id = f.user_id
    GROUP BY f.cohort_month, a.activity_month
),
cohort_size AS (
    SELECT cohort_month, COUNT(DISTINCT user_id) AS cohort_users
    FROM first_payment
    GROUP BY cohort_month
)
SELECT ca.cohort_month, ca.month_number, cs.cohort_users,
       ca.active_users,
       ROUND(100.0 * ca.active_users / NULLIF(cs.cohort_users, 0), 2)
           AS retention_pct
FROM cohort_activity ca
JOIN cohort_size cs USING (cohort_month)
ORDER BY ca.cohort_month, ca.month_number;

-- 3) Campaign economics by segment and randomized experiment arm.
WITH economics AS (
    SELECT
        s.rfm_segment,
        e.experiment_arm,
        COUNT(DISTINCT e.user_id) AS exposed_users,
        SUM(COALESCE(e.incremental_orders, 0)) AS incremental_orders,
        SUM(COALESCE(e.incremental_orders, 0) * 75.0) AS gross_incremental_cm2_inr,
        SUM(COALESCE(e.reward_and_msg_cost_inr, 0)) AS campaign_cost_inr
    FROM analytics_user_segments s
    JOIN crm_experiment_exposure e ON e.user_id = s.user_id
    GROUP BY s.rfm_segment, e.experiment_arm
)
SELECT *,
       gross_incremental_cm2_inr - campaign_cost_inr AS net_incremental_cm2_inr,
       ROUND(
         100.0 * (gross_incremental_cm2_inr - campaign_cost_inr)
         / NULLIF(campaign_cost_inr, 0), 1
       ) AS net_roi_pct
FROM economics
ORDER BY rfm_segment, experiment_arm;

-- 4) Experiment arm retention and absolute percentage-point difference.
SELECT
    experiment_arm,
    COUNT(DISTINCT user_id) AS assigned_users,
    COUNT(DISTINCT user_id) FILTER (WHERE repeated_bill_pay_within_60d)
        AS repeat_users,
    ROUND(
      100.0 * COUNT(DISTINCT user_id) FILTER (WHERE repeated_bill_pay_within_60d)
      / NULLIF(COUNT(DISTINCT user_id), 0), 2
    ) AS repeat_retention_pct
FROM experiment_user_outcomes
GROUP BY experiment_arm
ORDER BY experiment_arm;
