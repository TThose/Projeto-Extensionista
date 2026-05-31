import tkinter as tk
import fun_facts as ff

#Aqui foi onde mais me deu dor de cabeça, mas deu tudo certo

pontoRealFis = 0
pontoAnsFis = 0
pontoAnsAns = 0
pontoRealAns = 0
# São atributos para armazenar os dados de sintomas fisicos e psicologicos,
# já que eu quis separar nessas duas categorias
# (e também se era real ou problema de saude)
sintomas = []

def addSintFis(sintoma, pontoReal, pontoAns, janela): # adiciona o sintoma na lista 'sintomas' e atualiza os pontos 
    ff.fun_fact_fis(sintoma, janela)
    global pontoRealFis, pontoAnsFis
    if sintoma not in sintomas:
        sintomas.append(sintoma)
        print(sintomas)
        pontoRealFis += pontoReal
        pontoAnsFis += pontoAns
        print(f"Chance Real: {pontoRealFis}, Chance Ansiedade: {pontoAnsFis}")
    else:
        print(f"{sintoma} já está na lista de sintomas.")

def addSintAns(sintoma, pontoReal, pontoAns, janela): # adiciona o sintoma na lista 'sintomas' e atualiza os pontos 
    ff.fun_fact_ment(sintoma, janela)
    global pontoRealAns, pontoAnsAns
    if sintoma not in sintomas:
        sintomas.append(sintoma)
        print(sintomas)
        pontoRealAns += pontoReal
        pontoAnsAns += pontoAns
        print(f"Chance Real: {pontoRealAns}, Chance Ansiedade: {pontoAnsAns}")
        return pontoAnsAns, pontoRealAns, pontoRealFis, pontoAnsFis
    else:
        print(f"{sintoma} já está na lista de sintomas.")

def prossegDet2(janela, callback):
    # Encerra a janela de análise detalhada e repassa a próxima etapa
    # para o callback definido em main.py.
    janela.destroy()
    direcInitQuest = 'det2'
    print(direcInitQuest)
    callback(direcInitQuest)
    return direcInitQuest, pontoAnsAns, pontoRealAns, pontoRealFis, pontoAnsFis

def prossegAnalise(janela, callback): #confirma para irmos para a ultima analise
    janela.destroy()
    direcInitQuest = 'det3'
    print(direcInitQuest)
    callback(direcInitQuest)
    return direcInitQuest, pontoAnsAns, pontoRealAns, pontoRealFis, pontoAnsFis

def qdet1(nome, callback): #questionário 1
    # Cria a janela de análise detalhada e usa callback no botão final.
    janelaDet = tk.Tk()
    janelaDet.title('Análise Detalhada')
    janelaDet.geometry('700x700')
    janelaDet.config(bg = 'lightblue')

    label1 = tk.Label(janelaDet, text= f"Agora, {nome}, conte-me o que você sente quando se sente ansioso.", font= ('Arial', 16), bg= 'lightblue')
    botQuest1 = tk.Button(janelaDet, text= 'Tremores', font= ('Arial', 16), command= lambda: addSintFis('Tremores', 2, 1, janelaDet))
    botQuest2 = tk.Button(janelaDet, text= 'Batimentos cardíacos acelerados', font= ('Arial', 16), command= lambda: addSintFis('Batimentos cardíacos acelerados', 3, 1, janelaDet))
    botQuest3 = tk.Button(janelaDet, text= 'Dor no peito', font= ('Arial', 16), command= lambda: addSintFis('Dor no peito', 2, 1, janelaDet))
    botQuest4 = tk.Button(janelaDet, text= 'Falta de ar', font= ('Arial', 16), command= lambda: addSintFis('Falta de ar', 3, 2, janelaDet))
    botQuest5 = tk.Button(janelaDet, text= 'Mudança de humor', font= ('Arial', 16), command= lambda: addSintFis('Mudança de humor', 1, 3, janelaDet))
    botQuest6 = tk.Button(janelaDet, text= 'Suor excessivo', font= ('Arial', 16), command= lambda: addSintFis('Suor excessivo', 2, 2, janelaDet))
    botQuest7 = tk.Button(janelaDet, text= 'Tontura', font= ('Arial', 16), command= lambda: addSintFis('Tontura', 3, 1, janelaDet))
    botFinal = tk.Button(janelaDet, text= "Finalizar", font= ('Arial', 16), bg= 'lightgreen', command= lambda: prossegDet2(janelaDet, callback))

    # O callback garante que main.py continue o fluxo após fechar esta janela.
    label1.pack(pady=20)
    botQuest1.pack(pady=10)
    botQuest2.pack(pady=10)
    botQuest3.pack(pady=10)
    botQuest4.pack(pady=10)
    botQuest5.pack(pady=10)
    botQuest6.pack(pady=10)
    botQuest7.pack(pady=10)
    botFinal.pack(pady=20)
    janelaDet.mainloop()



