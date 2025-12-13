salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

# TODO Рассчитайте подушку безопасности, чтобы протянуть 10 месяцев без долгов
total_deficit = 0  # Общий дефицит за все месяцы

for month in range(months):
    # Расходы в текущем месяце
    current_spend = spend * (1 + increase) ** month

    # Дефицит в текущем месяце (расходы минус зарплата)
    month_deficit = max(0, current_spend - salary)

    # Добавляем дефицит текущего месяца к общему
    total_deficit += month_deficit

# Округляем до целого числа
money_capital = round(total_deficit)
print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", money_capital)
