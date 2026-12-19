import pika

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
ch = conn.channel()
ch.queue_declare(queue="hello" , durable=True)
ch.basic_publish(exchange="", routing_key="hello", body="Hello RabbitMQ!")
print("sent")
conn.close()