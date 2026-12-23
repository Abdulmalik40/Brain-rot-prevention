# exploraity
#cost_allocs.select(col("team_name")).distinct()
# Need to make it lower or upper

cost_filtered = cost_allocs.withColumn("team_name" ,lower(col("team_name")))
cost_filtered= cost_filtered.alias("cf")
cloud_costs = cloud_costs.alias("cc")
joined = cost_filtered.join(cloud_costs,on= col("cf.svc_name") == col("cc.svc_name"),how="inner").select(col("cc.svc_name").alias("svc_name"),col("cf.amount").alias("cf-amount"),col("cf.team_name").alias("cf-team_name"))

joined.groupBy("svc_name").agg(
   (sum("cf-amount") / countDistinct("cf-team_name")).alias("budget_per_head")
  ).select("svc_name",round(col("budget_per_head")))


# The cloud costs for each servce , service with not billing is left off
#joined.groupBy("svc_name").agg(
   # sum("cc-amount").alias("budget_per_head")
  #).select("svc_name",round(col("budget_per_head"),0)).alias("budget_per_head")
