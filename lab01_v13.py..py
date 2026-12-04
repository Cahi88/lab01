# лабраторная работа №1 вариант 13 Радышев А.И
#:Разбор кода заявки
# Вход: code (str)
# Выход: число (int) или None
# Используем строку (str).
#
# Алгоритм:
# 1. Проверяем начало кода.
# 2. Проверяем длину.   
# 3. Проверяем цифры.
# 4. Возвращаем число.

def parse_issue_code(code):
    if code[:5] != "EKEB-":
        return None

    if len(code) != 8:
        return None

    for x in code[5:]:
        if x < "0" or x > "9":
            return None

    return int(code[5:])


print(parse_issue_code("EKEB-017"))
print(parse_issue_code("EKEB-17"))
print(parse_issue_code("EKEB-ABC"))
print(parse_issue_code("EKEB-000"))
