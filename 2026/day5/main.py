from itertools import product

APPEND = 0
MULTIPLY = 1
DIVIDE = 2
REPLACE = 3
OCTAL = 4
BACKSPACE = 5
BUTTON_TYPE = int

def parse_button_type(button: str) -> BUTTON_TYPE:
    if "*" in button:
        return MULTIPLY
    elif "/" in button:
        return DIVIDE
    elif "->" in button:
        return REPLACE
    elif "oct" in button:
        return OCTAL
    elif "bksp" in button:
        return BACKSPACE
    else:
        return APPEND

def parse_button_values(button: str, button_type: BUTTON_TYPE) -> list[str]:
    if button_type in [MULTIPLY, DIVIDE]:
        a = button[2:len(button)-1]
        return [a]
    elif button_type == REPLACE:
        a, b = "0", "0"
        for i in range(len(button)):
            if button[i] == ">":
                a = button[1:i-1]
                b = button[i+1:len(button)-1]
                break
        return [a, b]
    elif button_type in [OCTAL, BACKSPACE]:
        return []
    else:
        a = button[1:len(button)-1]
        return [a]

def button_append(screen_value: str, a: str) -> str:
    if screen_value == "0":
        return a
    return screen_value + a

def button_multiply(screen_value: str, a: str) -> str:
    if screen_value == "0":
        return screen_value
    return str(int(screen_value) * int(a))

def button_divide(screen_value: str, a: str) -> str:
    return str(int(screen_value) // int(a))

def button_replace(screen_value: str, a: str, b: str) -> str:
    new_screen_value = ""
    for c in screen_value:
        if c != a:
            new_screen_value += c
        else:
            new_screen_value += b
    return new_screen_value

def button_octal(screen_value: str) -> str:
    return str(oct(int(screen_value)))[2:]

def button_backspace(screen_value: str) -> str:
    if len(screen_value) == 1:
        return "0"
    return screen_value[:len(screen_value)-1]
    
def press_button(button: str, screen_value: str):
    button_type = parse_button_type(button)

    # print(f"{screen_value} -> {button} ->", end=" ")

    if button_type == APPEND:
        vals = parse_button_values(button, button_type)
        screen_value = button_append(screen_value, vals[0])
    elif button_type == MULTIPLY:
        vals = parse_button_values(button, button_type)
        screen_value = button_multiply(screen_value, vals[0])
    elif button_type == DIVIDE:
        vals = parse_button_values(button, button_type)
        screen_value = button_divide(screen_value, vals[0])
    elif button_type == REPLACE:
        vals = parse_button_values(button, button_type)
        screen_value = button_replace(screen_value, vals[0], vals[1])
    elif button_type == OCTAL:
        screen_value = button_octal(screen_value)
    elif button_type == BACKSPACE:
        screen_value = button_backspace(screen_value)

    # print(screen_value)

    return screen_value

if __name__ == "__main__":
    with open("buttons.txt", "r") as f:
        buttons = f.read().split(" ")

        # part 1
        screen_values = set()
        for i in [1, 2, 3]:
            for p in product(buttons, repeat=i):
                screen_value = "0"
                for button in p:
                    screen_value = press_button(button, screen_value)
                screen_values.add(screen_value)

        total = 0
        for val in screen_values:
            total += int(val)
        print("part 1:", total)

        # part 2
        seen = set()
        next = set()
        next.add("0")
        while len(next) > 0:
            vals = set()
            for v in next:
                for b in buttons:
                    val = press_button(b, v)
                    if len(val) <= 4:
                        vals.add(val)
                seen.add(v)
            next = set()
            for v in vals:
                if v not in seen:
                    next.add(v)

        total = 0
        for val in seen:
            total += int(val)
        
        print("part 2:", total)