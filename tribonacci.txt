** start of main.py **

def tribonacci_sequence(start_sequence, length):
    if length == 0:
        return []
    if length == 1:
        return [start_sequence[0]]
    if length == 2:
        return [start_sequence[0], start_sequence[1]]
    
    tribonacci = list(start_sequence)
    length = length - 3

    for x in range (length):
        t = start_sequence[0] + start_sequence[1] + start_sequence[2]
        tribonacci.append(t)
        start_sequence.pop(0)
        start_sequence.append(t)
    return tribonacci

** end of main.py **

