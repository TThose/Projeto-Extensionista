import tkinter as tk



#dir1

sintomas = [] #Gravar quais sintomas estão sendo descritos
chanceReal = 0
chanceAnsiedade = 0

def addSint(sintoma, pontoReal, PontoAns, button):
    global chanceReal, chanceAnsiedade

    if sintoma not in sintomas:
        sintomas.append(sintoma)
        print(sintomas)
        chanceReal += pontoReal
        chanceAnsiedade += PontoAns
        print(f"Chance Real: {chanceReal}, Chance Ansiedade: {chanceAnsiedade}") #Só para eu ter uma noção se estão calculando certo
        button.config(bg= 'lightyellow') #Desativa o botão e muda a cor para indicar que já foi selecionado
    else:        
        print(f"{sintoma} já está na lista de sintomas.") #Daí não vai repetir desnecessariamente
    
def prosseg(janela, callback):
    janela.destroy()
    direcInitQuest = 'dir2'
    print(direcInitQuest)
    callback(direcInitQuest)

def prosseg2(janela, callback):
    janela.destroy()
    direcInitQuest = 'dir3'
    print(direcInitQuest)
    callback(direcInitQuest)

def qdir1(callback):
    janelaDire = tk.Tk()
    janelaDire.title('Análise Direta')
    janelaDire.geometry('700x700')
    janelaDire.config(bg = 'lightblue')

    label1 = tk.Label(janelaDire, text= 'Quais sintomas físicos você está sentindo agora?', font= ('Arial', 16), bg= 'lightblue')
    botQuest1 = tk.Button(janelaDire, text= 'Tremores', font= ('Arial', 16), command= lambda: addSint('Tremores', 1, 1, botQuest1))
    botQuest2 = tk.Button(janelaDire, text= 'Batimentos cardíacos acelerados', font= ('Arial', 16), command= lambda: addSint('Batimentos cardíacos acelerados', 3, 3, botQuest2))
    botQuest3 = tk.Button(janelaDire, text= 'Dor no peito', font= ('Arial', 16), command= lambda: addSint('Dor no peito', 3, 1, botQuest3))
    botQuest4 = tk.Button(janelaDire, text= 'Falta de ar', font= ('Arial', 16), command= lambda: addSint('Falta de ar', 2, 2, botQuest4))
    botQuest5 = tk.Button(janelaDire, text= 'Mudança de humor', font= ('Arial', 16), command= lambda: addSint('Mudança de humor', 0, 3, botQuest5))
    botQuest6 = tk.Button(janelaDire, text= 'Suor excessivo', font= ('Arial', 16), command= lambda: addSint('Suor excessivo', 1, 2, botQuest6))
    botQuest7 = tk.Button(janelaDire, text= 'Tontura', font= ('Arial', 16), command= lambda: addSint('Tontura', 3, 1, botQuest7))
    botFinal = tk.Button(janelaDire, text= "Finalizar", font= ('Arial', 16), bg= 'lightgreen', command= lambda: prosseg(janelaDire, callback))

    # Ao finalizar, a função callback passada por main.py continua o fluxo.
    label1.pack(pady=20)
    botQuest1.pack(pady=5)
    botQuest2.pack(pady=5)
    botQuest3.pack(pady=5)
    botQuest4.pack(pady=5)
    botQuest5.pack(pady=5)
    botQuest6.pack(pady=5)
    botQuest7.pack(pady=5)
    botFinal.pack(pady=80)
    janelaDire.mainloop()

def qdir2(callback):
    janelaDire2 = tk.Tk()
    janelaDire2.title('Análise Direta')
    janelaDire2.geometry('700x700')
    janelaDire2.config(bg = 'lightblue')

    label1 = tk.Label(janelaDire2, text= "Agora, que sintomas psicológicos você acredita estar sentindo?", font= ('Arial', 16), bg= 'lightblue')
    botQuest1 = tk.Button(janelaDire2, text= 'Nervosismo', font= ('Arial', 16), command= lambda: addSint('Nervosismo', 0, 3, botQuest1))
    botQuest2 = tk.Button(janelaDire2, text= 'Dificuldade de se concentrar', font= ('Arial', 16), command= lambda: addSint('Dificuldade de se concentrar', 1, 2, botQuest2))
    botQuest3 = tk.Button(janelaDire2, text= 'Inquietação', font= ('Arial', 16), command= lambda: addSint('Inquietação', 1, 2, botQuest3))
    botQuest4 = tk.Button(janelaDire2, text= 'Dificuldade para relaxar', font= ('Arial', 16), command= lambda: addSint('Dificuldade para relaxar', 2, 3, botQuest4))
    botQuest5 = tk.Button(janelaDire2, text= 'Lapsos de Memória', font= ('Arial', 16), command= lambda: addSint('Lapsos de Memória', 1, 3, botQuest5))
    botQuest6 = tk.Button(janelaDire2, text= 'Medo anormal', font= ('Arial', 16), command= lambda: addSint('Medo anormal', 0, 3, botQuest6))
    botFinal = tk.Button(janelaDire2, text= 'Finalizar', font= ('Arial', 16), bg= 'lightgreen', command= lambda: prosseg2(janelaDire2, callback))

    label1.pack(pady=20)
    botQuest1.pack(pady=5)
    botQuest2.pack(pady=5)
    botQuest3.pack(pady=5)
    botQuest4.pack(pady=5)
    botQuest5.pack(pady=5)
    botQuest6.pack(pady=5)
    botFinal.pack(pady=80)
    janelaDire2.mainloop()

