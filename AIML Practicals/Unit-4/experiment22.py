# Weather prediction using probabilistic reasoning

data = [
    ("High", "Hot", "Rain"),
    ("High", "Mild", "Rain"),
    ("High", "Cool", "Rain"),
    ("Normal", "Cool", "Sun"),
    ("Normal", "Mild", "Sun"),
    ("Low", "Hot", "Sun"),
    ("High", "Hot", "Sun"),
    ("Normal", "Hot", "Sun"),
    ("Low", "Cool", "Rain"),
    ("High", "Mild", "Sun")
]

def count(condition):
    return sum(1 for record in data if condition(record))

def predict(humidity, temperature):
    scores = {}

    for weather in ("Rain", "Sun"):
        total = count(lambda r: r[2] == weather)

        p_weather = total / len(data)

        p_humidity = count(
            lambda r: r[2] == weather and r[0] == humidity
        ) / total

        p_temperature = count(
            lambda r: r[2] == weather and r[1] == temperature
        ) / total

        scores[weather] = p_weather * p_humidity * p_temperature

    total_score = sum(scores.values())

    return {
        w: round(v / total_score, 3)
        for w, v in scores.items()
    }

print("Observed: humidity = High, temperature = Hot")

probs = predict("High", "Hot")

for w, p in probs.items():
    print(f"P({w} | High humidity, Hot) = {p}")

print("Predicted weather:", max(probs, key=probs.get))
