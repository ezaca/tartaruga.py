import turtle
import random

VIRA = 90
METADE = 45

def AJUDA(funcao = ""):
	'''Exibe a ajuda de uma função dada (ou caso nenhuma funcao seja passada,
	   explica como usar o comando dir para listar as funções disponíveis).'''
	if funcao != "":
		help(funcao)
	else:
		print("Use 'dir()' para ver as funções disponíveis")
	
def ABAIXAR_CANETA():
	'''Os próximos comandos de movimento da tartaruga deixarão rastro'''
	turtle.pendown()

def ANDAR_ATE(x, y):
	'''Move a tartaruga até a posição (coordenadas x e y) passada'''
	turtle.setpos(x, y)

def ANDAR_HORIZONTAL(distancia):
	'''Move a tartaruga na horizontal pela distância dada'''
	turtle.setx(distancia)
	
def ANDAR_VERTICAL(y):
	'''Move a tartaruga na vertical pela distância dada'''
	turtle.sety(y)

def CARIMBAR():
	'''Desenha uma cópia da tartaruga (como um carimbo)'''
	turtle.stamp()

def COR_CANETA(cor):
	'''Muda a cor da caneta (cores possíveis: azul, amarelo, branco,
		verde, vermelho, preto e rosa).'''		
	turtle.pencolor(converte_cor(cor))
	
def COR_PREENCHIMENTO(cor):
	'''Mudar a cor de preenchimento (cores possíveis: azul, amarelo, branco,
		verde, vermelho, preto e rosa).'''
	turtle.fillcolor(converte_cor(cor))

def COR_ALEATORIA():
	'''Retorna uma cor aleatoria que pode ser usada como cor de caneta
	   ou de preenchimento'''
	return random.choice(list(dic_cores().keys()))

def DIRECAO():
	'''Exibe a direção atual da tartaruga (ângulo)'''
	return turtle.heading()

def DIREITA(angulo):
	'''Gira a tartaruga para a direita pelo ângulo dado'''
	turtle.right(angulo)

def ENTRADA_NUMERO(titulo, mensagem, minimo, maximo):
	'''Pede um número ao usuário entre o valor mínimo e máximo passados,
	   Utiliza uma caixa de diálogo com o título e a mensagem passados.
	   Retorna o número do usuário'''
	return turtle.numinput(titulo, mensagem, minimo, minimo, maximo)

def ENTRADA_TEXTO(titulo, mensagem):
	'''Pede um texto ao usuário utilizando uma caixa de diálogo com o
	   título e a mensagem passados. Retorna o texto do usuário'''
	return turtle.textinput(titulo, mensagem)
	
def ESCREVER(texto):
	'''Escreve na tela o texto passado'''
	turtle.write(texto)

def ESQUERDA(angulo):
	'''Gira a tartaruga para a esquerda pelo ângulo dado'''
	turtle.left(angulo)

def EXIBIR():
	'''Exibe a tartaruga na tela'''
	turtle.shape("turtle")
	turtle.showturtle()

def INICIAR_PREENCHIMENTO():
	'''Os desenhos seguintes passam a ser preenchidos'''
	turtle.begin_fill()
	
def LEVANTAR_CANETA():
	'''Os próximos comandos de movimento da tartaruga não deixarão mais rastro'''
	turtle.penup()

def MUDAR_DIRECAO(angulo):
	'''Muda a direção da tartaruga pelo ângulo dado'''
	turtle.setheading(angulo)

def FINALIZAR_PREENCHIMENTO():
	'''Os desenhos seguintes deixam de ser preenchidos'''
	turtle.end_fill()

def PONTO():
	'''Desenha um ponto na tela'''
	turtle.dot()

def POSICAO():
	'''Retorna a posição atual da tartaruga'''
	return turtle.position()

def POSICIONAR_ALEATORIO():
	'''Posiciona a tartaruga em uma posicao aleatoria da tela'''
	LEVANTAR_CANETA()
	x = random.randrange(-turtle.window_width()//2, turtle.window_width()//2)
	y = random.randrange(-turtle.window_height()//2, turtle.window_height()//2)		
	ANDAR_ATE(x, y)
	ABAIXAR_CANETA()

def PRAFRENTE(distancia):
	'''Move a tartaruga pra frente pela distância dada'''
	turtle.forward(distancia)

def PRATRAS(distancia):
	'''Mover a tartaruga pra trás pela distância dada'''
	turtle.backward(distancia)

def REINICIAR():
	'''Apaga os desenhos e retorna a tartaruga para a posição inicial'''
	turtle.reset()
	
def TERMINAR():
	'''Termina o desenho (libera a janela de exibição)'''
	turtle.done()
	
def VELOCIDADE(valor):
	'''Altera a velocidade do desenho (valores de 1 a 10)'''
	turtle.speed(valor)

def VOLTAR_CASA():
	'''Retorna a tartaruga para a posição original (coordenadas 0,0)'''
	turtle.home()

# Funções auxiliares

def dic_cores():
	return {"azul":"blue", "amarelo":"yellow", "branco":"white",
		"verde":"green", "vermelho":"red", "preto":"black", "rosa":"pink"}

def converte_cor(cor):
	cores = dic_cores()
	if cor in cores:
		cor = cores[cor]
	return cor

# Inicializações do Módulo

print("Tartaruga - https://github.com/caburu/tartaruga")
print("Versão: Jun-2017")
EXIBIR()
