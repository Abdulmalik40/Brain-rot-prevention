SELECT
    email,
    COUNT(DISTINCT user_id)  AS account_count,
    MIN(signup_date)         AS first_signup,
    MAX(signup_date)         AS last_signup
FROM users
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(DISTINCT user_id) > 1
ORDER BY account_count DESC, email;
