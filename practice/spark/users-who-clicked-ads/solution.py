ad_impressions.filter(col("clicked") == 1).select(col("user_id")).distinct()
