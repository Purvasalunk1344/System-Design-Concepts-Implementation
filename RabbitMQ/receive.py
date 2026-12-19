import pika

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
ch = conn.channel()
ch.queue_declare(queue="hello" , durable=True)

def on_message(ch, method, props, body):
    print("received:", body.decode())

ch.basic_consume(queue="hello", on_message_callback=on_message, auto_ack=True)
print("waiting...")
ch.start_consuming()