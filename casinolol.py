import random


SUITS = ("♠", "♥", "♦", "♣")
RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")


def create_deck():
	deck = [(rank, suit) for suit in SUITS for rank in RANKS]
	random.shuffle(deck)
	return deck


def hand_value(hand):
	value = 0
	aces = 0
	for rank, _ in hand:
		if rank in ("J", "Q", "K"):
			value += 10
		elif rank == "A":
			value += 11
			aces += 1
		else:
			value += int(rank)

	while value > 21 and aces:
		value -= 10
		aces -= 1
	return value


def display_hand(hand):
	return " ".join(f"{rank}{suit}" for rank, suit in hand)


def play_round(score):
	deck = create_deck()
	player = [deck.pop(), deck.pop()]
	dealer = [deck.pop(), deck.pop()]

	print(f"\nYour hand: {display_hand(player)} ({hand_value(player)})")
	print(f"Dealer shows: {display_hand(dealer[:1])} (one card hidden)")

	player_blackjack = hand_value(player) == 21
	dealer_blackjack = hand_value(dealer) == 21

	if not player_blackjack:
		while hand_value(player) < 21:
			choice = input("Hit or stand? [h/s]: ").strip().lower()
			if choice in ("h", "hit"):
				player.append(deck.pop())
				print(f"Your hand: {display_hand(player)} ({hand_value(player)})")
			elif choice in ("s", "stand"):
				break
			else:
				print("Please enter h to hit or s to stand.")

	if hand_value(player) <= 21 and not player_blackjack:
		while hand_value(dealer) < 17:
			dealer.append(deck.pop())

	player_total = hand_value(player)
	dealer_total = hand_value(dealer)
	print(f"\nYour hand:   {display_hand(player)} ({player_total})")
	print(f"Dealer hand: {display_hand(dealer)} ({dealer_total})")

	if player_total > 21:
		print("Bust! Dealer wins.")
		score["losses"] += 1
	elif dealer_total > 21:
		print("Dealer busts! You win.")
		score["wins"] += 1
	elif player_blackjack and not dealer_blackjack:
		print("Blackjack! You win.")
		score["wins"] += 1
	elif dealer_blackjack and not player_blackjack:
		print("Dealer has blackjack. Dealer wins.")
		score["losses"] += 1
	elif player_total > dealer_total:
		print("You win!")
		score["wins"] += 1
	elif player_total < dealer_total:
		print("Dealer wins.")
		score["losses"] += 1
	else:
		print("Push (tie).")
		score["pushes"] += 1


def main():
	score = {"wins": 0, "losses": 0, "pushes": 0}
	print("Welcome to Blackjack!")
	while True:
		play_round(score)
		print(
			f"Score: {score['wins']} wins, {score['losses']} losses, "
			f"{score['pushes']} pushes"
		)
		if input("Play another round? [y/n]: ").strip().lower() not in ("y", "yes"):
			print("Thanks for playing!")
			break


if __name__ == "__main__":
	main()


# import secrets
# import time


# ROULETTE_RED = {
#     "1", "3", "5", "7", "9", "12", "14", "16", "18",
#     "19", "21", "23", "25", "27", "30", "32", "34", "36",
# }
# ROULETTE_POCKETS = ("0", "00", *(str(number) for number in range(1, 37)))


# def roulette_color(pocket):
# 	if pocket in ("0", "00"):
# 		return "green"
# 	return "red" if pocket in ROULETTE_RED else "black"


# def play_roulette():
# 	# Exponential sampling has no configured upper limit; most starts are modest.
# 	cash = 5 + int(secrets.SystemRandom().expovariate(1 / 1000))
# 	print("Welcome to Roulette!")
# 	print(f"Your random starting cash: ${cash:,}")
# 	print("Bet on 0–36, 00, red, black, green 0, or green 00.")
# 	print("Winning payouts include your bet: 2x for red/black, 36x for a number.")

