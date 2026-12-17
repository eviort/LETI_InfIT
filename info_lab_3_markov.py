rule_list = [("1", "0|"), ("|0", "0||"), ("0", "")]


def markov(txt, rules):
    while True:
        check = False
        for searched, rplc in rules:
            if searched in txt:
                txt = txt.replace(searched, rplc, 1)
                shown = rplc if rplc != "" else "ε"
                print(searched + " --> " + shown + " == " + txt)
                check = True
                break
        if not check:
            return txt


strng = input("Начальная строка в двоичной системе: ")
result = markov(strng, rule_list)
print("Результат:", result)