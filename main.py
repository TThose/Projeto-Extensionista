import tkinter as tk
import multi_escolhas as me
import direta
import detalhada


# Todas as variaveis a serem capturadas pelo sistema
direcInitQuest = 0 #É a variavel que guia o programa
analise_intro = 0 #Define qual a decisão final da escolha de intro
prox_escolha = 0 #Define qual a escolha feita

def escolha_intro(analise_intro): #É apenas para definir a escolha inicial do programa
    global prox_escolha
    if analise_intro == 'Direta':
        prox_escolha = 'direta'
        janela.destroy()
        print(prox_escolha)
        return prox_escolha
    elif analise_intro == 'Detalhada':
        prox_escolha = 'detalhada'
        janela.destroy()
        print(prox_escolha)
        return prox_escolha
    
"""COMEÇO DO PROGRAMA"""

janela = tk.Tk()
janela.title('Introdução')
janela.geometry('700x500')
janela.config(bg = 'lightblue')

label1 = tk.Label(janela, text='Olá! Antes de começarmos, você quer ir direto ao ponto\n (talvez já esteja se sentindo mal?) ou\n prosseguir com a análise detalhada?', font=('Arial', 16), bg='lightblue')
label1.pack()

janela.after(2000, lambda: me.escolha_intro1(janela, escolha_intro))


janela.mainloop()


"""Variável para decidir em qual direção os atalhos devem seguir,
a aplicação de cada uma deve começar pela string 'dir' ou 'det',
seguida por um número que define qual a próxima etapa. 
Números diferentes enfiam dados diferentes. Por exemplo, 'dir1' ou 'det12'.
"""
def checkDirecInitQuest1(direcInitQuest):
    # Ao selecionar a primeira rota, passamos a próxima função de controle
    # como callback. Isso evita que os módulos diretos e detalhados importem
    # `main.py` e executem novamente o programa.
    if direcInitQuest == 'dir1':
        print("Check de var")
        direta.qdir1(checkDirecInitQuest2)
    elif direcInitQuest == 'det1':
        print("Check de var")
        detalhada.qdet1(nomeQuestRes, checkDirecInitQuest2)


def checkDirecInitQuest2(direcInitQuest):
    # Esta função recebe a próxima etapa após a segunda janela ser finalizada.
    if direcInitQuest == 'dir2':
        print("direta 2")
        direta.qdir2(checkDirecInitQuest3)
    elif direcInitQuest == 'det2':
        print("detalhada 2")
        detalhada.qdet2(nomeQuestRes, checkDirecInitQuest3)

def checkDirecInitQuest3(direcInitQuest):
    if direcInitQuest == 'dir3':
        print("direta 3")
        direta.lerSintomas()
    elif direcInitQuest == 'det3':
        print("detalhada 3")
        detalhada.analiseDetFinal(nomeQuestRes, checkDirecInitQuest3, detalhada.sintomas)
        # funciona

def sim_btSimDir1(): 
    label6.config(text= 'Ótimo! Fico feliz por isso, vamos prosseguir\n para que eu possa lhe ajudar!', font= ('Arial', 16), bg= 'lightblue')
    janelaDir.after(3000, lambda: callSimDir())
    janelaDir.after(3000, lambda: janelaDir.destroy())

def callSimDir():
    global direcInitQuest
    direcInitQuest = 'dir1'
    print(direcInitQuest)
    checkDirecInitQuest1(direcInitQuest)

def botao_sim_dir1():
    botSim1 = tk.Button(janelaDir, text= 'Sim', font= ('Arial', 16))
    botSim1.config(command=lambda: sim_btSimDir1())
    botSim1.pack(pady= 25)

def botao_nao_dir1():
    botNao1 = tk.Button(janelaDir, text= 'Não', font= ('Arial', 16))
    botNao1.config(command=lambda: label6.config(text= 'Tudo bem, tente mais uma vez! Caso não funcione, prossiga\n essa análise de prefêrencia com algúem próximo.', font= ('Arial', 16), bg= 'lightblue'))
    botNao1.pack(pady= 10)

