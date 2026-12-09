RATES = {
    "electricity": 4.32,  # UAH per kWh
    "water": 30.00,       # UAH per m³
    "gas": 7.96,          # UAH per m³
}

november = {
    "electricity": (10250, 10437),
    "water": (512, 519),
    "gas": (3301, 3342),
}

def calc_consumption(previous, current):
    if current < previous:
        raise ValueError(f"current reading {current} is less than previous")

    return current - previous


def monthly_bill(records: dict, rates):
    total = 0

    for service, data in records.items():
        prev, next = data

        try:
            used = calc_consumption(prev, next)
        except ValueError as e:
            print(e)
        else:
            cost = used * rates[service]
            total += cost

    return total


total = monthly_bill(november, RATES)
print(f"TOTAL: {total:.2f} UAH")













