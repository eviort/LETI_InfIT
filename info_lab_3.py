import time


class MooreMachine:
    def __init__(self):
        self.state = 'Закрыт'
        self.transit = {
            'Закрыт': {
                'Приложить карту': 'Открыт',
                'Толкнуть': 'Ошибка',
                'Пройти': 'Закрыт',
            },
            'Открыт': {
                'Приложить карту': 'Открыт',
                'Толкнуть': 'Ошибка',
                'Пройти': 'Закрыт',
            },
            'Ошибка': {
                'Приложить карту': 'Закрыт',
                'Толкнуть': 'Ошибка',
                'Пройти': 'Ошибка',
            },
        }
        self.outputs = {
            'Закрыт': 'Проход закрыт',
            'Открыт': 'Проход открыт',
            'Ошибка': 'Ошибка, блокировка',
        }

    def step(self, trigger):
        self.state = self.transit[self.state][trigger]

    def get_output(self):
        return self.outputs[self.state]


class MealyMachine:
    def __init__(self):
        self.state = 'Закрыт'
        self.transitions = {
            'Закрыт': {
                'Приложить карту': ('Открыт', 'Открыть створки'),
                'Толкнуть': ('Ошибка', 'Ошибка! Попытка взлома'),
                'Пройти': ('Закрыт', 'Проход закрыт, приложите карту'),
            },
            'Открыт': {
                'Приложить карту': ('Открыт', 'Проход уже открыт'),
                'Толкнуть': ('Ошибка', 'Ошибка! Удар по створкам'),
                'Пройти': ('Закрыт', 'Пассажир прошел, закрыть створки'),
            },
            'Ошибка': {
                'Приложить карту': ('Закрыт', 'Ошибка сброшена, турникет закрыт'),
                'Толкнуть': ('Ошибка', 'Ошибка! Блокировка продолжается'),
                'Пройти': ('Ошибка', 'Ошибка! Блокировка продолжается'),
            },
        }

    def process(self, trigger):
        nxst, do = self.transitions[self.state][trigger]
        self.state = nxst
        return do


test_list = ['Приложить карту', 'Пройти', 'Толкнуть', 'Приложить карту'] * 30000

moore = MooreMachine()
mealy = MealyMachine()

inp = moore.state
einput = []
print('Введите событие (Приложить карту, Пройти, Толкнуть)\nДля завершения введения последовательности введите пустую строку:')
while inp != '':
    inp = input()
    if inp in ['Пройти', 'Приложить карту', 'Толкнуть']:
        einput.append(inp)
        print('Введите следующее событие или пустую строку')
    elif inp != '':
        print('Ошибка ввода, введите событие заново')
print('Автомат Мура\nСтарт:', moore.state, '->', moore.get_output())
for i in einput:
    moore.step(i)
    print(f'Событие "{i}" --> {moore.state} ({moore.get_output()})')
print(f'\nАвтомат Мили\nСтарт: {mealy.state} --> {mealy.process("Пройти")}')
for i in einput:
    print(f'Событие "{i}" при "{mealy.state}" --> {mealy.process(i)}')
print(f'Итоговое состояние: {mealy.state}')


moore = MooreMachine()
start = time.perf_counter()
for event in test_list:
    moore.step(event)
    action = moore.get_output()
time_moo = round((time.perf_counter() - start), 6)

mealy = MealyMachine()
start = time.perf_counter()
for event in test_list:
    action = mealy.process(event)
time_mea = round((time.perf_counter() - start), 6)

print(f'\nВсего проверочных событий: {len(test_list)}')
print(f'Автомат Мура: {time_moo} сек')
print(f'Автомат Мили: {time_mea} сек')