# 	while cash > 0:
# 		print(f"\nCash: ${cash:,}")
# 		bet_choice = input("Choose your bet (or Q to quit): ").strip().lower()
# 		if bet_choice in ("q", "quit"):
# 			print(f"You leave with ${cash:,}.")
# 			return

# 		if bet_choice in ("red", "black"):
# 			bet_type, selection = "color", bet_choice
# 		elif bet_choice in ("green 0", "green0"):
# 			bet_type, selection = "number", "0"
# 		elif bet_choice in ("green 00", "green00"):
# 			bet_type, selection = "number", "00"
# 		elif bet_choice in ROULETTE_POCKETS:
# 			bet_type, selection = "number", bet_choice
# 		else:
# 			print("Choose a pocket (0–36 or 00), red, black, green 0, or green 00.")
# 			continue

# 		try:
# 			wager = int(input(f"Wager ($1–${cash:,}): ").strip())
# 		except ValueError:
# 			print("Enter a whole-dollar wager.")
# 			continue
# 		if not 1 <= wager <= cash:
# 			print(f"Your wager must be between $1 and ${cash:,}.")
# 			continue

# 		result = secrets.choice(ROULETTE_POCKETS)
# 		result_color = roulette_color(result)
# 		for frame in range(12):
# 			rolling = secrets.choice(ROULETTE_POCKETS)
# 			print(f"\rSpinning: {rolling} ({roulette_color(rolling)})   ", end="", flush=True)
# 			time.sleep(0.06 + frame * 0.008)
# 		print(f"\rResult: {result} ({result_color})                 ")

# 		cash -= wager
# 		won = selection == result_color if bet_type == "color" else selection == result
# 		if won:
# 			payout = wager * (2 if bet_type == "color" else 36)
# 			cash += payout
# 			print(f"You win ${payout:,}!")
# 		else:
# 			print("No win — you lost your wager.")

# 	if cash == 0:
# 		print("You're out of cash!")


# if __name__ == "__main__":
# 	play_roulette()


# import secrets


# SLOT_SYMBOLS = ("🍒", "🍋", "🍇", "🔔", "⭐", "7️⃣")


# def spin_slots():
# 	"""Return three independently and uniformly chosen slot symbols."""
# 	return tuple(secrets.choice(SLOT_SYMBOLS) for _ in range(3))


# def payout_multiplier(reels):
# 	if reels[0] == reels[1] == reels[2]:
# 		return 10 if reels[0] == "7️⃣" else 5
# 	if len(set(reels)) == 2:
# 		return 2
# 	return 0


# def play_game():
# 	cash = secrets.randbelow(181) + 20
# 	print("Welcome to the Random Slot Machine!")
# 	print(f"Your randomly assigned starting cash: ${cash}")

# 	while cash > 0:
# 		print(f"\nCash: ${cash}")
# 		answer = input(f"Choose a bet from $1 to ${cash}, or Q to quit: ").strip().lower()
# 		if answer in ("q", "quit"):
# 			print(f"You leave with ${cash}.")
# 			return
# 		try:
# 			bet = int(answer)
# 		except ValueError:
# 			print("Enter a whole-number bet or Q to quit.")
# 			continue
# 		if not 1 <= bet <= cash:
# 			print(f"Your bet must be between $1 and ${cash}.")
# 			continue

# 		# The reels are generated the same way for every bet size.
# 		reels = spin_slots()
# 		multiplier = payout_multiplier(reels)
# 		cash -= bet
# 		winnings = bet * multiplier
# 		cash += winnings
# 		print(" | ".join(reels))
# 		if multiplier:
# 			print(f"You won ${winnings} ({multiplier}x bet)!")
# 		else:
# 			print("No match — you lost your bet.")

# 	if cash == 0:
# 		print("You're bankrupt!")


# def main():
# 	while True:
# 		play_game()
# 		if input("Start a new game? [y/n]: ").strip().lower() not in ("y", "yes"):
# 			print("Thanks for playing!")
# 			break


# if __name__ == "__main__":
# 	main()

