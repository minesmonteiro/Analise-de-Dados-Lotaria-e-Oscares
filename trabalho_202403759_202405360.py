#######################################################################################################################
### Este documento corresponde ao Trabalho Prático para a unidade curricular Programação II no ano letivo 2024/2025 ###
#######################################################################################################################

### Grupo: 21

### Estudante 1 ###
### Nome: Maria Inês Alvarenga Miranda Monteiro
### Número Mecanográfico: 202403759

### Estudante 2 ###
### Nome: Vera Vasiljevna Kuzmik
### Número Mecanográfico: 202405360

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

################################ LOTARIA ###############################
# Carregar o dataset
lottery_data= np.loadtxt('lottery-draws.txt', delimiter =' ', skiprows = 1)

# Pergunta 1:
def biggest_total_prize(txt):

    # Extrai as colunas de número de vencedores e prémio por vencedor
    winners = lottery_data[:, 6]
    prizes = lottery_data[:, 7]

    # Calcula o prémio total por sorteio
    total_prizes = winners * prizes

    # Encontra o maior prémio total e retorna o resultado
    return f"O maior prémio total foi: {np.max(total_prizes):.0f} €."
print(biggest_total_prize(lottery_data))

# Resposta: O maior prémio total foi: 42008610 €.

# Pergunta 2:
def no_lottery_winners(txt):

    # Extrai as colunas de número de vencedores
    winners = lottery_data[:, 6]

    # Soma o número de lotarias sem vencedores e retorna o resultado
    return f"Houve {np.sum(winners==0)} lotarias sem um único vencedor."
print(no_lottery_winners(lottery_data))

# Resposta: Houve 276 lotarias sem um único vencedor.

# Pergunta 3:
def most_common_number(txt):

    # Extrai colunas com os dados dos números das bolas
    bolas = lottery_data[:, :6]

    # Achatar o array para ficar uma única lista de números
    all_numbers = bolas.flatten()

    # Contar quantas vezes cada número apareceu
    value, count = np.unique(all_numbers, return_counts=True)

    # Descobrir o(s) número(s) mais frequente(s)
    max_count = np.max(count)
    most_freq = value[count == max_count]

    # Mostrar só os números mais sorteados
    return f"O número mais sorteado foi {', '.join(map(str, most_freq.astype(int)))}."
print(most_common_number(lottery_data))

# O número mais sorteado foi 38.

# Pergunta 4:
def biggest_no_winners(data):
    winners = data[:, 6]  # Extrair coluna com número de vencedores

    # Iniciar contadores
    biggest_int = 0
    current_int = 0

    # Por cada vencedor na coluna winners
    for v in winners:
        # Se não existir vencedor
        if v == 0:
            # Aumenta em 1 o valor do intervalo atual
            current_int += 1
            # Compara o intervalo atual com o maior intervalo encontrado até agora
            # Se o atual for maior, ele se torna o novo maior intervalo
            biggest_int = max(biggest_int, current_int)
        # Se existir vencedor
        else:
            # Retorna contador do interválo atual para 0
            current_int = 0
    return f"O maior intervalo sem vencedores foi de {biggest_int} sorteios consecutivos."
print(biggest_no_winners(lottery_data))

# Resposta: O maior intervalo sem vencedores foi de 3 sorteios consecutivos.

# Pergunta 5:
def count_conseq_comb(data):
    balls = data[:, :6] # Extrair todas as colunas das bolas

    # Iniciar contadores das sequências consecutivas (3 vezes e 4 vezes)
    cont_3 = 0
    cont_4 = 0

    # Percorre cada linha de bolas sorteadas
    for p_ball in balls:
        max_seq = 1  # Inicializa a maior sequência consecutiva como 1 (mínimo possível)
        atual_seq = 1  # Começa a contagem da sequência atual com 1 (primeiro número)
        # Verifica se há uma sequência de números consecutivos
        for i in range(1, len(p_ball)):
            if p_ball[i] == p_ball[i - 1] + 1: # Se o número no índice i for igual ao número anterior (i-1) +1
                atual_seq += 1  # Aumenta sequência atual
                max_seq = max(max_seq, atual_seq)  # Atualiza a maior sequência se necessário
            else:
                atual_seq = 1  # Reinicia sequência se não for consecutivo

        # Verifica se a sequência máxima foi exatamente 3 consecutivos
        if max_seq == 3:
            cont_3 += 1
        # Verifica se a sequência máxima foi exatamente 4 consecutivos
        if max_seq == 4:
            cont_4 += 1

    # Retorna a quantidade de combinações com 3 e 4 números consecutivos
    return f"Combinações com 3 consecutivos: {cont_3}\nCombinações com 4 consecutivos: {cont_4}"