def qdet2(nome, callback): #questionário 2
    janelaDet2 = tk.Tk()
    janelaDet2.title('Análise Detalhada')
    janelaDet2.geometry('700x700')
    janelaDet2.config(bg = 'lightblue')

    label1 = tk.Label(janelaDet2, text= f"Agora, {nome}, que sintomas psicológicos você acredita estar sentindo?", font= ('Arial', 16), bg= 'lightblue')
    botQuest1 = tk.Button(janelaDet2, text= 'Nervosismo', font= ('Arial', 16), command= lambda: addSintAns('Nervosismo', 1, 3, janelaDet2))
    botQuest2 = tk.Button(janelaDet2, text= 'Dificuldade de se concentrar', font= ('Arial', 16), command= lambda: addSintAns('Dificuldade de se concentrar', 1, 2, janelaDet2))
    botQuest3 = tk.Button(janelaDet2, text= 'Inquietação', font= ('Arial', 16), command= lambda: addSintAns('Inquietação', 2, 2, janelaDet2))
    botQuest4 = tk.Button(janelaDet2, text= 'Dificuldade para relaxar', font= ('Arial', 16), command= lambda: addSintAns('Dificuldade para relaxar', 2, 2, janelaDet2))
    botQuest5 = tk.Button(janelaDet2, text= 'Lapsos de Memória', font= ('Arial', 16), command= lambda: addSintAns('Lapsos de Memória', 2, 2, janelaDet2))
    botQuest6 = tk.Button(janelaDet2, text= 'Medo anormal', font= ('Arial', 16), command= lambda: addSintAns('Medo anormal', 0, 2, janelaDet2))
    botFinal = tk.Button(janelaDet2, text= 'Finalizar', font= ('Arial', 16), bg= 'lightgreen', command= lambda: prossegAnalise(janelaDet2, callback))

    label1.pack(pady=20)
    botQuest1.pack(pady=5)
    botQuest2.pack(pady=5)
    botQuest3.pack(pady=5)
    botQuest4.pack(pady=5)
    botQuest5.pack(pady=5)
    botQuest6.pack(pady=5)
    botFinal.pack(pady=80)
    janelaDet2.mainloop()


