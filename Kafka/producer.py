from confluent_kafka import Producer

p = Producer({"bootstrap.servers": "localhost:9092"})

def on_delivery(err, msg):
    if err:
        print("FAILED:", err)
    else:
        print(f"key={msg.key().decode()} -> partition={msg.partition()} offset={msg.offset()}")

users = ["user-1", "user-2", "user-3"]

for seq in range(1, 5):          # 4 events per user
    for user in users:
        p.produce("orders", key=user, value=f"{user} event #{seq}", callback=on_delivery)

p.flush()