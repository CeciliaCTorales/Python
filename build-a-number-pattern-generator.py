** start of main.py **

def number_pattern(n):
    s = []
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    if n < 1 :
        return 'Argument must be an integer greater than 0.'
    for x in range(1, n + 1):
        s.append(str(x))
    resultado = ' '.join(s)
    return resultado

** end of main.py **

