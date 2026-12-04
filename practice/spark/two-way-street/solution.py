# The author in sender_id
# The user who answer in reply_to
# Empty messeage meaen no reply
# reply between 2 users as a conversation
# How many unique conversation
# how many unique users wrote at least one reply

chat_msgs = chat_msgs.dropna(subset=["sender_id","reply_to"])

chat_msgs.agg(
    countDistinct("sender_id").alias("conversation_count"),
    countDistinct("reply_to").alias("replying_users")
  )