print(count_conseq_comb(lottery_data))

# Resposta: Combinações com 3 consecutivos: 61; Combinações com 4 consecutivos: 1

# Pergunta 6:
def analise_prob_conseq(data):
    balls = data[:, :6] # Extrair todas as colunas das bolas
    winners = data[:, 6] # Extrair coluna com número de vencedores
    max_conseq = [] # Cria lista vazia para armazenar o maior número de consecutivos em cada sorteio

    # Percorre cada linha dos números sorteados
    for p_balls in balls:
        seq = 1 # Inicializa o comprimento da sequência consecutiva atual como 1
        max_seq = 1 # Inicializa o valor máximo de sequência consecutiva encontrada como 1
        # Percorre os números do sorteio a partir do segundo elemento
        for i in range(1, len(p_balls)):
            if p_balls[i] == p_balls[i - 1] + 1: # Se o número atual for consecutivo ao anterior
                seq += 1 # Aumenta o comprimento da sequência atual
                max_seq = max(max_seq, seq) # Atualiza a maior sequência encontrada até agora
            else:
                seq = 1 # Se não for consecutivo, reinicia a contagem da sequência
        max_conseq.append(max_seq) # Guarda o valor da maior sequência consecutiva desse sorteio

    max_conseq = np.array(max_conseq) # Converte a lista em array

    bins = np.unique(max_conseq) # Obtém os diferentes (número de repetições) valores únicos de sequências consecutivas encontradas

    prob_prize = [] # Cria lista vazia para armazenar a probabilidade de haver prémio para cada valor de 'bins'

    # Para cada valor único de sequência consecutiva
    for b in bins:
        indices = np.where(max_conseq == b)[0]  # Encontra os índices dos sorteios com 'b' consecutivos
        sorteios_com_b = winners[indices] # Filtra os resultados dos sorteios com 'b' consecutivos
        prob = np.sum(sorteios_com_b > 0) / len(sorteios_com_b)  # Calcula a proporção com prémios
        prob_prize.append(prob) # Guarda a probabilidade calculada na lista

    # Gráfico
    plt.figure(figsize=(7, 5)) # Cria uma figura para o gráfico
    plt.plot(bins, prob_prize, marker='o') # Assinala os valores (nº de consecutivos vs. probabilidade de prémio)
    plt.title('Probabilidade de Haver Prémio vs. Nº Máximo de Números Consecutivos') # Título do gráfico
    plt.xlabel('Nº Máximo de Números Consecutivos') # Legenda do eixo X
    plt.ylabel('Probabilidade de Haver Prémio') # Legenda do eixo Y
    plt.grid(True) # Ativa a grelha no gráfico
    plt.tight_layout() # Ajusta o layout do gráfico para não cortar elementos
    plt.xticks(bins) # Define os ticks do eixo X com base nos valores únicos de sequência
    plt.ylim(bottom=0) # Garante que o eixo Y começa no 0
    plt.show() # Exibe o gráfico
print(analise_prob_conseq(lottery_data))

# A teoria é confirmada: a probabilidade de prémio diminui com mais números consecutivos. O valor elevado em 4 consecutivos deve-se a haver apenas um caso observado.

