# Análise de Dados: Lotaria e Óscares

Trabalho prático da unidade curricular **Programação II** (2024/2025), Grupo 21: Maria Inês Monteiro e Vera Kuzmik.

Análise de dois conjuntos de dados em Python com NumPy, pandas e Matplotlib.

## Ficheiros

| Ficheiro | Descrição |
|---|---|
| `trabalho_202403759_202405360.py` | Código das duas análises |
| `lottery-draws.txt` | Sorteios: 6 bolas, número de vencedores e prémio por vencedor |
| `the_oscar_award.csv` | Nomeações e vencedores dos Óscares, até à cerimónia de 2024 |

## Lotaria

| Pergunta | Resultado |
|---|---|
| Maior prémio total | 42 008 610 € |
| Sorteios sem vencedores | 276 |
| Número mais sorteado | 38 |
| Maior série de sorteios sem vencedores | 3 |
| Combinações com 3 / 4 números consecutivos | 61 / 1 |

Dois gráficos mostram que a proporção de sorteios com vencedores tende a diminuir com mais números consecutivos e com mais bolas acima de 31. O valor para 4 consecutivos baseia-se num único caso.

## Óscares

- Atrizes nomeadas tanto como atriz principal como secundária
- Vencedores em mais de uma categoria
- Filme (por título) com mais nomeações: *A Star Is Born*, com 25 no conjunto das várias versões
- Palavras mais frequentes nos prémios honorários
- Pessoa com mais nomeações em representação: Meryl Streep (21)
- Filme internacional: França é o país mais nomeado (38) e Itália o que mais venceu (11)
- Evolução do número de Óscares atribuídos por cerimónia (gráfico)

## Como executar

```bash
pip install numpy pandas matplotlib
python trabalho_202403759_202405360.py
```

Os três ficheiros têm de estar na mesma pasta, e o comando deve ser corrido a partir dela. Os resultados aparecem no terminal; é preciso fechar cada gráfico para o programa continuar.

## Limitações

- Os títulos iguais são agrupados, mesmo que sejam filmes diferentes (*remakes*).
- Os nomes antigos e novos das categorias (por exemplo, `ACTRESS` e `ACTRESS IN A LEADING ROLE`) contam como categorias diferentes na lista de vencedores em várias categorias.
- O campo `name` inclui também estúdios, países e créditos coletivos.
