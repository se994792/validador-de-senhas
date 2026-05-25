'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
# ============================================================
#  VALIDADOR DE SENHAS PARA NOVOS USUÁRIOS
#  Cadastra 5 funcionários garantindo que cada senha seja
#  válida antes de prosseguir.
# ============================================================

TOTAL_FUNCIONARIOS = 5   # constante: quantos cadastros serão feitos
TAMANHO_MINIMO     = 6   # constante: comprimento mínimo da senha

# O `for` repete o bloco de cadastro para cada funcionário.
# range(1, 6) gera os números 1, 2, 3, 4, 5 — usados só
# para exibir ao usuário em qual cadastro ele está.
for numero in range(1, TOTAL_FUNCIONARIOS + 1):

    print(f"\n{'='*40}")
    print(f"  Cadastro do funcionário {numero} de {TOTAL_FUNCIONARIOS}")
    print(f"{'='*40}")

    # O `while True` cria um loop infinito que só será
    # interrompido pelo `break` quando AMBAS as condições
    # forem satisfeitas (senhas iguais E mínimo de 6 chars).
    while True:

        # Solicita a senha desejada
        senha = input("  Digite a senha: ")

        # Solicita a confirmação para detectar erros de digitação
        confirmacao = input("  Confirme a senha: ")

        # --- Verificação 1: tamanho mínimo ---
        # len() retorna a quantidade de caracteres da string.
        # Se for menor que 6, informa o erro e volta ao topo
        # do while para pedir novos valores.
        if len(senha) < TAMANHO_MINIMO:
            print(f"\n  ERRO: Senha muito curta! "
                  f"Use pelo menos {TAMANHO_MINIMO} caracteres.\n")
            continue   # pula direto para a próxima iteração do while

        # --- Verificação 2: senhas conferem ---
        # O operador != compara as duas strings; se forem
        # diferentes, o usuário errou a confirmação.
        if senha != confirmacao:
            print("\n  ERRO: As senhas não coincidem. Tente novamente.\n")
            continue   # volta ao topo do while

        # --- Ambas as condições foram atendidas ---
        # Chegando aqui, a senha tem tamanho suficiente E
        # a confirmação é idêntica: o cadastro pode avançar.
        print(f"\n  Senha cadastrada com sucesso "
              f"para o funcionário {numero}!")
        break   # encerra o while e passa para o próximo `for`

# Mensagem exibida somente após o `for` terminar todas as
# 5 iterações, ou seja, quando todos foram cadastrados.
print(f"\n{'='*40}")
print("  Todos os funcionários foram cadastrados!")
print(f"{'='*40}\n")
