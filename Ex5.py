'''
5. Calculadora de Dano Crítico (Matemática e Formatação Mista) 
Crie um programa que simule o cálculo de dano de um ataque em um jogo. Leia o nome do ataque, o valor do dano base e o multiplicador de acerto crítico (um número decimal). 
Calcule o dano total (dano base * multiplicador). Exiba na tela uma mensagem de combate emocionante, formatando o dano total com zero casas decimais 
(arredondamento visual no f-string) e destacando o nome do ataque em maiúsculas. 

Exemplo de Entrada: 
Ataque: corte ninja 
Dano base: 150 
Multiplicador: 1.5 

Exemplo de Saída:
O ataque CORTE NINJA foi um sucesso! 
Dano causado: 225 pontos!
'''

ataque = input('Ataque Utilizado: ')
dano = int(input('Dano Base: '))
critico = 2

print('O ataque {} foi crítico!'.format(ataque.upper()))
print('Dano Causado: {} pv'.format(int(dano*critico)))