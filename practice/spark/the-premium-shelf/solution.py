P_product = (
  transactions
  .groupBy("product_id")
  .agg(
    F.sum("total_amount").alias("total_dollars"),
    F.sum("quantity").alias("total_units"),
  )
  .where(F.col("total_units") > 0)                    
  .withColumn("avg_unit_price", F.col("total_dollars") / F.col("total_units"))
  .where(F.col("avg_unit_price") >= 100)               
)

foo = (
  P_product
  .join(
    F.broadcast(products.select("product_id", "product_name")),
    on="product_id",
    how="inner",
  )
.select(
  "product_id",
  F.lower(F.col("product_name")).alias("product_name"),
  "avg_unit_price",
).orderBy("product_id")                               
)
