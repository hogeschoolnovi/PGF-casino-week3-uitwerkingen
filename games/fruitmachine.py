# Fruitmachine voor Casino de Gouden Driehoek


def ask_for_bet(balance):
    """
    Ask the player for a valid bet.
    :param balance:
    :return:
    """
    while True:
        bet = float(input("Hoeveel wil je inzetten? € "))
        if bet <= 0:
            print("De inzet moet groter zijn dan 0.\n")
            continue
        if bet > balance:
            print("Je hebt niet genoeg saldo voor deze inzet.\n")
            continue
        return bet


def determine_rolls(round_number):
    """
    Determine the three fruit machine rolls without lists or random.
    :param round_number:
    :return:
    """
    if round_number % 5 == 1:
        return "kers", "citroen", "ster"
    elif round_number % 5 == 2:
        return "kers", "kers", "kers"
    elif round_number % 5 == 3:
        return "ster", "ster", "citroen"
    elif round_number % 5 == 4:
        return "citroen", "kers", "ster"
    return "ster", "ster", "ster"


def determine_payout(roll1, roll2, roll3, bet):
    """
    Determine the payout for the three fruit machine rolls.
    :param roll1:
    :param roll2:
    :param roll3:
    :param bet:
    :return:
    """
    if roll1 == roll2 == roll3:
        return bet * 3
    if roll1 == roll2 or roll1 == roll3 or roll2 == roll3:
        return bet
    return 0.0


def play_fruitmachine(balance):
    """
    Play one or more rounds of the fruit machine.
    :param balance:
    :return:
    """
    round_number = 1
    while True:
        if balance <= 0:
            print("Je hebt geen saldo meer om mee te spelen.")
            return balance

        print("\nCasino de Gouden Driehoek - fruitmachine")
        print("-" * 35)
        print(f"Huidig saldo: € {balance:.2f}")

        action = input(
            "Druk op enter om te spelen of typ stop om terug te gaan: ",
        ).strip().lower()
        if action == "stop":
            return balance

        bet = ask_for_bet(balance)
        balance -= bet
        roll1, roll2, roll3 = determine_rolls(round_number)
        print(f"Rollen: {roll1} | {roll2} | {roll3}")

        payout = determine_payout(roll1, roll2, roll3, bet)

        if payout > 0:
            balance += payout
            if roll1 == roll2 == roll3:
                print(f"Drie dezelfde! Je wint € {payout:.2f}")
            else:
                print(f"Twee dezelfde! Je wint € {payout:.2f}")
        else:
            print(f"Geen match. Je verliest € {bet:.2f}")

        print(f"Nieuw saldo: € {balance:.2f}")
        round_number += 1
