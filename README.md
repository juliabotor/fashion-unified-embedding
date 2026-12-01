# Embedding Unificado Multitarefa para Busca Visual de Roupas Similares

Trabalho de Conclusão de Curso — Graduação em Ciência da Computação, CESAR School, 2026.

- **Autora:** Júlia Boto Rodrigues
- **Orientadora:** Prof.ª Laura Pacífico

## Resumo

Um único vetor de 256 dimensões, normalizado em L2, é treinado para duas tarefas ao mesmo tempo:
classificar atributos de vestuário e recuperar peças visualmente similares. A rede é uma ResNet50
pré-treinada na ImageNet, seguida de um embedding linear de 256 dimensões e de 6 cabeças de softmax
cosseno escalado (NormFace): 5 de atributos (tipo de manga, decote, comprimento inferior, estampa e
tecido) e 1 de identidade da peça, seguindo a estratégia de Zhai et al. (2019). A busca é a
similaridade de cosseno sobre o mesmo embedding, sem rede separada de métrica. A base é o
DeepFashion-MultiModal, e a divisão em treino, validação e teste é feita por peça (`item_id`), e não
por imagem.

## Comece por aqui

### ➡️ [`notebooks/final/modelo_final_v2_exec2.ipynb`](notebooks/final/modelo_final_v2_exec2.ipynb)

É o notebook do modelo final (versão **v2, execução 2**), com as saídas salvas. As métricas de
recuperação corrigidas (mAP) estão em
[`notebooks/final/recalculo_map_e_verificacoes.ipynb`](notebooks/final/recalculo_map_e_verificacoes.ipynb).

## Resultados finais

Avaliação no conjunto de teste, com 6.096 consultas (peças com pelo menos 2 vistas), em peças
inéditas.

| Representação | Recall@1 | Recall@5 | mAP |
|---|---|---|---|
| **Embedding unificado (256-d, float32)** | **0,793** | **0,946** | **0,715** |
| ResNet50 sem ajuste (ImageNet, 2.048-d) | 0,292 | 0,470 | ver tabela de detalhes |

O mAP de 0,715 (0,7149) é o valor **corrigido**, do notebook de recálculo. O notebook original imprime
0,5148 para o mesmo modelo, por um erro de cálculo descrito abaixo.

### Detalhes e fontes

Os valores abaixo são copiados das saídas salvas. Quando a mesma métrica aparece em duas fontes, os
dois valores são mostrados, e eles vêm de execuções diferentes do cálculo.

| Representação | R@1 | R@5 | R@10 | mAP | Fonte |
|---|---|---|---|---|---|
| Embedding 256-d float32 | 0,7931 | 0,9457 | 0,9672 | 0,5148 (com o erro) | `modelo_final_v2_exec2.ipynb` |
| Embedding 256-d float32 | 0,7931 | 0,9457 | 0,9672 | **0,7149** (corrigido) | `recalculo_map_e_verificacoes.ipynb` |
| Binarizado (256 bits) | 0,6911 | 0,8901 | 0,9323 | 0,4326 (com o erro) | `modelo_final_v2_exec2.ipynb` |
| Binarizado (256 bits) | 0,6908 | 0,8889 | 0,9319 | 0,6003 (corrigido) | `recalculo_map_e_verificacoes.ipynb` |
| ResNet50 sem ajuste | 0,2918 | 0,4697 | 0,5495 | 0,1599 (com o erro) | `modelo_final_v2_exec2.ipynb` |
| ResNet50 sem ajuste | 0,2922 | 0,4700 | 0,5492 | 0,2226 (corrigido) | `recalculo_map_e_verificacoes.ipynb` |

A binarização é o sinal do embedding (limiar em zero), com 32 vezes menos memória de índice. Ela é
reportada como linha separada e não substitui o resultado em float32.

**Sobre o mAP.** No cálculo original, a própria imagem de consulta entrava como item relevante no fim
do ranking, o que reduzia a precisão média (AP). A correção é o parâmetro `fix=True` de
`retrieval_metrics`, em [`scripts/recalculo_map.py`](scripts/recalculo_map.py). O Recall@k não muda com
a correção.

### Classificação de atributos (teste, modelo final)

