SELECT
  Segment,
  COUNT(customer_id) AS num_customers,
  ROUND(AVG(Recency), 2) AS avg_recency,
  ROUND(AVG(Frequency), 2) AS avg_frequency,
  ROUND(AVG(Monetary), 2) AS avg_monetary
FROM customer_rfm
GROUP BY Segment
ORDER BY num_customers DESC;
