class Card:
    def __init__(self, pin, balance):
        self.pin = pin
        self.balance = balance

    def check_pin(self, pin):
        return self.pin == pin

    def change_pin(self, new_pin):
        self.pin = new_pin

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False


class ATM:
    def __init__(self, card):
        self.card = card
        self.language = 'uz'

    def insert_card(self):
        input('Karta kiriting: ')

    def choose_language(self):
        print('1. Uzbek')
        print('2. Russian')
        print('3. English')
        choice = input('Tanlang: ')
        if choice == '1':
            self.language = 'uz'
        elif choice == '2':
            self.language = 'ru'
        else:
            self.language = 'en'

    def pin_check(self):
        attempts = 3
        while attempts > 0:
            pin = input('PIN kiriting: ')
            if self.card.check_pin(pin):
                return True
            attempts -= 1
            print('PIN notogri')
        return False

    def menu(self):
        while True:
            print('1. Balans')
            print('2. Naqd pul yechish')
            print('3. PIN ozgartirish')
            print('4. Chiqish')
            choice = input('Tanlang: ')
            if choice == '1':
                self.show_balance()
            elif choice == '2':
                self.withdraw_cash()
            elif choice == '3':
                self.change_pin()
            elif choice == '4':
                break
            else:
                print('Notogri tanlov')

    def show_balance(self):
        print('Balans:', self.card.balance)
        input('Orqaga qaytish uchun Enter')

    def withdraw_cash(self):
        print('1. 50000')
        print('2. 100000')
        print('3. 200000')
        print('4. Boshqa summa')
        choice = input('Tanlang: ')
        if choice == '1':
            amount = 50000
        elif choice == '2':
            amount = 100000
        elif choice == '3':
            amount = 200000
        elif choice == '4':
            amount = int(input('Summani kiriting: '))
        else:
            print('Notogri tanlov')
            return
        if not self.card.withdraw(amount):
            print('Balans yetarli emas')
            return
        self.receipt(amount)

    def receipt(self, amount):
        choice = input('Chek chiqarilsinmi ha yoki yoq: ')
        if choice == 'ha':
            print('Summa:', amount)
            print('Qolgan balans:', self.card.balance)
        print('Pul yechildi')

    def change_pin(self):
        new_pin = input('Yangi PIN kiriting: ')
        self.card.change_pin(new_pin)
        print('PIN ozgartirildi')


card = Card('1234', 500000)
atm = ATM(card)
atm.insert_card()
atm.choose_language()
if atm.pin_check():
    atm.menu()
else:
    print('Karta bloklandi')
