#APS Q1 DE ESTRUTURA DE DADOS
#ALUNOS: Antonio Rodrigues e Guilherme Zagotto
# Programa: Inverter frase usando pilha

# Função para iniciar a pilha (lista vazia)
def inicia():
    return []

# Função para verificar se a pilha está vazia
def vazia(pilha):
    return len(pilha) == 0

# Programa principal
print("Entre com uma frase: ")
s = input()

P = inicia()  # cria pilha vazia

# Empilha cada caractere da string
for n in range(len(s)):
    P.append(s[n])  # PUSH

# Desempilha e imprime na ordem inversa
while not vazia(P):
    print(P.pop(), end="")  # POP

print()  # quebra de linha final