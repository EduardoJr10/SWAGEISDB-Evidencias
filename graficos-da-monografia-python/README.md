# Gráficos da monografia e código Python

Conjunto correspondente à versão 35 do trabalho: **14 gráficos do Capítulo IV (Figuras 2 a 15) e a Figura D1 do Apêndice D**, num total de 15 gráficos. O mapa, o código QR e as capturas da interface não são gráficos estatísticos.

## Conteúdo

| Pasta ou ficheiro | Conteúdo |
|---|---|
| [imagens-originais-da-monografia](imagens-originais-da-monografia/) | Os 15 PNG extraídos do Word, sem alteração dos bytes, e um manifesto SHA-256. |
| [imagens-geradas-python](imagens-geradas-python/) | Os 15 PNG reproduzidos pelo programa Python, a 300 ppp, e um manifesto de geração. |
| [dados-graficos.json](dados-graficos.json) | Valores agregados, categorias, bases de cálculo, títulos e correspondência com a monografia. |
| [gerar_graficos.py](gerar_graficos.py) | Código Matplotlib criado para reproduzir os 15 gráficos a partir dos dados agregados. |
| [requirements.txt](requirements.txt) | Dependência de reprodução. |
| [historico-oito-graficos](historico-oito-graficos/) | Código e oito gráficos publicados para uma versão anterior do trabalho. |

As imagens originais são a referência visual exacta do documento. As imagens geradas mantêm as categorias, os valores, as percentagens, a orientação e os destaques relevantes; a tipografia e a geometria podem diferir da exportação original. Os gráficos já inseridos no Word não foram substituídos.

## Reprodução

Usar Python 3.12 ou posterior. Execução verificada com Python 3.12.14 e Matplotlib 3.11.2. Abrir um terminal nesta pasta e executar:

```sh
python -m pip install -r requirements.txt
python gerar_graficos.py
```

O programa grava apenas em `imagens-geradas-python/`; as imagens originais permanecem preservadas. Para escolher outra saída:

```sh
python gerar_graficos.py --output-dir outra-pasta
```

## Correspondência com o trabalho

| Figura | Tema | Original do Word | Reprodução Python |
|---|---|---|---|
| 2 | Distribuição dos estudantes por curso | [PNG](imagens-originais-da-monografia/figura-02-distribuicao-por-curso.png) | [PNG](imagens-geradas-python/figura-02-distribuicao-por-curso.png) |
| 3 | Situação dos estudantes face ao estágio curricular | [PNG](imagens-originais-da-monografia/figura-03-situacao-face-ao-estagio.png) | [PNG](imagens-geradas-python/figura-03-situacao-face-ao-estagio.png) |
| 4 | Disponibilização de documentos relacionados com o estágio na plataforma (n = 41) | [PNG](imagens-originais-da-monografia/figura-04-disponibilizacao-de-documentos.png) | [PNG](imagens-geradas-python/figura-04-disponibilizacao-de-documentos.png) |
| 5 | Forma de acesso preferida aos documentos (n = 41) | [PNG](imagens-originais-da-monografia/figura-05-forma-de-acesso-aos-documentos.png) | [PNG](imagens-geradas-python/figura-05-forma-de-acesso-aos-documentos.png) |
| 6 | Meios através dos quais os estudantes obtiveram informações para iniciar o estágio | [PNG](imagens-originais-da-monografia/figura-06-informacao-para-iniciar-o-estagio.png) | [PNG](imagens-geradas-python/figura-06-informacao-para-iniciar-o-estagio.png) |
| 7 | Percepção do estado do pedido de carta (n = 32) | [PNG](imagens-originais-da-monografia/figura-07-estado-do-pedido-de-carta.png) | [PNG](imagens-geradas-python/figura-07-estado-do-pedido-de-carta.png) |
| 8 | Forma como os estudantes souberam que a carta estava pronta (n = 32) | [PNG](imagens-originais-da-monografia/figura-08-como-souberam-que-a-carta-estava-pronta.png) | [PNG](imagens-geradas-python/figura-08-como-souberam-que-a-carta-estava-pronta.png) |
| 9 | Contactos ou deslocações para saber se a carta estava pronta (n = 32) | [PNG](imagens-originais-da-monografia/figura-09-contactos-ou-deslocacoes-pela-carta.png) | [PNG](imagens-geradas-python/figura-09-contactos-ou-deslocacoes-pela-carta.png) |
| 10 | Acompanhamentos de supervisão recebidos | [PNG](imagens-originais-da-monografia/figura-10-acompanhamentos-recebidos.png) | [PNG](imagens-geradas-python/figura-10-acompanhamentos-recebidos.png) |
| 11 | Forma como os estudantes recebem informação sobre a supervisão (n = 41) | [PNG](imagens-originais-da-monografia/figura-11-informacao-sobre-a-supervisao.png) | [PNG](imagens-geradas-python/figura-11-informacao-sobre-a-supervisao.png) |
| 12 | Facilidade em saber quando ocorre a supervisão (n = 41) | [PNG](imagens-originais-da-monografia/figura-12-facilidade-em-saber-a-data-de-supervisao.png) | [PNG](imagens-geradas-python/figura-12-facilidade-em-saber-a-data-de-supervisao.png) |
| 13 | Frequência da orientação recebida depois da supervisão | [PNG](imagens-originais-da-monografia/figura-13-frequencia-da-orientacao.png) | [PNG](imagens-geradas-python/figura-13-frequencia-da-orientacao.png) |
| 14 | Principais dificuldades no processo de supervisão | [PNG](imagens-originais-da-monografia/figura-14-dificuldades-na-supervisao.png) | [PNG](imagens-geradas-python/figura-14-dificuldades-na-supervisao.png) |
| 15 | Importância média atribuída às funcionalidades (escala 1 a 5) | [PNG](imagens-originais-da-monografia/figura-15-importancia-das-funcionalidades.png) | [PNG](imagens-geradas-python/figura-15-importancia-das-funcionalidades.png) |
| D1 | Documentos que os estudantes gostariam de encontrar na plataforma (n = 41) | [PNG](imagens-originais-da-monografia/figura-D1-documentos-pretendidos.png) | [PNG](imagens-geradas-python/figura-D1-documentos-pretendidos.png) |

## Dados e limites

Os valores foram transcritos dos gráficos, tabelas e texto da monografia e conferidos visualmente. Publicam-se apenas agregados; não se publicam questionários individuais. As percentagens usam as bases 41 ou 32 indicadas em cada figura, com arredondamento decimal convencional a uma casa (por exemplo, 2/32 = 6,3%). As médias da Figura 15 mantêm as duas casas publicadas.

Na Figura 6 existem 42 menções de 41 respondentes, por se tratar de resposta múltipla. A Figura D1 também admite várias escolhas. Nessas figuras, as percentagens não devem ser normalizadas para somar 100%. A Figura 9 reúne contactos e deslocações na mesma pergunta; não mede exclusivamente deslocações físicas.

O código Python foi criado para esta publicação; as imagens originais foram extraídas do Word. Os manifestos permitem verificar a integridade de cada conjunto.
