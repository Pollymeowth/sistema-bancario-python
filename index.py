menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ''
numeroSaques = 0
limiteSaques = 3
deposito = 0
valorSaque = 0

while True:
    opcao = input(menu)

    if opcao == 'd':

        valor = float(input('Informe o valor do deposito: '))

        if valor > 0:
             saldo += valor
             extrato += f'Deposito: R$ {valor:.2f}\n'
        else:
             print('Operação falhou! O valor informado é inválido!')     
    elif opcao == 's':

        valorSaque = float(input('Quanto você gostaria de sacar (limite até R$500)'))
        
        excedeuSaldo = valorSaque > saldo
        excedeuLimite = valorSaque > limite
        excedeuLimiteSaque = numeroSaques > limiteSaques
        if excedeuSaldo:
             print('Operação falhou! Você não tem saldo na conta para realizar o saque.')
        elif excedeuLimite:
             print('Operação falhou! O limite de saque é até R$500.')
        elif excedeuLimiteSaque:
             print('Operação falhou! Você já realizou 3 saques hoje.')
        elif valorSaque > 0:
            saldo -= valorSaque
            extrato += f'Saque:  R$ {valorSaque:.2f}\n'
            numeroSaques +1
        else:
            print('Operação falhou! O valor informado é inválido.')

    elif opcao == 'e':
        print('\n==========EXTRATO==========')
        print('Não foram realizadas movimentações' if not extrato else extrato)
        print(f'\nSaldo: R$ {saldo:.2f}')
        print('==============================')
        
    elif opcao == 'q':
        break
    else:
        print("A opção digitada é inválida.")