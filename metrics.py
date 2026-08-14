import random

def get_metrics():

    return {
        "latency": random.randint(20,300),
        "load": random.randint(100,5000),
        "trust": round(random.uniform(0.3,1.0),2),
        "fault": round(random.uniform(0.0,0.5),2),
        "cpu": random.randint(20,90)
    }