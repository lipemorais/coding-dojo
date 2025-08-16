def hello_ronaldo(nome = "ronaldo"):

    return "Olá " + nome + "!"

#### NÃO MEXER NADA ABAIXO

def test_hello_ronaldo():
    resultado = hello_ronaldo()

    assert resultado == "Olá ronaldo!"

def test_hello_nome():
    resultado = hello_ronaldo('Rodrigo')

    assert resultado == "Olá Rodrigo!"