# Pergunta 7:
def analise_bigger_than_31(data):
    balls = data[:, :6] # Extrair todas as colunas das bolas
    winners = data[:, 6] # Extrair coluna com número de vencedores

    # Conta quantas bolas > 31 em cada sorteio
    bigger_than_31 = np.sum(balls > 31, axis=1)  # Soma, por linha (por sorteio), quantas bolas são > 31

    # Identifica os valores únicos possíveis de contagem de bolas > 31 (vai de 0 a 6)
    groups = np.unique(bigger_than_31)
    probs = []  # Cria lista vazia onde vamos guardar a probabilidade de haver prémio para cada grupo

    # Para cada quantidade distinta de bolas > 31 (ex: 0, 1, 2, ..., 6)
    for g in groups:
        indices = np.where(bigger_than_31 == g)[0]  # Obtém os índices dos sorteios com exatamente 'g' bolas > 31
        prize = winners[indices] > 0  # Verifica, nesses sorteios, se houve prémio (vencedores > 0)
        prob = np.sum(prize) / len(indices)  # Calcula a proporção de sorteios com prémio nesse grupo
        probs.append(prob)  # Guarda a probabilidade calculada na lista

    # Gráfico
    plt.figure()  # Cria uma figura
    plt.plot(groups, probs, marker='s')  # Assinala os valores (nº de bolas > 31 vs. probabilidade de prémio)
    plt.title('Probabilidade de Haver Prémio vs. Nº de Bolas > 31') # Título do gráfico
    plt.xlabel('Nº de Bolas Maiores que 31 na Combinação') # Legenda do eixo X
    plt.ylabel('Probabilidade de Haver Prémio') # Legenda do eixo Y
    plt.ylim(bottom=0)  # Garante que o eixo Y começa no 0
    plt.grid(True) # Mostra grelha no gráfico
    plt.tight_layout() # Ajusta o layout para que tudo caiba bem
    plt.show() # Exibe o gráfico
print(analise_bigger_than_31(lottery_data))
# Resposta: A teoria é confirmada: a probabilidade de prémio diminui à medida que aumenta o nº de bolas > 31.

################################ OSCARES ###############################

# Carregar o dataset
df = pd.read_csv("the_oscar_award.csv")
# Normalizar nomes das categorias
df['category'] = df['category'].str.upper()

# Pergunta 1:

# Filtra apenas as nomeações para a categoria de "ACTRESS" (atriz principal) e nomeações para a categoria de "ACTRESS IN A SUPPORTING ROLE" (atriz secundária), respetivamente
# Remove valores ausentes (NaN) e obtém os nomes únicos
main_actress_nominations = df[df['category'].isin(['ACTRESS', 'ACTRESS IN A LEADING ROLE'])]['name'].dropna().unique()
supporting_actress_nominations = df[df['category'] == 'ACTRESS IN A SUPPORTING ROLE']['name'].dropna().unique()

# Converte os arrays para conjuntos, faz a interseção entre eles, obtém atrizes que foram nomeadas em ambas as categorias e ordena alfabeticamente
common_actresses = sorted(set(main_actress_nominations) & set(supporting_actress_nominations))
print("Atrizes nomeadas em ambas as categorias:")
for actress in common_actresses: # Percorre a lista de atrizes em comum e imprime cada nome
    print(actress)

# Resposta: Atrizes nomeadas em ambas as categorias:
'''Amy Adams
Angela Bassett
Angelina Jolie
Anjelica Huston
Ann-Margret
Anne Baxter
Anne Hathaway
Annette Bening
Brenda Blethyn
Cate Blanchett
Cher
Dame Edith Evans
Ellen Burstyn
Emma Stone
Emma Thompson
Fay Bainter
Frances McDormand
Geena Davis
Geraldine Page
Glenn Close
Goldie Hawn
Grace Kelly
Helen Hayes
Helen Hunt
Helen Mirren
Helena Bonham Carter
Holly Hunter
Ingrid Bergman
Jane Alexander
Jane Fonda
Janet McTeer
Jean Simmons
Jennifer Jones
Jennifer Lawrence
Jessica Chastain
Jessica Lange
Jessica Tandy
Joan Allen
Jodie Foster
Judi Dench
Judy Davis
Judy Garland
Julia Roberts
Julianne Moore
Julie Walters
Juliette Binoche
Kate Winslet
Kathy Bates
Keira Knightley
Kim Stanley
Laura Dern
Laura Linney
Lynn Redgrave
Maggie Smith
Margot Robbie
Mary McDonnell
Melissa Leo
Melissa McCarthy
Meryl Streep
Michelle Pfeiffer
Michelle Williams
Miranda Richardson
Natalie Portman
Natalie Wood
Nicole Kidman
Olivia Colman
Olivia de Havilland
Penélope Cruz
Piper Laurie
Renée Zellweger
Rooney Mara
Sally Field
Sally Hawkins
Samantha Morton
Saoirse Ronan
Scarlett Johansson
Shelley Winters
Sigourney Weaver
Talia Shire
Teresa Wright
Vanessa Redgrave
Viola Davis
Wendy Hiller
Whoopi Goldberg
Winona Ryder'''

# Pergunta 2:

# Filtra o DataFrame para manter apenas as entradas onde o nomeado foi vencedor
winners_df = df[df['winner'] == True]

