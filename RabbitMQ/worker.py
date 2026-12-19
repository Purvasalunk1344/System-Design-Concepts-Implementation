import pika, time

conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
ch = conn.channel()
ch.queue_declare(queue="tasks", durable=True)      # queue survives broker restart
ch.basic_qos(prefetch_count=1)                     # fair dispatch

def work(ch, method, props, body):
    seconds = body.count(b".")
    print("working on:", body.decode())
    time.sleep(seconds)
    ch.basic_ack(delivery_tag=method.delivery_tag) # manual ack
    print("done")

ch.basic_consume(queue="tasks", on_message_callback=work)  # auto_ack is False
ch.start_consuming()