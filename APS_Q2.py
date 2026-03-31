#APS Q2 DE ESTRUTURA DE DADOS
#ALUNOS: Antonio Rodrigues e Guilherme Zagotto
# Implementação de uma pilha usando lista
pilha = []

# Valores fixos
A, B, C, D, E = 9, 3, 2, 1, 1

# Operações básicas
def PUSH(valor):
    pilha.append(valor)

def POP():
    if len(pilha) > 0:
        return pilha.pop()
    else:
        print("Pilha vazia!")
        return None

# Operações binárias
def ADD():
    y = POP()
    x = POP()
    PUSH(x + y)

def SUB():
    y = POP()
    x = POP()
    PUSH(x - y)

def MPY():
    y = POP()
    x = POP()
    PUSH(x * y)

def DIV():
    y = POP()
    x = POP()
    if y != 0:
        PUSH(x // y)  # divisão inteira
    else:
        print("Erro: divisão por zero")

# Operação unária
def DEC():
    x = POP()
    PUSH(x - 1)

# --------------------------
# Sequência do exercício
# --------------------------

PUSH(A)
PUSH(B)
SUB()
PUSH(C)
PUSH(D)
PUSH(E)
MPY()
ADD()
DEC()
DIV()
PUSH(0)  # F começa em 0
ADD()    # soma resultado com F

# Resultado final
F = POP()
print("Resultado final (F):", F)