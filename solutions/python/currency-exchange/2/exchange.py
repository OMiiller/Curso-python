def exchange_money(budget, exchange_rate):
    return budget / exchange_rate
#divide a orcamento pela taxa de cambio de moedas

def get_change(budget, exchanging_value):
    return budget - exchanging_value
#retira o valor da poupanca do valor que esta retirando

def get_value_of_bills(denomination, number_of_bills):
    return denomination * number_of_bills
#multiplica uma unica cedula pela quantidade total de cedulas

def get_number_of_bills(amount, denomination):
    return int(amount // denomination)
#dividi a quantidade que vc tem pelo valor da nota de troca, para conseguir apenas o valor inteiro (por isso o "INT")

def get_leftover_of_bills(amount, denomination):
    return amount % denomination
# "" e pegando *apenas* o resto

def exchangeable_value(budget, exchange_rate, spread, denomination):
    actual_rate = exchange_rate * (1 + spread / 100)
    exchanged_money = exchange_money(budget, actual_rate)
    number_of_bills = get_number_of_bills(exchanged_money, denomination)
    return get_value_of_bills(denomination, number_of_bills)
#