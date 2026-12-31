def sumbit_assignment(on_time, late_min, has_comment, penalty):
    if penalty > 10:
        penalty = 10
    score = 0
    if on_time == True:
        score = score + 30
    else:
        if late_min < 30:
            score = score + 30 - late_min

    if has_comment == True:
        score = score + 30
    score = score - penalty
    if score >= 40:
        return 'A'
    elif score >= 30:
        return 'B'
    elif score >= 20:
        return 'C'
    elif score >= 10:
        return 'D'
    else:
        return 'F'

print(sumbit_assignment(True, 0, True, 8))