# Agrupa os vencedores por nome e conta quantas categorias diferentes cada um venceu
winner_categories = winners_df.groupby('name')['category'].nunique()

# Seleciona apenas os nomes dos vencedores que ganharam em mais de uma categoria e converte-os para uma lista
multi_category_winners = winner_categories[winner_categories > 1].index.tolist()
print("Vencedores em mais de uma categoria:")
for winner in multi_category_winners: # Percorre a lista de vencedores e imprime os seus nomes
    print(winner)

# Resposta: Vencedores em mais de uma categoria:
# 20th Century-Fox
# Adaptation Score by Leonard Rosenman
# Adaptation Score by Ralph Burns
# Alan Jay Lerner
# Alfonso Cuarón
# Alfred Newman
# Alfred Newman, Ken Darby
# Alvin Sargent
# Andre Previn
# Angelina Jolie
# Art Direction: Richard Day, Joseph Wright; Interior Decoration: Thomas Little
# Audrey Hepburn
# Ben Sharpsteen, Producer
# Billy Wilder
# Burnett Guffey
# Cate Blanchett
# Cecil Beaton
# Charles Guggenheim, Producer
# Charlton Heston
# Clint Eastwood
# Denmark
# Denzel Washington
# Edith Head
# Edmund Reek, Producer
# Edward Selzer, Producer
# Elizabeth Taylor
# Emma Thompson
# Fox
# Frances Marion
# Francis Ford Coppola
# Frank Borzage
# Frank Sinatra
# Freddie Francis
# Freddie Young
# Geena Davis
# Gene Hackman
# George Seaton
# George Stevens
# Germany
# Gordon Hollingshead, Producer
# Gregory Peck
# Hal Roach, Producer
# Harry Stradling
# Haskell Wexler
# Helen Hayes
# Horton Foote
# Ingrid Bergman
# Irene Sharaff
# Jack Lemmon
# Jack Nicholson
# Jacques-Yves Cousteau, Producer
# James L. Brooks
# Jane Campion
# Jane Fonda
# Japan
# Jessica Lange
# John Barry
# John Huston
# Joseph L. Mankiewicz
# Joseph Ruttenberg
# Katharine Hepburn
# Kevin Spacey
# Larry Lansburgh, Producer
# Leo McCarey
# Lewis Milestone
# Louis Clyde Stoumen, Producer
# Maggie Smith
# Manuel Arango and Robert Amram, Producers
# Maurice Jarre
# Meryl Streep
# Metro-Goldwyn-Mayer
# Music and Lyrics by Al Kasha and Joel Hirschhorn
# Oliver Stone
# Orry-Kelly
# Paddy Chayefsky
# Paramount
# Paul Newman
# Pete Smith, Producer
# Phyllis Dalton
# Pierre Collings, Sheridan Gibney
# Ray Heindorf
# Renée Zellweger
# Richard Day
# Robert Benton
# Robert De Niro
# Robert Surtees
# Robert Wise
# Robert Wise, Producer
# Ruth Prawer Jhabvala
# Sam Spiegel, Producer
# Samuel Goldwyn
# Steven Spielberg
# Todd-AO Sound Department, Fred Hynes, Sound Director
# United States Navy
# Walt Disney, Producer
# Walter Mirisch
# Warner Bros.
# Warren Beatty
# William Goldman
# William Wyler
# Woody Allen

# Pergunta 3:

# Agrupa o DataFrame por filme e conta quantas nomeações cada filme recebeu
nomination_counts = df.groupby('film')['category'].count()

# Encontra o número máximo de nomeações entre todos os filmes
max_nominations = nomination_counts.max()

# Seleciona todos os filmes que têm exatamente esse número máximo de nomeações e converte-os para uma lista
most_nominated_films = nomination_counts[nomination_counts == max_nominations].index.tolist()
print(f"O número máximo de nomeações é {max_nominations}.")
print("Filmes com esse número de nomeações:")
for film in most_nominated_films: # Percorre a lista dos filmes que receberam esse número máximo de nomeações e imprime os seus nomes
    print(film)

# Resposta: O número máximo de nomeações é 25.
# Filmes com esse número de nomeações: A Star Is Born

# Pergunta 4:

# Filtra apenas as nomeações para a categoria de "HONORARY AWARD"
# Remove valores ausentes (NaN)
honorary_awards = df[df['category'] == 'HONORARY AWARD']['name'].dropna()