| Atributo | n | Acurácia | F1-macro | Recall médio |
|---|---|---|---|---|
| Tipo de manga | 6.340 | 0,9177 | 0,8352 | 0,836 |
| Decote | 4.045 | 0,6944 | 0,5289 | 0,564 |
| Comprimento inferior | 3.812 | 0,9462 | 0,8113 | 0,840 |
| Estampa | 6.195 | 0,7740 | 0,6725 | 0,707 |
| Tecido | 6.195 | 0,7801 | 0,4232 | 0,494 |

Acurácia e F1-macro vêm da tabela final impressa no notebook e de
[`resultados/classificacao_teste.csv`](resultados/classificacao_teste.csv). O recall médio é a média
macro do relatório de classificação do mesmo notebook (3 casas decimais).

### Dados

42.544 imagens de 12.987 peças (média de 3,28 fotos por peça). Divisão por peça com
`GroupShuffleSplit` (semente 42):

| Partição | Imagens | Peças |
|---|---|---|
| Treino | 29.819 | 9.090 |
| Validação | 6.377 | 1.948 |
| Teste | 6.348 | 1.949 |

## Histórico de experimentos

Cada notebook é uma reescrita completa do pipeline (dados → modelo → treino → avaliação → demo). Todos
foram mantidos, porque os notebooks mais novos comparam seus resultados com os anteriores. O R@1 abaixo
é o de 256-d (512-d na v3) em 6.096 consultas, exceto onde indicado.

| Notebook | O que mudou | R@1 e fonte |
|---|---|---|
| [`01_v2_execucao1`](notebooks/experimentos/01_v2_execucao1.ipynb) | Primeira execução do modelo com divisão por peça (ResNet50, GAP, 256-d, 6 cabeças NormFace). | 0,7823 (impresso no notebook) |
| [`modelo_final_v2_exec2`](notebooks/final/modelo_final_v2_exec2.ipynb) | **Modelo final.** Mesmo código e semente da execução 1; a diferença entre execuções vem do não determinismo da GPU. | 0,7931 (impresso no notebook; recálculo: 0,7931) |
| [`02_v3`](notebooks/experimentos/02_v3.ipynb) | Cinco mudanças simultâneas (backbone EfficientNetV2-S, embedding de 512 dimensões, augmentação forte, SupCon e fração de descongelamento). Regrediu e não permitiu atribuir causa. | 0,6994 (impresso; sem o filtro de peças com ≥ 2 vistas). 0,7283 (recálculo, embeddings salvos de 512-d) |
| [`03_v4`](notebooks/experimentos/03_v4.ipynb) | Corrige a medição (filtro de ≥ 2 vistas, pré-processamento por backbone) e põe cada mudança da v3 atrás de uma flag. Inclui `CW_CLIP` e descongelamento de 25%. | 0,7613 (recálculo, embeddings salvos; o notebook não tem saídas) |
| [`04_v5`](notebooks/experimentos/04_v5.ipynb) | ArcFace, PK-sampling com SupCon, TTA, re-ranking k-reciprocal, SWA, warmup com cosine decay e Consumer-to-Shop, todos atrás de flags. | 0,7790 (recálculo, run `v5_base`; o notebook não tem saídas; o histórico da v7 registra TTA ligado nessa medição) |
| [`05_v6`](notebooks/experimentos/05_v6.ipynb) | Perfis de ablação (`base`, `arcface`, `gem`, `metric`, `completo`), GeM pooling, label smoothing e LR por grupo. | `v6_base`: 0,7564 (recálculo). `v6_completo`: 0,8159 (recálculo, com TTA; ver abaixo) |
| [`05b_v6_com_saidas`](notebooks/experimentos/05b_v6_com_saidas.ipynb) | Cópia do v6 com as saídas salvas (perfil `base`). | 0,7531 (impresso). O `v6_output.ipynb` imprime 0,7531 porque restaurou os pesos do v7 (nome do zip) |
| [`06_v7`](notebooks/experimentos/06_v7.ipynb) | Diagnóstico da queda de `upper_fabric` a partir da v5 e perfis de correção. | 0,7531 (recálculo, run `v7_base`; o notebook não tem saídas) |

Nota sobre a linha do v6: `v6_base`: R@1 0,7564 (recálculo). O `v6_output.ipynb` imprime 0,7531
porque restaurou os pesos do v7 (nome do zip).

### Por que o modelo final é o v2 execução 2

