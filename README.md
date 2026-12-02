# SGSDB evidências

Material complementar da monografia de 2026 sobre o Sistema de Gestão de Estágios do Instituto Superior Dom Bosco.

O repositório reúne os dez modelos UML, os códigos PlantUML e as imagens em SVG e PNG, o arquivo completo das 33 capturas dos testes funcionais e os oito gráficos do Capítulo IV, com o respectivo código Python. O trabalho remete para este material nos apêndices dedicados aos diagramas, às evidências dos testes e aos gráficos.

- [Consultar as evidências dos testes e a correspondência com as figuras do trabalho](evidencias-testes-funcionais/).
- [Abrir as 33 capturas originais](evidencias-testes-funcionais/capturas-de-ecra/).
- [Consultar o manifesto e os hashes dos ficheiros](evidencias-testes-funcionais/manifesto.csv).

- [Consultar os gráficos, o código Python e as instruções de reprodução](graficos-capitulo-iv-python/).

## Consultar os diagramas

| Nº | Diagrama | Código UML | Imagem vectorial | Imagem PNG |
|---|---|---|---|---|
| 01 | Arquitectura do sistema | [PlantUML](diagramas-uml-fontes-plantuml/01-arquitectura.puml) | [SVG](diagramas-uml-imagens-svg/01-arquitectura.svg) | [PNG](diagramas-uml-imagens-png/01-arquitectura.png) |
| 02 | Casos de uso — Cartas e documentos | [PlantUML](diagramas-uml-fontes-plantuml/02-casos-uso-cartas.puml) | [SVG](diagramas-uml-imagens-svg/02-casos-uso-cartas.svg) | [PNG](diagramas-uml-imagens-png/02-casos-uso-cartas.png) |
| 03 | Casos de uso — Supervisão | [PlantUML](diagramas-uml-fontes-plantuml/03-casos-uso-supervisao.puml) | [SVG](diagramas-uml-imagens-svg/03-casos-uso-supervisao.svg) | [PNG](diagramas-uml-imagens-png/03-casos-uso-supervisao.png) |
| 04 | Diagrama de classes | [PlantUML](diagramas-uml-fontes-plantuml/04-classes.puml) | [SVG](diagramas-uml-imagens-svg/04-classes.svg) | [PNG](diagramas-uml-imagens-png/04-classes.png) |
| 05 | Estados do pedido de carta | [PlantUML](diagramas-uml-fontes-plantuml/05-estados-carta.puml) | [SVG](diagramas-uml-imagens-svg/05-estados-carta.svg) | [PNG](diagramas-uml-imagens-png/05-estados-carta.png) |
| 06 | Estados da marcação e da visita | [PlantUML](diagramas-uml-fontes-plantuml/06-estados-supervisao.puml) | [SVG](diagramas-uml-imagens-svg/06-estados-supervisao.svg) | [PNG](diagramas-uml-imagens-png/06-estados-supervisao.png) |
| 07 | Actividades do pedido de carta | [PlantUML](diagramas-uml-fontes-plantuml/07-actividades-carta.puml) | [SVG](diagramas-uml-imagens-svg/07-actividades-carta.svg) | [PNG](diagramas-uml-imagens-png/07-actividades-carta.png) |
| 08 | Actividades da supervisão | [PlantUML](diagramas-uml-fontes-plantuml/08-actividades-supervisao.puml) | [SVG](diagramas-uml-imagens-svg/08-actividades-supervisao.svg) | [PNG](diagramas-uml-imagens-png/08-actividades-supervisao.png) |
| 09 | Sequência do pedido de carta | [PlantUML](diagramas-uml-fontes-plantuml/09-sequencia-carta.puml) | [SVG](diagramas-uml-imagens-svg/09-sequencia-carta.svg) | [PNG](diagramas-uml-imagens-png/09-sequencia-carta.png) |
| 10 | Sequência das operações de supervisão | [PlantUML](diagramas-uml-fontes-plantuml/10-sequencia-supervisao.puml) | [SVG](diagramas-uml-imagens-svg/10-sequencia-supervisao.svg) | [PNG](diagramas-uml-imagens-png/10-sequencia-supervisao.png) |

## Organização

| Pasta | Tipo de conteúdo |
|---|---|
| [diagramas-uml-fontes-plantuml](diagramas-uml-fontes-plantuml/) | Códigos editáveis dos dez diagramas, em ficheiros PlantUML (`.puml`). |
| [diagramas-uml-imagens-svg](diagramas-uml-imagens-svg/) | Imagens vectoriais dos dez diagramas, em formato SVG. |
| [diagramas-uml-imagens-png](diagramas-uml-imagens-png/) | Imagens dos dez diagramas, em formato PNG. |
| [evidencias-testes-funcionais](evidencias-testes-funcionais/) | Índice, correspondência com a monografia e manifesto das evidências dos testes funcionais. |
| [evidencias-testes-funcionais/capturas-de-ecra](evidencias-testes-funcionais/capturas-de-ecra/) | As 33 capturas de ecrã originais dos testes funcionais, em PNG. |
| [graficos-capitulo-iv-python](graficos-capitulo-iv-python/) | Código Python, dependências e instruções para reproduzir os gráficos do Capítulo IV. |
| [graficos-capitulo-iv-python/imagens-png](graficos-capitulo-iv-python/imagens-png/) | Os oito gráficos do Capítulo IV, exportados em PNG a 300 ppp. |

Os três ficheiros com o mesmo nome representam o mesmo diagrama. Para consultar o código, abrir a ligação PlantUML; para ver a imagem, abrir SVG ou PNG.

## Reprodução das imagens

Com Java e o compilador PlantUML instalados, executar a partir da raiz deste repositório:

```sh
java -jar plantuml.jar -tsvg -o ../diagramas-uml-imagens-svg diagramas-uml-fontes-plantuml/*.puml
java -jar plantuml.jar -tpng -o ../diagramas-uml-imagens-png diagramas-uml-fontes-plantuml/*.puml
```

Os diagramas descrevem os fluxos e entidades principais do protótipo. As capturas apresentam os cenários de demonstração documentados na monografia.

As pastas anteriormente chamadas `uml`, `svg`, `png`, `evidencias-testes` e `graficos-python` receberam os nomes descritivos apresentados acima. As subpastas `capturas` e `figs` passaram a chamar-se `capturas-de-ecra` e `imagens-png`, respectivamente. As ligações e instruções deste repositório acompanham os novos nomes; as imagens e os códigos PlantUML conservam o conteúdo original.

As referências aos caminhos antigos podem ser consultadas na [versão anterior à reorganização](https://github.com/EduardoJr10/SWAGEISDB-Evidencias/tree/b65346b8d5ff23e7e21ca0235301042af46b04e9).