# Concatena tudo numa única string
# Converte tudo para letras minúsculas
full_text = ' '.join(honorary_awards).lower()

# Separa as palavras
words = full_text.split()

# Conta as palavras
from collections import Counter
word_counts = Counter(words)

# Obtém as 10 palavras mais comuns
most_common_words = word_counts.most_common(10)
print("Frequência das palavras:")
print(dict(word_counts))
print("\n10 palavras mais frequentes:")
print(most_common_words)

# Resposta: Frequência das palavras:
# {'george': 3, 'murphy': 1, 'for': 73, 'his': 47, 'services': 3, 'in': 39, 'interpreting': 1, 'the': 89, 'film': 14, 'industry': 3, 'to': 46, 'country': 1, 'at': 1, 'large.': 1, 'louis': 1, 'b.': 1, 'mayer': 1, 'distinguished': 11, 'service': 12, 'motion': 21, 'picture': 12, 'industry.': 8, 'gene': 1, 'kelly': 1, 'appreciation': 2, 'of': 88, 'versatility': 2, 'as': 10, 'an': 4, 'actor': 2, 'alfred': 1, 'mitchell': 1, 'design': 1, 'and': 46, 'development': 3, 'camera': 1, 'which': 4, 'bears': 1, 'name': 1, 'continued': 1, 'dominant': 1, 'presence': 1, 'field': 2, 'cinematography.': 1, 'joseph': 2, 'm.': 2, 'schenck': 1, 'long': 1, 'merian': 1, 'c.': 1, 'cooper': 2, 'many': 2, 'innovations': 1, 'contributions': 8, 'art': 20, 'pictures.': 6, 'harold': 1, 'lloyd': 1, 'bob': 2, 'hope': 2, 'contribution': 5, 'laughter': 2, 'world': 5, 'pete': 1, 'smith': 3, 'witty': 1, 'pungent': 1, 'observations': 1, 'on': 2, 'american': 2, 'scene': 1, 'series': 1, '"pete': 1, 'specialties."': 1, '20th': 1, 'century-fox': 1, 'corporation': 1, 'recognition': 19, 'their': 4, 'imagination': 1, 'i.': 1, 'breen': 1, 'conscientious': 1, 'bell': 1, 'howell': 1, 'company': 3, 'pioneering': 3, 'basic': 1, 'achievements': 5, 'advancement': 3, 'bausch': 1, '&': 1, 'lomb': 1, 'optical': 1, 'kemp': 1, 'r.': 1, 'niver': 1, 'renovare': 1, 'process': 1, 'has': 8, 'made': 2, 'possible': 1, 'restoration': 1, 'library': 1, 'congress': 1, 'paper': 1, 'collection.': 1, 'greta': 1, 'garbo': 1, 'her': 9, 'unforgettable': 1, 'screen': 7, 'performances.': 3, 'danny': 1, 'kaye': 1, 'unique': 10, 'talents': 3, 'jon': 1, 'whiteley': 1, 'outstanding': 9, 'juvenile': 2, 'performance': 2, 'little': 2, 'kidnappers.': 2, 'vincent': 1, 'winter': 1, 'eddie': 1, 'cantor': 1, 'charles': 4, 'brackett': 1, 'academy.': 2, 'b.b.': 1, 'kahane': 1, 'gilbert': 1, '("broncho': 1, 'billy")': 1, 'anderson': 1, 'society': 1, 'television': 1, 'engineers': 1, 'maurice': 1, 'chevalier': 1, 'entertainment': 1, 'more': 1, 'than': 1, 'half': 1, 'a': 16, 'century.': 2, 'lee': 2, 'de': 1, 'forest': 1, 'inventions': 1, 'brought': 3, 'sound': 1, 'picture.': 1, 'buster': 1, 'keaton': 1, 'immortal': 1, 'comedies': 1, 'screen.': 2, 'gary': 1, 'memorable': 2, 'performances': 2, 'international': 1, 'he': 3, 'stan': 1, 'laurel': 1, 'creative': 2, 'cinema': 1, 'comedy.': 2, 'hayley': 1, 'mills': 1, 'pollyanna': 1, 'william': 2, 'l.': 3, 'hendricks': 1, 'patriotic': 1, 'conception': 1, 'fred': 1, 'metzler': 1, 'dedication': 2, 'academy': 4, 'arts': 3, 'sciences.': 2, 'jerome': 1, 'robbins': 1, 'brilliant': 3, 'choreography': 2, 'film.': 2, 'tuttle': 1, 'make-up': 1, 'achievement': 3, '7': 1, 'faces': 1, 'dr.': 1, 'lao.': 1, 'our': 1, 'y.': 1, 'frank': 1, 'freeman': 1, 'unusual': 1, 'during': 2, 'thirty': 1, 'years': 1, 'hollywood.': 1, 'yakima': 1, 'canutt': 1, 'stunt': 2, 'man': 1, 'developing': 1, 'safety': 1, 'devices': 1, 'protect': 1, 'men': 1, 'everywhere.': 1, 'arthur': 1, 'freed': 1, 'production': 1, 'six': 1, 'top-rated': 1, 'awards': 1, 'telecasts.': 1, 'john': 1, 'chambers': 1, 'makeup': 1, 'planet': 1, 'apes.': 1, 'onna': 1, 'white': 1, 'oliver!': 1, 'cary': 1, 'grant': 1, 'mastery': 3, 'acting': 2, 'with': 3, 'respect': 1, 'affection': 1, 'colleagues.': 1, 'lillian': 1, 'gish': 1, 'superlative': 3, 'artistry': 3, 'progress': 1, 'orson': 1, 'welles': 1, 'creation': 1, 'chaplin': 1, 'incalculable': 1, 'effect': 1, 'had': 1, 'making': 1, 'pictures': 2, 'form': 2, 'this': 1, 's.': 1, 'boren': 1, 'edward': 1, 'g.': 1, 'robinson': 1, 'who': 5, 'achieved': 1, 'greatness': 1, 'player': 1, 'henri': 1, 'langlois': 1, 'devotion': 1, 'groucho': 1, 'marx': 2, 'creativity': 2, 'unequalled': 1, 'brothers': 1, 'howard': 1, 'hawks': 1, '-': 2, 'master': 3, 'filmmaker': 3, 'whose': 4, 'efforts': 1, 'hold': 1, 'place': 4, 'cinema.': 2, 'jean': 1, 'renoir': 1, 'genius': 1, 'mary': 1, 'pickford': 1, 'artistic': 2, 'medium.': 1, 'margaret': 1, 'booth': 1, 'exceptional': 1, 'editing': 1, 'walter': 1, 'lantz': 1, 'bringing': 1, 'joy': 1, 'every': 1, 'part': 1, 'through': 2, 'animated': 1, 'museum': 1, 'modern': 1, 'department': 1, 'it': 1, "public's": 1, 'perception': 1, 'movies': 1, 'form.': 1, 'laurence': 1, 'olivier': 1, 'full': 1, 'body': 4, 'work': 2, 'king': 1, 'vidor': 1, 'incomparable': 1, 'cinematic': 2, 'creator': 1, 'innovator.': 1, 'alec': 1, 'guinness': 1, 'advancing': 1, 'host': 1, 'hal': 3, 'elias': 1, 'henry': 1, 'fonda': 1, 'barbara': 1, 'stanwyck': 1, 'acting.': 2, 'mickey': 1, 'rooney': 1, 'roach': 1, 'james': 2, 'stewart': 1, 'national': 2, 'endowment': 1, 'paul': 1, 'newman': 1, 'alex': 1, 'north': 1, 'ralph': 1, 'bellamy': 1, 'profession': 1, 'board': 1, 'canada': 1, 'its': 2, '50th': 1, 'anniversary': 1, 'dedicated': 1, 'commitment': 4, 'originate': 1, 'eastman': 1, 'kodak': 1, "company's": 1, 'fundamental': 1, 'first': 1, 'century': 1, 'history.': 1, 'akira': 1, 'kurosawa': 1, 'accomplishments': 2, 'that': 2, 'have': 1, 'inspired': 4, 'sophia': 1, 'loren': 1, 'myrna': 1, 'loy': 1, 'satyajit': 1, 'ray': 1, 'federico': 1, 'fellini': 1, 'one': 3, "screen's": 1, 'storytellers.': 1, 'deborah': 1, 'kerr': 1, 'michelangelo': 1, 'antonioni': 1, "cinema's": 2, 'visual': 1, 'stylists.': 1, 'kirk': 1, 'douglas': 1, 'chuck': 1, 'jones': 2, 'michael': 1, 'kidd': 1, 'dance': 1, 'stanley': 1, 'donen': 1, 'marked': 1, 'by': 1, 'grace': 1, 'elia': 1, 'kazan': 1, 'indelible': 3, 'direction.': 3, 'andrzej': 1, 'wajda': 1, 'five': 1, 'decades': 1, 'extraordinary': 2, 'jack': 1, 'cardiff': 1, 'ernest': 1, 'lehman': 1, 'sidney': 2, 'poitier': 1, 'remarkable': 1, 'artist': 1, 'human': 3, 'being.': 1, 'robert': 3, 'redford:': 1, 'peter': 2, "o'ole": 1, 'blake': 1, 'edwards': 1, 'writing': 1, 'lumet': 1, 'screenwriters': 1, 'altman': 1, 'career': 1, 'repeatedly': 1, 'reinvented': 1, 'filmmakers': 1, 'audiences': 3, 'alike.': 1, 'ennio': 1, 'morricone': 1, 'magnificent': 1, 'multifaceted': 1, 'music.': 1, 'boyle': 1, 'great': 1, 'careers': 1, 'lauren': 1, 'bacall': 1, 'central': 1, 'golden': 1, 'age': 1, 'roger': 1, 'corman': 1, 'rich': 1, 'engendering': 1, 'films': 1, 'filmmakers.': 1, 'gordon': 1, 'willis': 1, 'unsurpassed': 1, 'light': 1, 'kevin': 1, 'brownlow': 1, 'wise': 1, 'devoted': 1, 'chronicling': 1, 'parade.': 1, 'jean-luc': 1, 'godard': 1, 'passion.': 1, 'confrontation.': 1, 'new': 1, 'kind': 1, 'eli': 1, 'wallach': 1, "lifetime's": 1, 'worth': 1, 'characters.': 1, 'earl': 1, 'legacy': 1, 'consistent': 1, 'excellence': 1, 'uncommon': 1, 'versatility.': 1, 'dick': 1, 'unparalleled': 1, 'texture': 1, 'needham': 1, 'd.a.': 1, 'pennebaker': 1, 'stevens': 1, 'angela': 2, 'lansbury': 1, 'steve': 1, 'martin': 1, 'inspiration': 1, 'piero': 1, 'si': 1, 'jean-claude': 1, 'carrière': 1, 'hayao': 1, 'miyazaki': 1, 'maureen': 1, "o'hara": 1, 'spike': 1, 'gena': 1, 'rowlands': 1, 'jackie': 1, 'chan': 1, 'anne': 1, 'v.': 1, 'coates': 1, 'lynn': 1, 'stalmaster': 1, 'frederick': 1, 'wiseman': 1, 'burnett': 1, 'owen': 1, 'roizman': 1, 'donald': 1, 'sutherland': 1, 'lifetime': 1, 'characters': 1, 'agnès': 1, 'varda': 1, 'marvin': 1, 'levy': 1, 'lalo': 1, 'schifrin': 1, 'cicely': 1, 'tyson': 1, 'david': 1, 'lynch': 1, 'wes': 1, 'studi': 1, 'lina': 1, 'wertmüller': 1, 'samuel': 1, 'jackson,': 1, 'dynamic': 1, 'resonate': 1, 'across': 2, 'genres': 1, 'generations': 1, 'worldwide.': 1, 'elaine': 1, 'may,': 1, 'writer,': 1, 'director,': 1, 'performer,': 1, 'pioneer': 1, 'bracing': 1, 'comedic': 2, 'spark': 1, 'illuminates': 1, 'us': 1, 'all.': 1, 'liv': 1, 'ullmann,': 1, 'deeply': 1, 'affecting': 1, 'portrayals': 1, 'lifelong': 1, 'exploring': 1, 'condition.': 1, 'euzhan': 1, 'palcy,': 1, 'masterful': 1, 'broke': 1, 'ground': 1, 'black': 1, 'women': 1, 'directors': 1, 'storytellers': 1, 'all': 1, 'kinds': 1, 'globe.': 1, 'diane': 1, 'warren,': 1, 'genius,': 1, 'generosity': 1, 'passionate': 1, 'power': 1, 'song': 1, 'weir,': 1, 'fearless': 2, 'consummate': 1, 'illuminated': 1, 'experience': 1, 'expansive': 2, 'work.': 2, 'bassett,': 1, 'around': 1, 'powerful': 1, 'mel': 1, 'brooks,': 1, 'brilliance,': 1, 'producing': 1, 'acumen': 1, 'carol': 1, 'littleton,': 1, 'craft': 1, 'significantly': 1, 'elevated': 1, 'editing.': 1}
# 10 palavras mais frequentes:
# [('the', 89), ('of', 88), ('for', 73), ('his', 47), ('to', 46), ('and', 46), ('in', 39), ('motion', 21), ('art', 20), ('recognition', 19)]

