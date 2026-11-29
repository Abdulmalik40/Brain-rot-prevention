WITH fan AS ( 
SELECT flag_id,owner  AS fan_owner,rollout,owner,ROW_NUMBER() OVER(ORDER BY rollout DESC,flag_id ASC ) AS flag
FROM feat_flags
WHERE enabled = True
),
opp AS ( 
SELECT flag_id,owner AS opponent_owner , owner,ROW_NUMBER() OVER(ORDER BY rollout ASC,flag_id ASC) AS flag
FROM feat_flags
WHERE enabled = false

)
SELECT fan_owner , opponent_owner 
FROM fan AS f 
JOIN opp AS o
USING(flag)
ORDER BY flag
