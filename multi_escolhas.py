import tkinter as tk

def escolha_intro1(janela, callback): #Escolha introdutária, se vai direto ou detalhado
    botao1 = tk.Button(janela, text='Análise Direta',font=('Comic Sans MS',20), command=lambda: callback('Direta'))
    botao1.place(x=250, y=200)

    botao2 = tk.Button(janela, text='Análise Detalhada', font=('Comic Sans MS',20), command=lambda: callback('Detalhada'))
    botao2.place(x=225, y=350)

    janela.mainloop()