# import pika

# conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
# ch = conn.channel()
# ch.queue_declare(queue="hello", durable=True)
# ch.basic_publish(
#     exchange="",
#     routing_key="hello",
#     body="Hello RabbitMQ!",
#     properties=pika.BasicProperties(delivery_mode=pika.DeliveryMode.Persistent),
# )
# print("sent")
# conn.close()
import pika, sys

msg = " ".join(sys.argv[1:]) or "task..."
conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
ch = conn.channel()
ch.queue_declare(queue="tasks", durable=True)
ch.basic_publish(
    exchange="",
    routing_key="tasks",      # <-- must be "tasks", not "hello"
    body=msg,
    properties=pika.BasicProperties(delivery_mode=pika.DeliveryMode.Persistent),
)
print("sent:", msg)
conn.close()