def ao_clicar_pronto(): # countdown para o exercício de respiração
    label2.destroy()
    botProg.destroy()
    print('aham')
    label3.config(text= 'Inspire profundamente, por cerca de 3 segundos.', font= ('Arial', 16), bg= 'lightblue')
    janelaDir.after(3500, lambda: label4.config(text = '1', font= ('Times', 20), fg = 'grey', bg= 'white'))
    janelaDir.after(4500, lambda: label4.config(text = '2', font= ('Times', 20), fg = 'grey', bg= 'white'))
    janelaDir.after(5500, lambda: label4.config(text = '3', font= ('Times', 20), fg = 'grey', bg= 'white'))
    janelaDir.after(6500, lambda: label4.config(text = '', font= ('Times', 20), fg = 'grey', bg= 'lightblue'))
    janelaDir.after(6500, lambda: label3.config(text= 'Pode expirar agora, sem pressa também.', font= ('Arial', 16), bg= 'lightblue'))
    janelaDir.after(9000, lambda: label6.config(text= 'Se sentindo um pouco mais calmo?', font= ('Arial', 16), bg= 'lightblue'))

    janelaDir.after(10500, lambda: botao_sim_dir1())
    janelaDir.after(10500, lambda: botao_nao_dir1())

#É para garantir que o usuário comece a contar só dps de ler tudo
if prox_escolha == 'direta':    
    janelaDir = tk.Tk()
    janelaDir.title('Análise Direta')
    janelaDir.geometry('700x500')
    janelaDir.config(bg = 'lightblue')

    label3 = tk.Label(janelaDir, text= '', font= ('Arial', 16), bg= 'lightblue')
    label4 = tk.Label(janelaDir, text= '', font= ('Arial', 16), bg= 'lightblue')
    label5 = tk.Label(janelaDir, text= '', font= ('Arial', 16), bg= 'lightblue')
    label6 = tk.Label(janelaDir, text= '', font= ('Arial', 16), bg= 'lightblue')


    label2 = tk.Label(janelaDir, text= 'Vamos tentar relaxar o raciocínio antes de prosseguirmos, tudo bem?', font= ('Arial', 16), bg= 'lightblue')

    botProg = tk.Button(janelaDir, text= 'Pronto?', font= ('Arial', 16), command=lambda: ao_clicar_pronto())
    botProg.place(x=300, y=150)

    label3.pack()
    label4.pack()
    label5.pack()
    label6.pack()
    label2.pack()
    janelaDir.mainloop()


elif prox_escolha == 'detalhada':

    def prosseguir_botao():
        # intuito de enviar o valor de directInitQuest para o main, apesar que
        # fiquei confuso se funcionava só com o global ou return, mas funciona então deixa
        janelaDet.destroy()
        global direcInitQuest
        direcInitQuest = 'det1'
        print(direcInitQuest)
        checkDirecInitQuest1(direcInitQuest)


    janelaDet = tk.Tk()
    janelaDet.title('Introdução a Análise Detalhada')
    janelaDet.geometry('700x500')
    janelaDet.config(bg = 'lightblue')

    label01 = tk.Label(janelaDet, text = 'Vou pedir que ponha seu nome aqui, para que\n possamos interagir melhor.', font= ('Arial', 17), bg= 'lightblue')
    label02 = tk.Label(janelaDet, text = '', font= ('Arial', 16), bg= 'lightblue')
    nomeQuest = tk.Entry(janelaDet, font= ('Arial', 16))


    def ao_pressionar_enter(event):
        global nomeQuestRes
        nomeQuestRes = nomeQuest.get()  # pega o valor AGORA, quando o usuário digitou
        if nomeQuestRes.strip() == '':
            label01.config(text='ERRO! Nome não preenchido.') #Confirma se o nome está vazio
        else:
            label01.config(text= 'Nome válido!')
            label02.config(text=f'Certo {nomeQuestRes}, vamos prosseguir.')
            janelaDet.after(3000, prosseguir_botao)

    nomeQuest.bind('<Return>', ao_pressionar_enter)
    #só confia, é assim que estava no doc de tutorial do tkinter

    label01.pack()
    nomeQuest.pack(pady= 20)
    label02.pack(pady= 30)
    janelaDet.mainloop()
