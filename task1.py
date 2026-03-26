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
