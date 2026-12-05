SELECT owner,
AVG(CASE WHEN created < DATE_TRUNC('year',CURRENT_DATE) THEN 1 ELSE 0 end) AS stale_ratio
FROM feat_flags
GROUP BY owner
ORDER BY owner
