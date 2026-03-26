#alisa shyshkina
def evaluate_polynomial(poly_dict, x):
    """
    :param poly_dict: словник{степінь:коефіцієнт}
    :param x: значення змінної
    :return: значення полінома для x
    """
    result = 0
    for pwr, coef in poly_dict.items():
        result += coef * x**pwr
    return result

my_poly = {0: -10, 2: 3, 4: 1}
x1=2
x2=-1.5
result1 = evaluate_polynomial(my_poly, x1)
result2 = evaluate_polynomial(my_poly, x2)
print(f"P({x1}) = {result1}")
print(f"P({x2}) = {result2}")