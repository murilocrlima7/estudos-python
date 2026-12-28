# Pasta dedica aos meus estudos em Python

## Como verificar a versão do python instalada

```cmd
python --version ou
py --version
 ```
## Como executar um arquivo py no terminal

Dentro da pasta do arquivo, executar o comando:
```cmd
python nome_do_arquivo.py ou
py nome_do_arquivo.py
 ```

## Como instalar bibliotecas

```cmd
pip install nome_da_biblioteca
 ```

## Fundamentos
### Modo interativo
Podemos abrir o modo interativo do python no terminal digitando o seguinte comando:

```cmd
python
```

Se quisermos voltar para ao normal, digitamos a função `exit()` no terminal.

### Função `dir()`
Serve para inspecionar atributos/métodos de objetos em um arquivo em Python.
- Se não colocarmos parâmetros, veremos todos os métodos/atributos do escopo;
- Se colocarmos, podendo ser qualquer coisa que referêncie um tipo de dados no python, a função irá retornas todos os atributos/métodos desse tipo/classe.

### Função `help()`
Invoca o sistema de ajuda integrado, nos possibilitando realizar buscas no modo imperativo ou informar por parâmetro qual o nome do módulo, função, classe, método ou variável.

### Operadores de identidade
Servem para verificar se dois elementos ocupam a mesma região de memória, sendo representados por `is` e `is not`, com a suas saídas resultando em um valor booleano.

**obs:** é **semelhante** se caso formos usar `==` ou `!=`. 

### Operadores de associação
Servem para verificar se um determinado elemento está contido, ou não, dentro de uma lista, string, etc. Sendo representado por `in` e `not in` (está ou não está), com as suas saídas resultando em um valor booleano.

### Formatar strings com f-string
- Como definir a quantidade de casas deciais de um número float:
```python
PI = 3.14159
print(f"Valor de PI é {PI:.2f}")
```
- Caso queira colocar espaços antes do número:
```python
PI = 3.14159
print(f"Valor de PI é {PI:10.2f}")
```

### Comprehension
Comprehension em Python é um jeito curto e legível de criar coleções (como listas, dicionários ou conjuntos) a partir de outro iterável, aplicando um for (e, se quiser, um if) em uma única expressão.

### Tuplas
Tuplas são estruturas de dados muito parecidas com as listas, a principal diferença é que tuplas são imutáveis enquanto listas são mutáveis, ou seja, não podem ser modificadas depois de criadas. Podemos crair tuplas através da classe **tuple**, ou colocando valores separados por vírgula entre parenteses.

### Conjuntos
#### Sets
Um set é uma coleção que não possui elementos repetidos, usamos set para representar conjuntos matemáticos ou eliminar itens duplicados de um interável.

#### Acessando dados de um conjunto
Os conjuntos em python não suportam indexão e nem fatiamento, caso queira acessar os valores é necessário converter o conjunto para lista.

### Dicionários
É um conjunto não-ordenado de pares chave:valor, onde as chaves são únicas em uma dada instância do dicionário. Dicionários são delimitados por chaves: {}, contém uma lista de pares chave:valor separada por vírgulas.

## Programação Orientada a Objetos

### Construtores
O método construtor sempre é executado quando uma nova instância da classe é criada. Para declarar o método construtor da classe, criamos um método com o nome `__init__`.

### Destrutores
O método destrutor sempre é executado quando uma instância (objeto) é destruída. Destrutores em Python não são tão necessários quanto em C++ porque o Python tem um coletor de lixo que lida com o gerenciamonto de memória automaticamente. Para declarar o método destrutor da classe, criamos um método com o nome `__del__`.


## Elemetos e métodos úteis
- `break`: interrompe o bloco em execução 
- `continue`: reinicia o bloco em execução
- `[].append()`: adicionar um novo elemento na lista
- `[].clear()`: limpa uma lista
- `[].copy()`: copia uma lista para uma instância diferente, ou seja, para um objeto/endereço diferente
- `[].count()`: conta quantas vezes um determinado objeto aparece em uma lista
- `[].extend()`: juntar duas listas
- `[].index()`: localiza a primeira ocorrência de um objeto em uma lista
- `[].pop()`: se não colocar um índice como parâmetro, ele retira o último objeto de uma lista, mas se colocar ele vai remover o objeto daquela posição
- `[].remove()`: semalhante ao .pop, mas aqui o parâmetro utilizado é o próprio objeto que queremos remover, e não o índice
- `[].reverse()`: inverte a lista
- `[].sort()`: ordena a lista, podendo acrescerntar parâmetros para definirmos as condições
- `id(objeto)`: retorna o id de referência do objeto
