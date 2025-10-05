def fibonacci(n):
    sequencia = [0, 1]
    for _ in range(2, n):
        proximo = sequencia[-1] + sequencia[-2]
        sequencia.append(proximo)
    return sequencia

# Exibir os 10 primeiros números da sequência de Fibonacci
print(fibonacci(10))
