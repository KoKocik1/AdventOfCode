import math

# [A]: When pressed, appends A to the displayed value.
# (If the displayed value was 0, it is replaced with A instead.)
# So, if the screen currently shows 0, pushing[3] once would change the value to 3,
# and pushing it a second time would change the value to 33.


def click_A(act_number, **kwargs):
    A = kwargs['a']
    
    if act_number == 0:
        return A
    
    if act_number > 999:
        return act_number

    return int(str(act_number)+str(A))

# [*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0,
# pushing[*11] once would leave the value as 0
# if the screen currently shows 123, pushing[*11] would change the value to 1353.


def click_multiplyA(act_number, **kwargs):
    A = kwargs['a']
    new_number = act_number * A
    
    if new_number>9999:
        return act_number
    
    return new_number

# [/A]: When pressed, divides the displayed value by A, rounded down.
# If the screen currently shows 118, pushing[/7] would change the value to 16
# pushing[/7] again would change the value to 2.


def click_divideA(act_number, **kwargs):
    A = kwargs['a']
    return math.floor(act_number / A)

# [A -> B]: When pressed, replaces all instances of A in the displayed value with B.
# If the screen currently shows 101, pushing[1 -> 8] would change the value to 808.
# If the screen currently shows 0, pushing[0 -> 8] would change the value to 8.


def click_AtoB(act_number, **kwargs):
    A = kwargs['a']
    B = kwargs['b']
    return int(str(act_number).replace(str(A), str(B)))

# [oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing[oct] would change the value to 173
# pushing[oct] a second time would change the value to 255.


def click_oct(act_number, **kwargs):
    oct = ''
    start_value = act_number
    while True:
        oct += str(act_number % 8)
        act_number = math.floor(act_number / 8)
        if act_number == 0:
            new_number = int(oct[::-1])
            if new_number > 9999:
                return start_value
            return new_number

# [bksp]: When pressed, removes the rightmost digit of the displayed value.
# (If the displayed value only had one digit, the value becomes 0 instead.)
# If the screen currently shows 26, pushing[bksp] would change the value to 2
# pushing[bksp] a second time would change the value to 0, and pushing[bksp]
# again would leave the value as 0.


def click_bksp(act_number, **kwargs):
    if act_number < 10:
        return 0
    return int(str(act_number)[:-1])



if __name__ == "__main__":
    print("Click A")
    print(click_A(0,**{'a':3})==3)
    print(click_A(3, **{'a': 3}) == 33)
    
    print("Multiply A")
    print(click_multiplyA(0, **{'a': 11}) == 0)
    print(click_multiplyA(123, **{'a': 11}) == 1353)

    print("Divide A")
    print(click_divideA(118, **{'a': 7}) == 16)
    print(click_divideA(16, **{'a': 7}) == 2)

    print("A->B")
    print(click_AtoB(101, **{'a': 1, 'b': 8}) == 808)
    print(click_AtoB(0, **{'a': 0, 'b': 8}) == 8)

    print("oct")
    print(click_oct(123) == 173)
    print(click_oct(173) == 255)

    print("bksp")
    print(click_bksp(0) == 0)
    print(click_bksp(1) == 0)
    print(click_bksp(26) == 2)
    


