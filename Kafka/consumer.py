from confluent_kafka import Consumer

c = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "orders-group",
    "auto.offset.reset": "earliest",
})
c.subscribe(["orders"])
print("waiting...")

try:
    while True:
        msg = c.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print("error:", msg.error())
            continue
        print(f"key={msg.key().decode()} partition={msg.partition()} offset={msg.offset()} value='{msg.value().decode()}'")
except KeyboardInterrupt:
    pass
finally:
    c.close()