# Pergunta 5:

# Define as categorias de ator e atriz
actor_actress_categories = ['ACTOR', 'ACTRESS', 'ACTOR IN A SUPPORTING ROLE', 'ACTRESS IN A SUPPORTING ROLE','ACTOR IN A LEADING ROLE','ACTRESS IN A LEADING ROLE']

# Filtra essas categorias
actor_actress_df = df[df['category'].isin(actor_actress_categories)]

# Agrupa por nome da pessoa e categoria.
# Conta quantas vezes cada pessoa foi nomeada em cada categoria.
# Transforma as categorias em colunas, preenchendo com 0 onde não há nomeações.
nomination_counts = actor_actress_df.groupby(['name', 'category']).size().unstack(fill_value=0)

# Calcula o número total de nomeações por pessoa
total_nominations = nomination_counts.sum(axis=1)

# Encontra o número máximo de nomeações
max_nominations = total_nominations.max()

# Filtra as pessoas com o número máximo de nomeações
most_nominated = nomination_counts[total_nominations == max_nominations]

# Cria uma lista vazia para armazenar os resultados
result = []

# Para cada pessoa e as suas contagens de nomeações
for name, counts in most_nominated.iterrows():
    # Converte a linha de contagens num dicionário
    contagens_por_categoria = counts.to_dict()
    # Adiciona o par (nome, dicionário) à lista
    result.append((name, contagens_por_categoria))
