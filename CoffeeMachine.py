MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0.0
}

QUARTER = 0.25
DIME = 0.10
NICKEL = 0.05
PENNY = 0.01



def add_money(money):
    add_quarters = int(input("How many quarters?: "))
    add_dimes = int(input("How many dimes?: "))
    add_nickels = int(input("How many nickels?: "))
    add_pennies = int(input("How many pennies?: "))
    resources['money'] += (add_quarters * QUARTER) + (add_dimes * DIME) + (add_nickels * NICKEL) + (add_pennies * PENNY)
    return resources

def cost():
    if choose == "espresso":
        return MENU['espresso']['cost']
    elif choose == "latte":
        return MENU['latte']['cost']
    elif choose == "cappuccino":
        return MENU['cappuccino']['cost']

def report():
    print(f"Water: {resources['water']}ml\nMilk: {resources['milk']}ml\nCoffee: {resources['coffee']}g\nMoney: ${resources['money']}")



while True:
    choose = input("What would you like (espresso/latte/cappuccino/report): ")
    if choose == "report":
        report()
    elif choose in ["espresso","latte","cappuccino"]:
        missing = [
            item for item, amount in MENU[choose]["ingredients"].items()
            if resources.get(item, 0) < amount
        ]

        if missing:
            print(f"Sorry, not enough: {', '.join(missing)}. Money refunded.")
            continue
        resource_cost = cost()
        print("Please insert coins.")
        add_money(resources['money'])
        if resources["money"] > resource_cost:
            for item, amount in MENU[choose]["ingredients"].items():
                resources[item] -= amount
            current_amount = resources['money']
            money_change = round(current_amount - resource_cost, 2)
            print(f"Here is your change: ${money_change}")
            resources['money'] = money_change
        elif resources["money"] < resource_cost:
            print("Sorry, that's not enough money. Money refunded.")
            resources['money'] = 0
        elif resources["coffee"] < resource_cost:
            print("Sorry not enough coffee. Money refunded.")
            resources['money'] = 0
        elif resources["water"] < resource_cost:
            print("Sorry not enough water! Money refunded.")
        elif resources["milk"] < resource_cost:
            print("Sorry not enough milk! Money refunded.")
    else:
        print("Please choose something that we've offered.")