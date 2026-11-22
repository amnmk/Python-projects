import random
import time


class Player:

  def __init__(self, name, is_human=False):
    self.name = name
    self.is_human = is_human
    self.hand = []
    self.alive = True
    # Revolver: 6 chambers, 1 bullet (random chamber 0-5)
    self.chambers = [False] * 6
    self.chambers[random.randint(0, 5)] = True
    self.trigger_pulls = 0

  def pull_trigger(self):
    print(f"\n🔫 {self.name} puts the revolver to their head...")
    time.sleep(1.5)
    fired = self.chambers[self.trigger_pulls]
    self.trigger_pulls += 1

    if fired:
      print(f"💥 BANG! {self.name} has been eliminated!")
      self.alive = False
    else:
      print(
          f"*Click*... {self.name} survived! ({6 - self.trigger_pulls} chambers"
          " left)"
      )
    time.sleep(1.5)


def create_deck():
  # Standard Liar's Deck: 6 Kings, 6 Queens, 6 Aces, 2 Jokers
  return ["King"] * 6 + ["Queen"] * 6 + ["Ace"] * 6 + ["Joker"] * 2


def get_alive_players(players):
  return [p for p in players if p.alive]


def get_active_players(players):
  # Players who are alive AND still have cards in their hand
  return [p for p in players if p.alive and len(p.hand) > 0]


def play_liars_deck():
  print("=" * 45)
  print("🃏 WELCOME TO LIAR'S DECK (TEXT EDITION) 🃏")
  print("=" * 45)

  players = [
      Player("You", is_human=True),
      Player("Vex"),
      Player("Crow"),
      Player("Fox"),
  ]

  round_num = 1

  while len(get_alive_players(players)) > 1:
    print(f"\n{'=' * 15} ROUND {round_num} {'=' * 15}")
    deck = create_deck()
    random.shuffle(deck)
    table_card = random.choice(["King", "Queen", "Ace"])
    print(
        f"🔥 TABLE CARD: [{table_card.upper()}] (Jokers count as"
        f" {table_card}s!)"
    )

    # Deal 5 cards to each living player
    for p in get_alive_players(players):
      p.hand = [deck.pop() for _ in range(5)]

    # Pick random starting player among alive players
    turn_idx = players.index(random.choice(get_alive_players(players)))
    last_play = None  # Tuple: (player, played_cards_list)
    round_over = False

    while not round_over:
      current_player = players[turn_idx]

      # Skip dead players or players with empty hands
      if not current_player.alive or len(current_player.hand) == 0:
        turn_idx = (turn_idx + 1) % len(players)
        continue

      active_players = get_active_players(players)

      # If everyone else ran out of cards, the last person with cards MUST call Liar
      must_call_liar = len(active_players) == 1 and last_play is not None

      print(
          f"\n--- {current_player.name}'s Turn ({len(current_player.hand)}"
          " cards left) ---"
      )
      time.sleep(1)

      # ---------------- HUMAN TURN ----------------
      if current_player.is_human:
        print(f"Your Hand: {current_player.hand}")

        if must_call_liar:
          print("Everyone else is out of cards! You are forced to call LIAR!")
          action = "L"
        elif last_play is None:
          action = "P"
        else:
          while True:
            action = (
                input(
                    f"Call [L]iar on {last_play[0].name} (claimed"
                    f" {len(last_play[1])}x {table_card}) or [P]lay cards?"
                    " (L/P): "
                )
                .strip()
                .upper()
            )
            if action in ["L", "P"]:
              break

        if action == "L":
          print(f"\n🚨 YOU CALLED {last_play[0].name.upper()} A LIAR! 🚨")
          resolve_liar_call(current_player, last_play, table_card)
          round_over = True
        else:
          while True:
            try:
              raw = input(
                  "Enter indices of 1-3 cards to play separated by spaces (e.g."
                  f" '0 2' for 0 to {len(current_player.hand)-1}): "
              )
              indices = [int(x) for x in raw.split()]
              if (
                  1 <= len(indices) <= 3
                  and len(set(indices)) == len(indices)
                  and all(0 <= i < len(current_player.hand) for i in indices)
              ):
                break
              print("Invalid selection. Pick 1 to 3 unique valid positions.")
            except ValueError:
              print("Please enter numbers only.")

          played_cards = [
              current_player.hand[i] for i in sorted(indices, reverse=True)
          ]
          for i in sorted(indices, reverse=True):
            current_player.hand.pop(i)

          last_play = (current_player, played_cards)
          print(
              f"You placed {len(played_cards)} card(s) face down, claiming"
              f" {len(played_cards)}x {table_card}."
          )

      # ---------------- BOT TURN ----------------
      else:
        # Bot decision: call liar if forced, or ~35% chance if someone just played
        call_liar = False
        if must_call_liar:
          call_liar = True
        elif last_play is not None:
          # Higher chance to call liar if previous player played 3 cards
          chance = 0.25 + (0.15 * len(last_play[1]))
          if random.random() < chance:
            call_liar = True

        if call_liar:
          print(
              f"\n🚨 {current_player.name.upper()} CALLS"
              f" {last_play[0].name.upper()} A LIAR! 🚨"
          )
          resolve_liar_call(current_player, last_play, table_card)
          round_over = True
        else:
          # Bot plays 1 to 3 cards (prioritizing matching cards if it has them)
          num_to_play = min(len(current_player.hand), random.choice([1, 1, 2]))
          matching = [
              c for c in current_player.hand if c in (table_card, "Joker")
          ]
          non_matching = [
              c for c in current_player.hand if c not in (table_card, "Joker")
          ]

          # 60% chance to tell the truth if possible, otherwise bluff
          if len(matching) >= num_to_play and random.random() < 0.6:
            played_cards = matching[:num_to_play]
          else:
            pool = non_matching + matching
            played_cards = pool[:num_to_play]

          for c in played_cards:
            current_player.hand.remove(c)

          last_play = (current_player, played_cards)
          print(
              f"{current_player.name} plays {len(played_cards)} card(s) face"
              f" down, claiming {len(played_cards)}x {table_card}."
          )

      turn_idx = (turn_idx + 1) % len(players)

    round_num += 1

  winner = get_alive_players(players)[0]
  print(f"\n🏆 GAME OVER! {winner.name.upper()} IS THE LAST ONE STANDING! 🏆")


def resolve_liar_call(accuser, last_play, table_card):
  accused, cards = last_play
  time.sleep(1)
  print(f"Revealing {accused.name}'s cards: {cards}")
  time.sleep(1)

  # Truth if every card matches the table_card or is a Joker
  is_truth = all(card in (table_card, "Joker") for card in cards)

  if is_truth:
    print(f"✅ {accused.name} was telling the TRUTH!")
    accuser.pull_trigger()
  else:
    print(f"❌ {accused.name} was LYING!")
    accused.pull_trigger()


if __name__ == "__main__":
  play_liars_deck()

# Some additional notes:
  # - The game continues until only one player remains alive.
  # - The "high" functionality may not work sometimes.

# Code is my by @amnmk on GitHub. You can find the original code and more projects at https://github.com/amnmk/Python-Projetcs.