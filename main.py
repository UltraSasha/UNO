from colorama import init, Fore, Back, Style
from pygame import mixer
import random, time, os, atexit, sys, requests


init(autoreset=True)
mixer.init()

os.system("cls")

print("Проверка компонентов игры...")
time.sleep(1)

for i in range(3):
    components_not_found = []
    if not os.path.exists("music.mp3"):
        print(f"{Fore.RED}❌ Ошибка: файл music.mp3 не найден.")
        components_not_found.append({"component": "music.mp3", "url": "https://downloader.disk.yandex.ru/disk/f5cf76dfa13b7e563f57b0e1d1ad67b3d1ccfcfd68096d1b1683598add7b80fb/6a34582c/nZNYeSRvn434i8nWbUsXrYjzuUGhcd-lUJLblZlCy68VYLCRxZ-PL43zu9njigbBu01UtZwbLn0rzjveGIiKRQ%3D%3D?uid=0&filename=music1.mp3&disposition=attachment&hash=bUfpLW1oUf9rhLihRIIDr/0FLhujKTDX7Yb0ySK1eULrVlY/DP9ZYq7TLT08%2BDC9q/J6bpmRyOJonT3VoXnDag%3D%3D&limit=0&content_type=audio%2Fmpeg&owner_uid=1849101927&fsize=1600505&hid=282b9389cb089435537852848ddd423f&media_type=audio&tknv=v3&is_direct_zip_experiment=1"})
    time.sleep(0.5)
    if not os.path.exists("shuffle.mp3"):
        print(f"{Fore.RED}❌ Ошибка: файл shuffle.mp3 не найден.")
        components_not_found.append({"component": "shuffle.mp3", "url": "https://downloader.disk.yandex.ru/disk/42128750a385658e9d895c8cb5d7652e708836a0baa7fa08be5625e676e2cf9c/6a3458c2/nZNYeSRvn434i8nWbUsXre4lLOxYxrzkIJPlw1A04bjhJtdvYRCayhg39f5B4uvCFliDlzqQWNSRdgaRPlmmlw%3D%3D?uid=0&filename=shuffle1.mp3&disposition=attachment&hash=kluPfA3B39vEeC74AUYeYTbBHvQuJx7uSkg56qRss50OF0W4PKxiVosW5MED7ny1q/J6bpmRyOJonT3VoXnDag%3D%3D&limit=0&content_type=audio%2Fmpeg&owner_uid=1849101927&fsize=57255&hid=89676fefb2318698c1d7ac9968a456f7&media_type=audio&tknv=v3&is_direct_zip_experiment=1"})

    for g in components_not_found:
        comp = g['component']
        url = g['url']
        print(f"Попытка №{i+1} скачать файл {comp}")
        try:
            r = requests.get(url, stream=True, timeout=15)
            r.raise_for_status()
            with open(comp, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            print(f"{Fore.GREEN}Скачано: {comp}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Ошибка при скачивании {comp}: {e}{Style.RESET_ALL}")

    if components_not_found == []:
        break
try:
    mixer.music.load("music.mp3")
    mixer.music.play(-1)
    suffle_sound = mixer.Sound("shuffle.mp3")
except FileNotFoundError:
    print("Скачать файлы не удалось. Игра будет без звука.")

COLOR_CODES = {
    "red": Back.RED,
    "blue": Back.BLUE,
    "green": Back.GREEN,
    "yellow": Back.YELLOW
}

class Card:
    def __init__(self, type, color = None, number = None, action = None, action_rus = None, wild_action = None, wild_action_rus = None):
        self.type = type
        self._color, self.number, self.action, self.action_rus, self.wild_action, self.wild_action_rus = color, number, action, action_rus, wild_action, wild_action_rus
        self.color_code = COLOR_CODES.get(color, None) 

    @property
    def color(self):
        return self._color
    
    @color.setter
    def color(self, new_value):
        self._color = new_value
        self.color_code = COLOR_CODES.get(new_value, None) 

    def __str__(self):
        if self.type == "number":
            return f"{self.color_code}{self.number}{Style.RESET_ALL}"
        elif self.type == "action":
            return f"{self.color_code}{self.action_rus}{Style.RESET_ALL}"
        elif self.type == "wild":
            return f"{Back.WHITE}{Fore.BLACK}{self.wild_action_rus}{Style.RESET_ALL}"

class Player:
    def __init__(self, id, cards: list[Card]):
        self.id = id
        self._cards = cards

    @property
    def cards(self):
        return self._cards
    
    def motion(self, card_index):
        if 0 <= card_index and card_index < len(self.cards):
            return self._cards.pop(card_index)
        return None

    def add_card(self, card: Card):
        self._cards.append(card)

    def str_cards(self):
        return ", ".join([f"{i + 1}: {card}" for i, card in enumerate(self.cards)])
    
def create_deck(mode: int): 
    """mode = 0 -- первое создание колоды, returns deck, curr_card.
mode 1 -- создание колоды из-за нехватки карт, return deck"""
    if mode == 0:
        print("Колода перемешивается...")
        deck: list[Card] = [*NUMBER_CARDS, *ACTIONS_CARDS, *WILD_CARDS]
        curr_card: Card = deck.pop(random.randint(0, len(NUMBER_CARDS) - 1))
        random.shuffle(deck)
        suffle_sound.play()
        time.sleep(1.5)
        return deck, curr_card
    if mode == 1:
        print("В колоде не осталось карт. Создаётся новая......")
        deck: list[Card] = [*NUMBER_CARDS, *ACTIONS_CARDS, *WILD_CARDS]
        print("Готово!")
        return deck

@atexit.register
def exit():
    mixer.quit()

COLORS = ["red", "blue", "green", "yellow"]
COLORS_RUS = {"red": "красный", "blue": "синий", "green": "зелёный", "yellow": "жёлтый"}

NUMBER_CARDS = []
for i in COLORS:
    for g in range(1, 10):
        for k in range(2):
            NUMBER_CARDS.append(Card("number", i, g))
    NUMBER_CARDS.append(Card("number", i, 0))
NUMBER_CARDS = tuple(NUMBER_CARDS)

ACTIONS_CARDS = []
for i in COLORS:
    for g in ["skip", "reverse", "+2"]:
        for k in range(2):
            ACTIONS_CARDS.append(Card("action", i, action=g, action_rus="пропуск" if g == "skip" else "реверс" if g == "reverse" else "+2"))
ACTIONS_CARDS = tuple(ACTIONS_CARDS)

WILD_CARDS = []
for i in ["any_color", "+4"]:
    for g in range(4):
        WILD_CARDS.append(Card("wild", wild_action=i, wild_action_rus="любой цвет" if i == "any_color" else "+4"))
WILD_CARDS = tuple(WILD_CARDS)

print(f"Добро пожаловать в игру {Fore.YELLOW}{Back.RED}UNO{Style.RESET_ALL}!!!")
user_answer = input(f"Для старта выберете уровень сложности от 1 до 3: {Fore.GREEN}1 -- лёгкий, {Fore.RED}3 -- сложнейший. {Style.RESET_ALL}" + 
                    "Рандомизация колоды будет в любом случае. ")
if not user_answer.isnumeric() or int(user_answer) < 1 or int(user_answer) > 3:
    while not user_answer.isnumeric() or int(user_answer) < 1 or int(user_answer) > 3:
        user_answer = input(f"Пожалуйста, введите число от {Fore.GREEN}1{Style.RESET_ALL} до {Fore.RED}3{Style.RESET_ALL}: ")

difficulty = int(user_answer)
print(f"Вы выбрали уровень сложности {difficulty}. Удачи в игре!")
print("Для начала игры просто нажмите Enter.")
input()
deck, curr_card = create_deck(0)
print("Колода перемешана. Игра начинается!")
print(Fore.RED + "3")
time.sleep(1)
print(Fore.YELLOW + "2")
time.sleep(1)
print(Fore.GREEN + "1")
time.sleep(1)
print("Поехали!")
player = Player(0, [deck.pop(0) for i in range(7)])
bot = Player(1, [deck.pop(0) for i in range(7)])
print(f"Верхняя карта стопки сброса: {curr_card}")
curr_motion = 0
while True:
    avialable_cards = [i for i, card in enumerate(player.cards) if card.color == curr_card.color or (card.number == curr_card.number and card.number is not None) or (card.action == curr_card.action and card.action is not None) or card.type == "wild"]
    if not avialable_cards:
        print("У вас нет карт, что бы сходить! Новая карта уже у вас.")
        if len(deck) == 0:
            deck = create_deck(1)
        player.add_card(deck.pop(0))
        time.sleep(1)
    else: print("Ваши карты: " + player.str_cards()); break

print("Вы ходите первым. Введите номер карты, которую хотите сыграть. Например, если вы хотите сыграть вторую карту, введите 2. ")

while curr_motion == 0:
    user_answer = input("\nВаш выбор: ")
    while not user_answer.isnumeric() or int(user_answer) < 1 or int(user_answer) > len(player.cards):
            user_answer = input(f"Пожалуйста, введите число от 1 до {len(player.cards)}: ")
    card_index = int(user_answer) - 1
    played_card = player.cards[card_index]
    apply_motion = False
    if (played_card.color == curr_card.color):
        apply_motion = True
    elif (played_card.type == "number" and curr_card.type == "number") and (played_card.number == curr_card.number):
        apply_motion = True
    elif (played_card.type == "action" and curr_card.type == "action") and (played_card.action == curr_card.action):
        apply_motion = True
    elif played_card.type == "wild":
        apply_motion = True
    
    if apply_motion:
        player.motion(card_index)
    else: 
        print(f"{Fore.RED}Вы не можете сыграть этой картой!")
        continue

    if played_card:
        curr_card = played_card
        curr_motion = 1
        if played_card.type == "action":
            if played_card.action == "skip":
                print("Вы пропускаете ход бота!")
                curr_motion = 0
            elif played_card.action == "reverse":
                print("Порядок ходов изменён, но в игре только вы и бот, так что это не имеет значения.")
            elif played_card.action == "+2":
                print("Бот вынужден взять 2 карты!")
                for i in range(2):
                    if len(deck) == 0:
                        deck = create_deck(1)
                    bot.add_card(deck.pop(0))
                curr_motion = 0
        elif played_card.type == "wild":
                print(f"Вы сыграли карту {'"любой цвет"' if played_card.wild_action == "any_color" else "+4"}. Выберите цвет, который будет действовать дальше. Введите номер цвета: " + 
                    f"\n1: {Fore.RED}красный{Style.RESET_ALL}, 2: {Fore.BLUE}синий{Style.RESET_ALL}, 3: {Fore.GREEN}зелёный{Style.RESET_ALL}, 4: {Fore.YELLOW}жёлтый{Style.RESET_ALL}")
                user_answer = input("Ваш выбор: ")
                while not user_answer.isnumeric() or int(user_answer) < 1 or int(user_answer) > 4:
                    user_answer = input("Пожалуйста, введите число от 1 до 4: ")
                color_choice = int(user_answer)
                played_card.color = COLORS[color_choice - 1]
                if played_card.wild_action == "+4":
                    print("Бот вынужден взять 4 карты!")
                    for i in range(4):
                        if len(deck) == 0:
                            deck = create_deck(1)
                        bot.add_card(deck.pop(0))
        print(f"Вы сыграли карту: {played_card}")

while True:
    if not player.cards:
        print("Поздравляем! Вы выиграли!")
        input("Сыграем ещё раз? Нажмите Enter для перезапуска игры или Ctrl+C для выхода.")
        mixer.quit()
        os.execv(sys.executable, [sys.executable] + sys.argv)


    while curr_motion == 1:
        print("\nХод бота...")
        curr_motion = 0
        if difficulty == 1:
            time.sleep(2)
            avialable_cards = []
            while True:
                avialable_cards = [i for i, card in enumerate(bot.cards) if card.color == curr_card.color or card.type == "wild"]
                if not avialable_cards:
                    if len(deck) == 0:
                        deck = create_deck(1)
                    bot.add_card(deck.pop(0))
                else: break
            played_card = bot.motion(random.choice(avialable_cards))
        elif difficulty == 2:
            time.sleep(1)
            avialable_cards: list[int] = []
            while True:
                avialable_cards = [i for i, card in enumerate(bot.cards) if card.color == curr_card.color or card.type == "wild"]
                if not avialable_cards:
                    if len(deck) == 0:
                        deck = create_deck(1)
                    bot.add_card(deck.pop(0))
                else:
                    break

            avialable_numbers, avialable_actions, avialable_wilds = [], [], []
            for idx in avialable_cards:
                card = bot.cards[idx]
                if card.type == "number":
                    avialable_numbers.append(idx)
                elif card.type == "action":
                    avialable_actions.append(idx)
                elif card.type == "wild":
                    avialable_wilds.append(idx)
            if avialable_numbers:
                played_card = bot.motion(random.choice(avialable_numbers))
            elif avialable_actions:
                played_card = bot.motion(random.choice(avialable_actions))
            elif avialable_wilds:
                played_card = bot.motion(random.choice(avialable_wilds))

        elif difficulty == 3:
            time.sleep(0.5)
            avialable_cards: list[int] = []
            while True:
                avialable_cards = [i for i, card in enumerate(bot.cards) if card.color == curr_card.color or card.type == "wild"]
                if not avialable_cards:
                    if len(deck) == 0:
                        deck = create_deck(1)
                        bot.add_card(deck.pop(0))
                else:
                    break

            avialable_numbers, avialable_actions, avialable_wilds = [], [], []
            for idx in avialable_cards:
                card = bot.cards[idx]
                if card.type == "number":
                    avialable_numbers.append(idx)
                elif card.type == "action":
                    avialable_actions.append(idx)
                elif card.type == "wild":
                    avialable_wilds.append(idx)
            if avialable_numbers:
                played_card = bot.motion(random.choice(avialable_numbers))
            elif avialable_actions:
                reverse_actions = [i for i in avialable_actions if bot.cards[i].action == "reverse"]
                if reverse_actions:
                    played_card = bot.motion(random.choice(reverse_actions))
                else:
                    skip_actions = [i for i in avialable_actions if bot.cards[i].action == "skip"]
                    if skip_actions:
                        played_card = bot.motion(random.choice(skip_actions))
                    else:
                        plus2_actions = [i for i in avialable_actions if bot.cards[i].action == "+2"]
                        if plus2_actions:
                            played_card = bot.motion(random.choice(plus2_actions))
            elif avialable_wilds:
                any_color_wilds = [i for i in avialable_wilds if bot.cards[i].wild_action == "any_color"]
                if any_color_wilds:
                    played_card = bot.motion(random.choice(any_color_wilds))
                else:
                    played_card = bot.motion(random.choice(avialable_wilds))
            

        
        if played_card:
            curr_card = played_card
            print(f"Бот сыграл карту: {played_card}")
            if played_card.type == "action":
                if played_card.action == "skip":
                    print("Бот пропускает ваш ход!")
                    curr_motion = 1
                elif played_card.action == "reverse":
                    print("Порядок ходов изменён, но в игре только вы и бот, так что это не имеет значения.")
                elif played_card.action == "+2":
                    print("Вы вынуждены взять 2 карты!")
                    for i in range(2):
                        if len(deck) == 0:
                            deck = create_deck(1)
                        player.add_card(deck.pop(0))
                    curr_motion = 1
            elif played_card.type == "wild":
                played_card.color = random.choice(("red", "blue", "green", "yellow"))
                print(f"Бот сыграл карту {'"любой цвет"' if played_card.wild_action == "any_color" else "+4"} и выбрал цвет " + 
                      f"{played_card.color_code}{COLORS_RUS[played_card.color]}.")
                if played_card.wild_action == "+4":
                    print("Вы вынуждены взять 4 карты!")
                    for i in range(4):
                        if len(deck) == 0:
                            deck = create_deck(1)
                        player.add_card(deck.pop(0))
        
        # когда бот сыграл curr_card уже назначена 
        
    if len(bot.cards) == 1:
        print(f"Бот кричит: {Fore.YELLOW}{Back.RED}UNO{Style.RESET_ALL}!!!")

    if not bot.cards:
        print("К сожалению, бот выиграл. Попробуйте снова!")
        input("Сыграем ещё раз? Нажмите Enter для перезапуска игры или Ctrl+C для выхода.")
        os.execv(sys.executable, [sys.executable] + sys.argv)

    while curr_motion == 0:
        print(f"Верхняя карта стопки сброса: {curr_card}")
        while True:
            avialable_cards = [i for i, card in enumerate(player.cards) if card.color == curr_card.color or (card.number == curr_card.number and card.number is not None) or (card.action == curr_card.action and card.action is not None) or card.type == "wild"]
            if not avialable_cards:
                print("У вас нет карт, что бы сходить! Новая карта уже у вас.")
                if len(deck) == 0:
                    deck = create_deck(1)
                player.add_card(deck.pop(0))
                time.sleep(1)
            else: print("Ваши карты: " + player.str_cards()); break
        user_answer = input("Введите номер карты, которую хотите сыграть. Например, если вы хотите сыграть вторую карту, введите 2. " + 
                            "\nВаш выбор: ")
        while not user_answer.isnumeric() or int(user_answer) < 1 or int(user_answer) > len(player.cards):
            user_answer = input(f"Пожалуйста, введите число от 1 до {len(player.cards)}: ")
        card_index = int(user_answer) - 1
        played_card = player.cards[card_index]
        apply_motion = False
        if (played_card.color == curr_card.color):
            apply_motion = True
        if (played_card.type == "number" and curr_card.type == "number") and (played_card.color == curr_card.color or played_card.number == curr_card.number):
            apply_motion = True
        elif (played_card.type == "action" and curr_card.type == "action") and (played_card.color == curr_card.color or played_card.action == curr_card.action):
            apply_motion = True
        elif played_card.type == "wild":
            apply_motion = True

        if apply_motion:
            player.motion(card_index)
        else: 
            print(f"{Fore.RED}Вы не можете сыграть этой картой!")
            continue

        if played_card:
            curr_card = played_card
            print(f"Вы сыграли карту: {played_card}")
            curr_motion = 1
        
            if played_card.type == "action":
                if played_card.action == "skip":
                    print("Вы пропускаете ход бота!")
                    curr_motion = 0
                elif played_card.action == "reverse":
                    print("Порядок ходов изменён, но в игре только вы и бот, так что это не имеет значения.")
                elif played_card.action == "+2":
                    print("Бот вынужден взять 2 карты!")
                    for i in range(2):
                        if len(deck) == 0:
                            deck = create_deck(1)
                        bot.add_card(deck.pop(0))
                    curr_motion = 0
            elif played_card.type == "wild":
                print(f"Вы сыграли карту {'"любой цвет"' if played_card.wild_action == "any_color" else "+4"}. Выберите цвет, который будет действовать дальше. Введите номер цвета: " + 
                      f"\n1: {Fore.RED}красный{Style.RESET_ALL}, 2: {Fore.BLUE}синий{Style.RESET_ALL}, 3: {Fore.GREEN}зелёный{Style.RESET_ALL}, 4: {Fore.YELLOW}жёлтый{Style.RESET_ALL}")
                user_answer = input("Ваш выбор: ")
                while not user_answer.isnumeric() or int(user_answer) < 1 or int(user_answer) > 4:
                    user_answer = input("Пожалуйста, введите число от 1 до 4: ")
                color_choice = int(user_answer)
                played_card.color = COLORS[color_choice - 1]
                if played_card.wild_action == "+4":
                    print("Бот вынужден взять 4 карты!")
                    for i in range(4):
                        if len(deck) == 0:
                            deck = create_deck(1)
                        bot.add_card(deck.pop(0))
        if len(player.cards) == 1:
            print(f"Вы кричите: {Fore.YELLOW}{Back.RED}UNO{Style.RESET_ALL}!!!")

        if random.randint(0, 100) < 50 and len(player.cards) > 1:
            print(f"Вы кричите: {Fore.YELLOW}{Back.RED}UNO{Style.RESET_ALL}!!! ...Или нет, это всего лишь шутка бота. Не расслабляйтесь, у вас ещё есть карты.")