def lerSintomas():
    if chanceReal > chanceAnsiedade:
        criarJanRealDir(chanceReal, chanceAnsiedade)
    elif chanceAnsiedade > chanceReal:
        criarJanAnsDir(chanceReal, chanceAnsiedade)
    elif chanceReal == chanceAnsiedade:
        criarJanEmpDir()

def criarJanRealDir(valReal, valAns):
    janelaRealDir = tk.Tk()
    janelaRealDir.title('Análise Direta')
    janelaRealDir.geometry('700x500')
    janelaRealDir.config(bg = 'lightblue')

    valTotal = valReal + valAns

    porcReal = (valReal / valTotal) * 100
    porcAns = (valAns / valTotal) * 100

    label1 = tk.Label(janelaRealDir, text= 'Análise Finalizada!', font= ('Arial', 16), bg= 'lightblue')
    label2 = tk.Label(janelaRealDir, text= 'Baseado em seus sintomas, deduzimos que\n você tem uma chance de', font= ('Arial', 16), bg= 'lightblue')
    label3 = tk.Label(janelaRealDir, text= f'{porcReal:.2f}% de ter algum problema real e {porcAns:.2f}% de estar com ansiedade\n ou em uma crise da mesma.', font= ('Arial', 16), bg= 'lightblue')
    label4 = tk.Label(janelaRealDir, text= 'Recomendamos procurar um profissional de saúde o quanto antes, pois \nsão sintomas de problemas físicos fortes. Novamente, \né apenas uma recomendação simulada, sem base médica.', font= ('Arial', 16), bg= 'lightblue')

    janelaRealDir.after(10000, lambda: fecharJanela(janelaRealDir)) # Fecha a janela após 10 segundos

    label1.pack(pady=20)
    label2.pack(pady=10)
    label3.pack(pady=10)
    label4.pack(pady=10)
    janelaRealDir.mainloop()

def criarJanAnsDir(valReal, valAns):
    janelaAnsDir = tk.Tk()
    janelaAnsDir.title('Análise Direta')
    janelaAnsDir.geometry('700x500')
    janelaAnsDir.config(bg = 'lightblue')

    valTotal = valReal + valAns

    porcReal = (valReal / valTotal) * 100
    porcAns = (valAns / valTotal) * 100

    label1 = tk.Label(janelaAnsDir, text= 'Análise Finalizada!', font= ('Arial', 16), bg= 'lightblue')
    label2 = tk.Label(janelaAnsDir, text= 'Baseado em seus sintomas, deduzimos que\n você tem uma chance de', font= ('Arial', 16), bg= 'lightblue')
    label3 = tk.Label(janelaAnsDir, text= f'{porcReal:.2f}% de ter algum problema real e {porcAns:.2f}% de estar com ansiedade\n ou em uma crise da mesma.', font= ('Arial', 16), bg= 'lightblue')
    label4 = tk.Label(janelaAnsDir, text= 'Recomendamos tentar técnicas de relaxamento e \n procurar um profissional de saúde mental caso os sintomas persistam.', font= ('Arial', 16), bg= 'lightblue')

    janelaAnsDir.after(10000, lambda: fecharJanela(janelaAnsDir)) # Fecha a janela após 10 segundos

    label1.pack(pady=20)
    label2.pack(pady=10)
    label3.pack(pady=10)
    label4.pack(pady=10)
    janelaAnsDir.mainloop()

def criarJanEmpDir():
    janelaEmpDir = tk.Tk()
    janelaEmpDir.title('Análise Direta')
    janelaEmpDir.geometry('700x500')
    janelaEmpDir.config(bg = 'lightblue')

    label1 = tk.Label(janelaEmpDir, text= 'Análise Finalizada!', font= ('Arial', 16), bg= 'lightblue')
    label2 = tk.Label(janelaEmpDir, text= 'Baseado em seus sintomas, não conseguimos deduzir uma chance maior\n de ter um problema real ou estar com ansiedade, visto\n que tivemos resultados parelhos.', font= ('Arial', 16), bg= 'lightblue')
    label3 = tk.Label(janelaEmpDir, text= 'Recomendamos procurar um profissional de saúde para uma avaliação mais precisa.', font= ('Arial', 16), bg= 'lightblue')

    janelaEmpDir.after(10000, lambda: fecharJanela(janelaEmpDir)) # Fecha a janela após 10 segundos

    label1.pack(pady=20)
    label2.pack(pady=10)
    label3.pack(pady=10)
    janelaEmpDir.mainloop()

def fecharJanela(janela):
    janela.destroy()