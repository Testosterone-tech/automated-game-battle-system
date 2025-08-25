import random, os, time


def main_character():
  print("⚔️ BATTLE TIME ⚔️")
  name_legend = input('Name your legend:\n')
  character_type = input('Character type(Human,Elf,Wizard,Orc):\n')
  return name_legend


def health():

  six_sided_roll = random.randint(1, 6)
  twelve_sided_roll = random.randint(1, 12)
  health = six_sided_roll * twelve_sided_roll / 2 + 10
  return int(health)


def strength():
  six_sided_roll = random.randint(1, 6)
  twelve_sided_roll = random.randint(1, 12)
  strength = six_sided_roll * twelve_sided_roll / 2 + 12
  return int(strength)



def battle(main, heal, stre, main2, heal2, stre2):
  first_pers_random = 0
  second_pers_random = 0
  round = 1
  while True:
    if heal > 0 and heal2 > 0:
      time.sleep(1)
      print("Round:", round, '\n')
      time.sleep(1)
      first_pers_random = random.randint(1, stre)
      second_pers_random = random.randint(1, stre2)
      print(f"{main}'s punching power:", first_pers_random)
      print(f"{main2}'s punching power:", second_pers_random, '\n')
      print("fighting")
      time.sleep(1)
      heal2 -= first_pers_random
      heal -= second_pers_random
      if heal2 < 0:
        heal2 = 0
      elif heal < 0:
        heal = 0
      print(f"{main} the Magnificent")
      print(f"HEALTH: {heal}", '\n')
      print(f"{main2} the Magnificent")
      print(f"HEALTH: {heal2}", '\n')
      round += 1
    elif heal > 0:
      print(f"The {main2} has died")
      print(f"The {main} was win")
      break
    elif heal2 > 0:
      print(f"The {main} has died")
      print(f"The {main2} was win")
      break
    elif heal == heal2:
        print("Draw")
        break


while True:
  os.system('clear')
  main = main_character()
  heal = health()
  stre = strength()
  time.sleep(2)
  print(main)
  print('HEALTH:', heal)
  print('STRENGTH:', stre)
  print("Who are they battling?")
  main2 = main_character()
  heal2 = health()
  stre2 = strength()
  time.sleep(2)
  print(main2)
  print('HEALTH:', heal2)
  print('STRENGTH:', stre2)
  time.sleep(2)
  os.system('clear')
  battle(main, heal, stre, main2, heal2, stre2)
  print("⚔️ BATTLE TIME ⚔️")
  print('The battle begins')
  
