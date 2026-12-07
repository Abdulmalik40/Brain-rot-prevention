users = users.alias("u")
event_data = event_data.alias("ed")

event = event_data.groupBy("user_id").agg(
  countDistinct("event_type").alias("event_type_count")
  )

users.select("user_id")
  .join(event,"user_id","left")
  .fillna(0,subset=["event_type_count"])
