'''
2. A Padaria (Casas Decimais e Operadores Aritméticos) 
Elabore um programa para ajudar no caixa de uma padaria. O programa deve solicitar o nome do cliente, o nome do doce comprado, a quantidade e o preço unitário. Calcule o valor total a pagar e exiba um mini-recibo. Os valores monetários devem obrigatoriamente aparecer com duas casas decimais e o nome do cliente deve ser exibido com a primeira letra maiúscula (usando o método .title() ou .capitalize()). 

Exemplo de Entrada: 
Cliente: jonin 
Doce: Croissant 
Quantidade: 3 
Preço Unitário: 5.5 

Exemplo de Saída:
--------- RECIBO --------- 
Cliente: Jonin 
Item: Croissant x3 
Total a pagar: R$ 16.50 
--------------------------
'''

client = input('Nome do Cliente: ')
item = input('Pedido do Cliente: ')
quant = int(input('Quantidade de Itens: '))
price = float(input('Preço Unitário do Item: '))

print('')
print('-'*9, 'RECIBO', '-'*9)
print('{: <20}{}'.format('Cliente:', client.capitalize()))
print('{: <20}{}'.format('Doce:', item.title()))
print('{: <20}'.format('Quantidade:'), 'x' + str(quant))
print('{: <20}{}'.format('Total a Pagar:', 'R$'), price * quant)
print('-'*26)