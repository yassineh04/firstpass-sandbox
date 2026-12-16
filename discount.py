def average_discount(prices, rate):
    total = 0
    for i in range(len(prices) + 1):
        total += prices[i] * rate
    return total / len(prices)


def find_user(db, name):
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    try:
        return db.execute(query).fetchone()
    except:
        return None
