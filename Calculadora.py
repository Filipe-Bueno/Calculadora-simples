# Crie um programa em python que funcione comc uma calculadora basica,
# usando funções para cada operação matematica (soma,subtração,
#multiplicação e divisão).
# Oprograma deve exibir umb numero com as  opções de operação para o usuario 
# escolher. Após a seleção, o programa solicitará dois numeros e,
# em seguida, chamará a função correspondente para calcular o resultado.
#O resultado deve ser exibido ao usuario.
# O programa deve contunuar executando até que o usuario escola sair.

print("=== Calculadora simples===")
def soma(Primeiro_numero,segundo_numero):
    return Primeiro_numero  + segundo_numero

def sub(Primeiro_numero,segundo_numero):
    return Primeiro_numero - segundo_numero

def mult(Primeiro_numero,segundo_numero):
    return Primeiro_numero * segundo_numero

def divi(Primeiro_numero,segundo_numero):
    return Primeiro_numero / segundo_numero

Primeiro_numero = float(input("digite um numero: "))
segundo_numero = float(input("digite um numero: "))
operacao = input("Escolha a operação (+, - , *, /): ")

operacoes = {
    "+": soma,
    "-": sub,
    "*": mult,
    "/": divi
}

funcao = operacoes.get(operacao)

if funcao:
    resultado = funcao(Primeiro_numero, segundo_numero)
    print(f"Resultado: {resultado}")
else:
    print("Operação inválida!")


