def parseInstructions(ins: str):
    instructions = []
    for i, line in enumerate(ins.split("\n")):
        if line.startswith("inp"):
            left, right = line.split(" ")
            instructions.append(("inp", right))

        else:
            left, center, right = line.split(" ")
            instructions.append((left, center, right))
    return instructions


def runProgram(instructions: list, input_spec: int):
    global w
    global x
    global y
    global z
    inputList = []
    for i in str(input_spec):
        inputList.append(int(i))

    for i in range(len(instructions)):
        instruction = instructions[i]
        program = instruction[0]
        if len(instruction) == 3:
            if instruction[2].isnumeric():
                b = int(instruction[2])
            else:
                match instruction[2]:
                    case "w":
                        b = w
                    case "x":
                        b = x
                    case "y":
                        b = y
                    case "z":
                        b = z

        match program:
            case "inp":
                n = inputList.pop(0)
                inp(instruction[1], n)
            case "add":
                add(b, instruction[1])
            case "mul":
                mul(b, instruction[1])
            case "div":
                div(b, instruction[1])
            case "mod":
                mod(b, instruction[1])
            case "eql":
                eql(b, instruction[1])
    # print(w, x, y, z)
    return z


def inp(v: str, n: int):
    global w
    global x
    global y
    global z
    match v:
        case "w":
            w = n
        case "x":
            x = n
        case "y":
            y = n
        case "z":
            z = n


def add(b, v):
    global w
    global x
    global y
    global z
    match v:
        case "w":
            w += b
        case "x":
            x += b
        case "y":
            y += b
        case "z":
            z += b


def mul(b, v):
    global w
    global x
    global y
    global z
    match v:
        case "w":
            w *= b
        case "x":
            x *= b
        case "y":
            y *= b
        case "z":
            z *= b


def div(b, v):
    global w
    global x
    global y
    global z
    match v:
        case "w":
            w = int(w / b)
        case "x":
            x = int(x / b)
        case "y":
            y = int(y / b)
        case "z":
            z = int(z / b)


def mod(b, v):
    global w
    global x
    global y
    global z
    match v:
        case "w":
            w %= b
        case "x":
            x %= b
        case "y":
            y %= b
        case "z":
            z %= b


def eql(b, v):
    global w
    global x
    global y
    global z
    match v:
        case "w":
            w = 1 if w == b else 0
        case "x":
            x = 1 if x == b else 0
        case "y":
            y = 1 if y == b else 0
        case "z":
            z = 1 if z == b else 0


fileContents = open("AdventOfCode2021/Day 24/input.txt")
arr = fileContents.read()
ins = parseInstructions(arr)
for i in range(
    11111111111111,
    99999999999999,
):
    if i % 11111111 == 1:
        print(i)

    else:
        w = 0
        x = 0
        y = 0
        z = 0
        result = runProgram(ins, i)
        if result == 0:
            print(i, " found ")
            break

# w = 0
# x = 0
# y = 0
# z = 0
# print(runProgram(ins, 98739999999999))