# Imprime a pessoa ou pessoas mais nomeadas
print("Pessoa mais nomeada e as suas contagens por categoria:")
for pair in result:
    print(pair)

# Resposta: Pessoa mais nomeada e as suas contagens por categoria:
# ('Meryl Streep', {'ACTOR': 0, 'ACTOR IN A LEADING ROLE': 0, 'ACTOR IN A SUPPORTING ROLE': 0, 'ACTRESS': 0, 'ACTRESS IN A LEADING ROLE': 17, 'ACTRESS IN A SUPPORTING ROLE': 4})

# Pergunta 6:

# Categorias consideradas
categories_of_interest = ['INTERNATIONAL FEATURE FILM', 'FOREIGN LANGUAGE FILM']

# Filtrar estas categorias
category_df = df[df['category'].isin(categories_of_interest)]

# Agrupar por país (name) e contar nomeações e vitórias
nomination_counts = category_df.groupby('name').size()
winner_counts = category_df[category_df['winner'] == True].groupby('name').size()

# Combinar os dados
summary_df = pd.DataFrame({
    'Nomeações': nomination_counts, # Contagem de nomeações
    'Vitórias': winner_counts # Contagem das vitórias
}).fillna(0) # Preenche valores vazios com 0 (país ter nomeações, mas não vitórias)