def analiseDetFinal(nome, callback, lista): #a ultima funçao e é onde define os sintomas
    ansia = pontoAnsAns + pontoAnsFis    # lê os valores AGORA, já atualizados
    fisic = pontoRealFis + pontoRealAns
    print(f"DEBUG — ansia: {ansia}, fisic: {fisic}, sintomas: {lista}")

    janelaAnalise = tk.Tk()
    janelaAnalise.title('Analise Final')
    janelaAnalise.geometry('700x600')
    janelaAnalise.config(bg='lightblue')
    print(f'Ansia: {ansia}, Fisic: {fisic}')

    def listaCheck(lista, ansia, fisic): #botei dentro do analiseDetFinal para trazer melhor, apesar que talvez não fizesse tanta diferença
        print(f'boooooom: {ansia}, {fisic}, {lista}')
        if ansia > fisic:
            print('rapaaaaaaiz')
            if all(s in lista for s in ['Tremores', 'Batimentos cardíacos acelerados', 'Dor no peito', 'Falta de ar', 'Suor excessivo', 'Tontura']):
                labelTrans1 = tk.Label(janelaAnalise, text='Transtorno do Pânico', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 10.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 10.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20) 

            elif all(s in lista for s in ['Nervosismo', 'Inquietação', 'Dificuldade de se concentrar', 'Dificuldade de relaxar', 'Lapsos de memória']):
                labelTrans1 = tk.Label(janelaAnalise, text='TAG\n Transtorno de Ansiedade Generalizada', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 10.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 10.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20) 

            elif all(s in lista for s in ['Tremores', 'Suor excessivo', 'Batimentos cardíacos acelerados', 'Nervosismo', 'Medo anormal']):
                labelTrans1 = tk.Label(janelaAnalise, text='Fobia Social', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 10.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 10.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20) 

            elif all(s in lista for s in ['Lapsos de memória', 'Dificuldade de relaxar', 'Medo anormal', 'Mudança de humor', 'Dificuldade de se concentrar']):
                labelTrans1 = tk.Label(janelaAnalise, text='TEPT \n Transtorno de Estresse \nPós Traumático', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 10.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 10.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20) 

            elif all(s in lista for s in ['Nervosismo', 'Inquietação', 'Dificuldade de relaxar', 'Medo anormal']):
                labelTrans1 = tk.Label(janelaAnalise, text='TOC \n Transtorno Obsessivo-Compulsivo', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20) 

            else:
                labelTrans1 = tk.Label(janelaAnalise, text='Ansiedade (tipo comum)', font=('Times', 14), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20)

        elif ansia == fisic:
            labelTrans1 = tk.Label(janelaAnalise, text='Não conseguimos identificar um diagnóstico preciso, \nmas recomendamos que você procure um especialista para uma \navaliação mais detalhada.', font=('Times', 14), bg='white')
            labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
            labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

            labelTrans1.pack(pady=10)
            labelTrans2.pack(pady=10, padx=20)
            labelTrans3.pack(pady=10, padx=20)

        elif ansia < fisic:
            if all(s in lista for s in ['Batimentos cardíacos acelerados', 'Tremores', 'Suor excessivo', 'Mudança de humor', 'Nervosismo', 'Dificuldade de relaxar']):
                labelTrans1 = tk.Label(janelaAnalise, text='Hipertireoidismo', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20)

            elif all(s in lista for s in ['Batimentos cardíacos acelerados', 'Dor no peito', 'Falta de ar', 'Tontura', 'Tremores']):
                labelTrans1 = tk.Label(janelaAnalise, text='Arritmia Cardíaca', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20)

            elif all(s in lista for s in ['Tremores', 'Suor excessivo', 'Tontura', 'Lapsos de memória', 'Dificuldade de se concentrar']):
                labelTrans1 = tk.Label(janelaAnalise, text='Hipoglicemia', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20)

            elif all(s in lista for s in ['Dor no peito', 'Batimentos cardíacos acelerados', 'Falta de ar', 'Tontura']):
                labelTrans1 = tk.Label(janelaAnalise, text='Hipertensão', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20)

            elif all(s in lista for s in ['Tontura', 'Falta de ar', 'Lapsos de memória', 'Dificuldade de se concentrar']):
                labelTrans1 = tk.Label(janelaAnalise, text='Anemia', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20)

            elif all(s in lista for s in ['Dificuldade de relaxar', 'Lapsos de memória', 'Mudança de humor', 'Dificuldade de se concentrar', 'Nervosismo']):
                labelTrans1 = tk.Label(janelaAnalise, text='Apneia do sono', font=('Times', 24), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20)

            else:
                labelTrans1 = tk.Label(janelaAnalise, text='Não conseguimos identificar um diagnóstico preciso, \npois não recebemos dados suficientes.', font=('Times', 14), bg='white')
                labelTrans2 = tk.Label(janelaAnalise, text=f'{ansia * 5.0}% de sintomas de ansiedade.', font=('Times', 14), bg='lightblue', fg='#FF8C00')
                labelTrans3 = tk.Label(janelaAnalise, text=f'{fisic * 5.0}% de sintomas de doenças', font=('Times', 14), bg='lightblue', fg='#8B0000')

                labelTrans1.pack(pady=10)
                labelTrans2.pack(pady=10, padx=20)
                labelTrans3.pack(pady=10, padx=20)

    if ansia > fisic:
        label1 = tk.Label(janelaAnalise, text=f'Analisamos suas respostas, {nome}, e chegamos na conclusão que\n'
        ' você claramente tem algum problema envolvendo ansiedade, ou\n'
        ' vários traços que apontam.', font=('Arial', 16), bg='lightblue')
        label2 = tk.Label(janelaAnalise, text="E deduzindo pelos seus sintomas, concluimos que você tem: ", font=('Arial', 16), bg='lightblue')

        label1.pack(pady=20)
        label2.pack(pady=20)
        janelaAnalise.after(5000, lambda: listaCheck(lista, ansia, fisic))  

    elif ansia == fisic:
        label1 = tk.Label(janelaAnalise, text=f'Analisamos suas respostas, {nome}, e deduzimos que\n'
        ' não podemos definir qual traço \n(se é ansiedade ou alguma coisa física),\n por conta de respostas mistas.', font=('Arial', 16), bg='lightblue')
        label2 = tk.Label(janelaAnalise, text="Mesmo assim, deduzindo pelos seus sintomas, \n"
        "concluimos que: ", font=('Arial', 16), bg='lightblue')

        label1.pack(pady=20)
        label2.pack(pady=20)
        janelaAnalise.after(5000, lambda: listaCheck(lista, ansia, fisic)) 

    elif ansia < fisic:
        label1 = tk.Label(janelaAnalise, text=f'Analisamos suas respostas, {nome}, e chegamos na conclusão \n'
        'que você tem vários traços que remetem a\n problemas de saúde não ligados a ansiedade. \n'
        'Apesar de ter sido feito sem um especialista,\n os dados chegaram nessa aproximação: ', font=('Arial', 16), bg='lightblue')

        label1.pack(pady=20)
        janelaAnalise.after(5000, lambda: listaCheck(lista, ansia, fisic)) 
    
    janelaAnalise.mainloop()
