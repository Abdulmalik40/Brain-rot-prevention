ad_impressions = ad_impressions.alias("ad")
search_queries = search_queries.alias("sq")

campaign_audience = ad_impressions.select("user_id", "ad_campaign").distinct()

joined_df = campaign_audience.join(search_queries, on="user_id", how="inner")

joined_df
  .groupBy("ad_campaign", "clicked_result")
  .agg(count("*").alias("event_count"))
  .orderBy("ad_campaign", col("clicked_result").asc_nulls_first())