O `v6_completo` (ArcFace, GeM, SupCon, label smoothing, SWA e TTA) teve R@1 de 0,8159 no recálculo,
mas esse valor foi medido com espelhamento no teste (TTA, ligado no perfil `completo`), ao contrário do
modelo final. Segundo a autora, a classificação degradou nessa configuração (acurácia de tecido 0,2701
e de decote 0,3787). Esses dois valores foram informados pela autora a partir da execução no Colab, e a
saída dessa execução não está neste repositório. O objetivo do trabalho é **um único embedding que
sirva às duas tarefas**, e por isso o modelo final é a configuração que mantém a classificação e a
recuperação ao mesmo tempo.

## Limitações

- **Variantes de cor entre treino e teste.** A identidade da peça é o `item_id` com o sufixo de cor
  (`-01`, `-02`). 984 das 1.949 peças de teste (50,5%) têm uma variante de cor do mesmo modelo no
  treinamento (notebook de recálculo). No mesmo notebook, 13,6% dos erros de top-1 devolvem uma
  variante, e o R@1 contando a variante como acerto seria 0,8212. Isto é apenas reportado: o código da
  verificação está em [`scripts/verificacao_sufixos.py`](scripts/verificacao_sufixos.py).
- Cada configuração foi treinada poucas vezes. A variação entre as duas execuções da v2 foi de cerca de
  1 ponto percentual de R@1.

## Estrutura do repositório

```
README.md
notebooks/
  final/
    modelo_final_v2_exec2.ipynb            notebook do modelo final (com saídas)
    recalculo_map_e_verificacoes.ipynb     mAP corrigido, binarização, baseline, verificação de variantes
  experimentos/
    01_v2_execucao1.ipynb                  v2, execução 1
    02_v3.ipynb … 06_v7.ipynb              versões seguintes (05b: v6 com saídas)
scripts/
  recalculo_map.py                         código decodificado do notebook de recálculo (célula 4)
  verificacao_sufixos.py                   idem (célula 5)
  recalculo_baseline_resnet50.py           idem (célula 12)
resultados/                                artefatos leves da execução 2 (README próprio)
```

Os scripts em `scripts/` são cópias legíveis do código que, no notebook de recálculo, está codificado
em base64. O notebook não foi alterado.

## Como rodar

O projeto é uma sequência de notebooks independentes para **Google Colab com GPU** (testado em uma
T4, plano gratuito).

1. Abra `notebooks/final/modelo_final_v2_exec2.ipynb` no Colab e escolha o runtime com GPU.
2. Execute as células na ordem. A célula 0 confere o ambiente (a execução registrada usou
   TensorFlow 2.20 e Keras 3.13). Mude o `RUN_ID` a cada nova execução.
3. Dependências: TensorFlow/Keras 3 e scikit-learn, matplotlib, Pillow e psutil (já presentes no
   Colab), além de `gdown` e `gradio` (instalados por `!pip install` no próprio notebook).
4. O notebook trabalha em modo local (`/content/tcc_moda_local`) e gera um zip para download com
   `salvar_progresso()`.

**Dados.** Este repositório **não inclui as imagens da base**. Os notebooks as baixam com `gdown` a
partir de links públicos, mas quem quiser reproduzir deve obter o DeepFashion-MultiModal na fonte
oficial (https://github.com/yumingj/DeepFashion-MultiModal) e aceitar a licença dos autores.

**Arquivos que não estão no repositório:**

- pesos treinados (`best.weights.h5`, cerca de 383 MB);
- cache de imagens redimensionadas (`img256.tar`, cerca de 611 MB);
- `map_fix.zip` (embeddings de teste de cada run, cerca de 48 MB), usado pelo notebook de recálculo,
  que também depende do `img256.tar`.

## Base de dados e licença

O trabalho usa o DeepFashion-MultiModal (Jiang et al., 2022, publicado com o Text2Human), derivado do
DeepFashion (Liu et al., 2016, MMLab/CUHK). Imagens do DeepFashion aparecem neste repositório apenas
como **exemplos de resultado, para fins acadêmicos**. A base não é redistribuída: quem quiser
reproduzir deve baixá-la da fonte oficial, aceitando a licença dos autores.

- LIU, Ziwei et al. DeepFashion: powering robust clothes recognition and retrieval with rich
  annotations. CVPR, 2016.
- ZHAI, Andrew et al. Learning a unified embedding for visual search at Pinterest. KDD, 2019.

## Nota sobre o desenvolvimento

O código foi desenvolvido com o apoio do assistente Claude (Anthropic).
