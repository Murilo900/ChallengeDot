# Trabalhando com Vector Stores e Embeddings (Questão 3)

Este projeto implementa uma busca semântica sobre os PDFs localizados em 'documentos/'

O objetivo é recuperar trechos semanticamente semelhantes à consulta do usuário, trabalhando com as tecnológias de Embeddings e Vector Store.

## Visão geral do fluxo

O script executa as seguintes etapas:

1. lê todos os PDFs da pasta documentos;
2. extrai o texto página por página;
3. divide o texto em chunks com sobreposição;
4. gera embeddings com o modelo 'sentence-transformers/all-MiniLM-L6-v2' (https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2);
5. cria um índice com FAISS;
6. executa consultas semânticas e ordena os resultados pelos maiores scores.

Os vetores são normalizados antes de entrar no índice, o que permite usar `IndexFlatIP` no FAISS como aproximação de similaridade cosseno.

## Como executar

pip install -r requirements.txt

python main.py

## Exemplo de saída

Pergunta: Quem publicou a primeira versão do Python?

Respostas ordenadas pelas mais similares:
1. score=0.6625 | Python do ZERO à Programação Orientada a Objetos (Fernando Belomé Feltrin).pdf p.17 trecho 1: Um pouco de história Em 1989, através do Instituto de Pesquisa Nacional para Matemática e Ciência da Computação, Guido Van Rossum publicava a primeira versão do Python. Derivada do C, a construção do Python se deu inicia...
2. score=0.6472 | Python do ZERO à Programação Orientada a Objetos (Fernando Belomé Feltrin).pdf p.16 trecho 1: tecnologias que trabalham e processam volumes enormes de dados. Na verdade, eu poderia escrever outro 
livro só comparando Python com outras linguagens e mostrando suas vantagens, mas acho que por hora já é o suficiente p...
3. score=0.6380 | python_para_desenvolvedores_2ed.pdf p.20 trecho 2: . ▪ Mapeamento objeto-relacional: SQLAlchemy e SQLObject. Cultura O nome Python foi tirado por Guido van Rossum do programa da TV britânica Monty Python Flying Circus , e existem várias referências na documentação da lin...
4. score=0.6359 | EBOOK - INTRODUÇÃO A PYTHON (EDITORA IFRN).pdf p.29 trecho 2: r o conteúdo apresentado. COMO ESTÁ ORGANIZADO O LIVRO? Antes de falar da organização, vale a pena ressaltar que em cada capítulo, exceto o primeiro e o último, existem 2 https://www.pycursos.com/python-para-zumbis 3 htt...
5. score=0.6323 | python_para_desenvolvedores_2ed.pdf p.21 trecho 1: Introdução 21 de Pythonist. As metas do projeto foram resumidas por Tim Peters em um texto chamado Zen of Python, que está disponível no próprio 
Python através do comando: import this O texto enfatiza a postura pragmátic...

======================================================================
Pergunta: Como declarar uma função no Python?

Respostas ordenadas pelas mais similares:
1. score=0.8022 | EBOOK - INTRODUÇÃO A PYTHON (EDITORA IFRN).pdf p.162 trecho 2: er o que são funções. DECLARANDO FUNÇÕES Para declarar uma função em Python, precisamos co- nhecer quatro coisas: a palavra-chave def, o nome da função, a lista de parâmetros e o corpo (bloco de comandos). A declara- ção...
2. score=0.6899 | python_para_desenvolvedores_2ed.pdf p.23 trecho 2: ntrole da linguagem ou uma declaração de uma nova estrutura (uma função, por exemplo). 14 A recomendação oficial de estilo de codificação ( http:Respostas ordenadas pelas mais similares:
1. score=0.8022 | EBOOK - INTRODUÇÃO A PYTHON (EDITORA IFRN).pdf p.162 trecho 2: er o que são funções. DECLARANDO FUNÇÕES Para declarar uma função em Python, precisamos co- nhecer quatro coisas: a palavra-chave def, o nome da função, a lista de parâmetros e o corpo (bloco de comandos). A declara- ção...
2. score=0.6899 | python_para_desenvolvedores_2ed.pdf p.23 trecho 2: ntrole da linguagem ou uma declaração de uma nova estrutura (uma função, por exemplo). 14 A recomendação oficial de estilo de codificação ( http://www.python.org/dev/peps/pep- 0008/) é usar quatro espaços para endentação...
3. score=0.6790 | EBOOK - INTRODUÇÃO A PYTHON (EDITORA IFRN).pdf p.163 trecho 1: 162 Figura 21 – Declaração de uma função em Python. Conforme observado na Figura 21, o programador deve utilizar a palavra-chave def 
para iniciar a declaração de uma função. Em seguida, definir o nome da função, que não ...
4. score=0.6645 | EBOOK - INTRODUÇÃO A PYTHON (EDITORA IFRN).pdf p.40 trecho 1: 39 INTRODUÇÃO A PYTHON do). É importante destacar que os comentários não são execu- tados pelos programas. Ainda no Programa 5, observe que nas linhas 03 – 05, aparece '''Ada despertou uma admira- ção pelos trabalhos des...
5. score=0.6574 | python_para_desenvolvedores_2ed.pdf p.13 trecho 3: tran. Em termos gerais, a linguagem apresenta muitas similaridades com 1 Página oficial: http://www.python.org/. 2 Endereço na internet da PSF: http://www.python.org/psf/....