QUERY_TASK_2 = """
WITH snap AS (
  SELECT
    accountNumber,
    ISNULL(loanDebtBalance, 0) AS loanDebtBalance,
    ISNULL(CreditAmount, 0)    AS CreditAmount,
    ISNULL(pastDueLoan, 0)     AS pastDueLoan,
    CASE
      WHEN ISNULL(dpdLoan,0) >= ISNULL(dpdPercent,0)
           THEN ISNULL(dpdLoan,0)
      ELSE ISNULL(dpdPercent,0)
    END AS dpd
  FROM dbo.Test_study
),
bucketed AS (
  SELECT
    CASE
      WHEN dpd = 0 THEN N'Без просрочки'
      WHEN dpd BETWEEN 1 AND 30 THEN N'1–30'
      WHEN dpd BETWEEN 31 AND 90 THEN N'31–90'
      WHEN dpd BETWEEN 91 AND 180 THEN N'91–180'
      WHEN dpd BETWEEN 181 AND 360 THEN N'181–360'
      ELSE N'360+'
    END AS dpd_bucket,
    loanDebtBalance,
    CreditAmount,
    pastDueLoan
  FROM snap
)
SELECT
  dpd_bucket,
  SUM(loanDebtBalance) AS loanDebtBalance_sum,
  SUM(CreditAmount)    AS creditAmount_sum,
  SUM(pastDueLoan)     AS pastDueLoan_sum
FROM bucketed
GROUP BY dpd_bucket
ORDER BY
  CASE dpd_bucket
    WHEN N'Без просрочки' THEN 0
    WHEN N'1–30' THEN 1
    WHEN N'31–90' THEN 2
    WHEN N'91–180' THEN 3
    WHEN N'181–360' THEN 4
    ELSE 5
  END;
"""
QUERY_TASK_4 = """
WITH active AS (
  SELECT DISTINCT clientId, accountNumber
  FROM dbo.Test_study
  WHERE ISNULL(loanDebtBalance,0) > 0 OR ISNULL(pastDueLoan,0) > 0
),
cnt AS (
  SELECT clientId, COUNT(*) AS active_cnt
  FROM active
  GROUP BY clientId
)
SELECT COUNT(*) AS clients_with_3plus_active
FROM cnt
WHERE active_cnt >= 3;
"""
QUERY_TASK_5 = """
WITH snap AS (
  SELECT
    clientId,
    office,
    accountNumber,
    CASE WHEN (ISNULL(loanDebtBalance,0) > 0 OR ISNULL(pastDueLoan,0) > 0) THEN 1 ELSE 0 END AS is_active,
    CASE WHEN (ISNULL(dpdLoan,0) > 0 OR ISNULL(dpdPercent,0) > 0) THEN 1 ELSE 0 END AS is_overdue
  FROM dbo.Test_study
),
office_group AS (
  SELECT
    clientId,
    office,
    SUM(is_active) AS active_cnt,
    MAX(is_overdue) AS has_overdue
  FROM snap
  WHERE is_active = 1
  GROUP BY clientId, office
)
SELECT COUNT(DISTINCT clientId) AS clients_cnt
FROM office_group
WHERE active_cnt >= 3
  AND has_overdue = 1;
"""
