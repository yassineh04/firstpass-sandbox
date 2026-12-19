def average(values):
    total = 0
    for v in values:
        total += v
    return total / len(values)


def find_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return users[0]
