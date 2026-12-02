> **Arquivo de uma versão anterior.** Para os 15 gráficos da versão actual e o respectivo código, consultar [a pasta principal](../README.md).

# Gráficos Python do Capítulo IV

Código Python e oito gráficos da monografia sobre o Sistema de Gestão de Estágios do Instituto Superior Dom Bosco. Este material é referido no Apêndice F; as imagens permanecem no corpo do trabalho.

## Conteúdo

- [graficos_capitulo_iv.py](graficos_capitulo_iv.py): gera os oito gráficos a partir dos valores agregados incluídos no próprio código.
- [imagens-png/](imagens-png/): gráficos exportados em PNG a 300 ppp.
- [requirements.txt](requirements.txt): versão da biblioteca utilizada na execução verificada.

O código foi extraído do Apêndice F da versão 10 da monografia. Os dados, as legendas e as instruções de desenho foram conservados. A única adaptação foi criar automaticamente a pasta `imagens-png/`, caso ainda não exista.

## Como reproduzir

Execução verificada com Python 3.12.14 e Matplotlib 3.11.2.

Depois de descarregar ou clonar o repositório, abrir um terminal na pasta `graficos-capitulo-iv-python` e executar:

```sh
python -m pip install -r requirements.txt
python graficos_capitulo_iv.py
```

O programa guarda os oito PNG na pasta `imagens-png/` e apresenta os respectivos nomes no terminal. Uma nova execução substitui esses ficheiros pelos gráficos novamente gerados.

## Correspondência com o trabalho

| Figura do Capítulo IV | Tema | Imagem |
| --- | --- | --- |
| 1 | Distribuição dos estudantes por curso | [PNG](imagens-png/fig_4_1_cursos.png) |
| 2 | Situação dos estudantes face ao estágio curricular | [PNG](imagens-png/fig_4_2_situacao.png) |
| 3 | Percepção do estado do pedido de carta | [PNG](imagens-png/fig_4_3_estado_carta.png) |
| 4 | Acompanhamentos de supervisão recebidos | [PNG](imagens-png/fig_4_4_acompanhamentos.png) |
| 5 | Frequência da orientação recebida depois da supervisão | [PNG](imagens-png/fig_4_5_orientacao.png) |
| 6 | Principais dificuldades no processo de supervisão | [PNG](imagens-png/fig_4_6_dificuldades.png) |
| 7 | Importância média atribuída às funcionalidades | [PNG](imagens-png/fig_4_7_importancia.png) |
| 8 | Indicadores centrais do diagnóstico | [PNG](imagens-png/fig_4_8_indicadores.png) |
