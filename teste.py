tape = list(input("Coloque o poder de seu ninja: ").upper())
head = 0
state = "q0"
validate = True

def print_status():
    print(f"Estado: {state}")
    print("Fita:", "".join(tape))
    print("-" * 30)

while True:
    print_status()

    if state == "q0":
        if head >= len(tape):
            state = "q_accept"
            break

        if tape[head] == "T":
            tape[head] = "X"
            state = "q1"
            head += 1
        elif tape[head] in ["X", "Y", "Z"]:
            head += 1
        else:
            state = "q_reject"
            break

    elif state == "q1":
        if head >= len(tape):
            state = "q_reject"
            break

        if tape[head] == "N":
            tape[head] = "Y"
            state = "q2"
            head += 1
        else:
            head += 1

    elif state == "q2":
        if head >= len(tape):
            state = "q_reject"
            break

        if tape[head] == "G":
            tape[head] = "Z"
            state = "q3"
            head -= 1
        else:
            head += 1

    elif state == "q3":
        if head < 0:
            state = "q0"
            head = 0
        else:
            head -= 1

    elif state == "q_reject":
        validate = False
        break

if state == "q_accept" and validate:
    print("ACEITO - Você é um Chunin! 🥷")
else:
    print("REJEITADO - TA ERRADO PAIZAO ❌")