# Gráfico
summary_df.sort_values('Nomeações', ascending=False).plot(kind='bar', figsize=(12,6)) # A ordenação feita do maior para o menor número de nomeações
plt.ylabel("Número de Nomeações / Vitórias") # Legenda do eixo
plt.title("Nomeações e Vitórias em Filmes Internacionais") # Título do gráfico
plt.tight_layout() # Ajusta o layout do gráfico para não cortar elementos
plt.show() # Exibe o Gráfico

# Resposta: A França é o país mais nomeado; a Itália é o que mais vezes venceu.

# Pergunta 7:

# Filtrar apenas os vencedores, agrupá-los e contá-los
winners_per_year = df[df['winner'] == True].groupby('year_ceremony').size()

# Gráfico
winners_per_year.plot(kind='line', figsize=(10,5), marker='o') # pandas gera gráfico de linha, com tamanho e assinala os pontos
plt.xlabel("Ano da Cerimônia") # Legenda o eixo X
plt.ylabel("Número de Oscars Atribuídos") # Legenda o eixo Y
plt.title("Oscars Atribuídos ao Longo dos Anos") # Título do gráfico
plt.grid(True) # Mostra grelha no gráfico
plt.tight_layout() # Ajusta layout
plt.show() # Exibe gráfico

# Resposta: A tendência é crescente até aos anos 1950, estabilizando-se depois com pequenas variações. O número de Oscars atribuídos mantém-se relativamente constante desde então.

