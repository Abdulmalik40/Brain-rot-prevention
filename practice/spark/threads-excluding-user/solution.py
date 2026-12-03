chat_msgs.dropna().agg(
  countDistinct(col("sender_id")).alias("conversation_count")
  )
