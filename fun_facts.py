import tkinter as tk

def fun_fact_fis(fact, root): #fun facts para a detalhada.py
    janelaFact = tk.Toplevel(root)
    janelaFact.title(f'Fato sobre {fact}')
    janelaFact.geometry('600x200+650+300')

    factor = tk.Label(janelaFact, text=fact, font=('Arial', 14))
    
    if fact == 'Tremores':
        print('booooo')
        factor.config(text='Tremores é um dos sintomas mais normais e\n facilmente confundidos com ansiedade, ' \
        'visto que \n inúmeras razões existem para causar tal. Porém, caso seja recorrente, \n existe a chance de ser verídico.')
    elif fact == 'Batimentos acelerados':
        factor.config(text='Batimentos acelerados é o maior causador de sintomas em \n' \
        'crises de ansiedade, e também o mais grave caso for violento. Porém, \n' \
        'as chances de ser algo grave são extremamente baixas, sendo um caso de ansiedade.')
    elif fact == 'Dor no peito':
        factor.config(text= 'Essa dor é extremamente prejudicial, pois \n' \
        'é o que leva o pânico r pode escalar em algo pior. Porém, \n' \
        'deve ser levada extremamente a sério, visto que é um sintoma grave de ataque cardíaco.')
    elif fact == 'Falta de ar':
        factor.config(text= 'Falta de ar geralmente é um sintoma perceptivel, \n' \
        'mas quando você já tem problemas respiratórios, é fácil confundir \n' \
        'um com o outro.')
    elif fact == 'Mudança de humor':
        factor.config(text= 'Não tão comum, visto que existem diversos \n' \
        'outros motivos mais razoáveis para mudanças, sendo mais como \n' \
        'uma consequência de estar ansioso do que um sintoma em si.')
    elif fact == 'Suor excessivo':
        factor.config(text= 'Facilmente perceptível por qualquer pessoa, \n' \
        'porém normalmente necessitando dos outros sintomas para \n' \
        'se tornar importante na ansiedade.')  
    elif fact == 'Tontura':
        factor.config(text= 'Tontura é como uma mistura de tudo que foi mencionado, \n' \
        'agora lhe atingindo de forma mais intensa.')      



    factor.pack(pady=20)

def fun_fact_ment(fact, root):
    janelaFact = tk.Toplevel(root)
    janelaFact.title(f'Fato sobre {fact}')
    janelaFact.geometry('600x200+650+300')

    factor = tk.Label(janelaFact, text=fact, font=('Arial', 14))
    
    if fact == "Nervosismo":
        factor.config(text= 'Extremamente comum em casos de ansiedade, mas\n' \
        'é uma situação tão recorrente que podem ignorar esse sintoma.')
    elif fact == "Dificuldade de se concentrar":
        factor.config(text= 'Momentâneo numa situação de ansiedade, porém \n' \
        'quase sempre é visto como um sintoma de TDAH do que ansiedade.')
    elif fact == 'Inquietação':
        factor.config(text= 'Existem várias razões para uma pessoa estar inquieta,\n' \
        ' até sendo um traço normal para pessoas sociais, \n' \
        'o que atrapalha o diagnóstico para ansiedade.')
    elif fact == 'Dificuldade para relaxar':
        factor.config(text= 'Mais comum em problemas de saúde envolvendo\n' \
        ' estresse e sono, mas ansiedade é boa parte da causa também.')
    elif fact == 'Lapsos de memória':
        factor.config(text= 'Menos comum, porém quando ocorre a pessoa passando\n' \
        ' por isso tem mais consciência de que algo está errado, \n' \
        'do que uma pessoa que sofre disso por motivos de saúde.')
    elif fact == 'Medo anormal':
        factor.config(text= 'Normalmente isso é uma questão de personalidade, \n' \
        'mas um medo espontâneo de uma situação pode ser de cunho ansioso.')

    factor.pack(pady=20)
