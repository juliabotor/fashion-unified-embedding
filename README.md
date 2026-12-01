# Embedding Unificado Multitarefa para Busca Visual de Roupas Similares: um único vetor para classificar atributos e recuperar peças

Um único embedding de 256 dimensões é treinado para classificar atributos de vestuário e, ao mesmo tempo, buscar peças visualmente similares por cosseno.

Trabalho de Conclusão de Curso — Ciência da Computação, CESAR School, 2026.
**Autora:** Júlia Boto Rodrigues · **Orientadora:** Prof.ª Laura Pacífico

## Comece por aqui

- Modelo final (v2, execução 2): [`notebooks/historico/busca_visual_roupas_v2_exec2.ipynb`](notebooks/historico/busca_visual_roupas_v2_exec2.ipynb)
- Recálculo do mAP: [`notebooks/execucoes/tcc_recalculo_map_e_verificacoes.ipynb`](notebooks/execucoes/tcc_recalculo_map_e_verificacoes.ipynb)

## Ideia em uma frase

Uma ResNet50 aprende um **embedding de 256 dimensões** em que fotos da mesma peça (frente,
lado, costas) ficam próximas por cosseno. A busca é um k-NN nesse espaço. O treino usa
classificação com softmax cosseno sobre a identidade da peça e sobre 5 atributos visuais,
dispensando triplet loss — o mesmo argumento de Zhai et al.

```
ResNet50 (ImageNet) → GAP → BN → Dropout(0.3) → Dense(256, linear) → L2-norm
                                                     └→ 6 × CosineHead (s = 30)
   sleeve · neckline · lower_length · upper_pattern · upper_fabric · identity (9.090)
```

## Resultados

Retrieval sobre 6.096 consultas do conjunto de teste (peças com pelo menos 2 vistas).

| Representação | Recall@1 | Recall@5 | mAP |
|---|---|---|---|
| **Embedding unificado (256-d, float32)** | **0,7931** | **0,9457** | **0,7149** |
| Embedding binarizado (256 bits) | 0,6908 | 0,8889 | 0,6003 |
| ResNet50 sem ajuste (ImageNet, 2.048-d) | 0,2922 | 0,4700 | 0,2226 |

Valores do notebook de recálculo. O notebook original imprime um mAP menor (0,5148) por um erro
no cálculo, em que a imagem de consulta contava como relevante; a correção está em
[`scripts/recalculo_map.py`](scripts/recalculo_map.py) e não altera o Recall@k.

Classificação de atributos no teste (modelo final):

| Atributo | n | Acurácia | F1-macro | Recall médio |
|---|---|---|---|---|
| Tipo de manga | 6.340 | 0,9177 | 0,8352 | 0,836 |
| Decote | 4.045 | 0,6944 | 0,5289 | 0,564 |
| Comprimento inferior | 3.812 | 0,9462 | 0,8113 | 0,840 |
| Estampa | 6.195 | 0,7740 | 0,6725 | 0,707 |
| Tecido | 6.195 | 0,7801 | 0,4232 | 0,494 |

Acurácia e F1-macro vêm da tabela final impressa em
`historico/busca_visual_roupas_v2_exec2.ipynb` e de
[`resultados/classificacao_teste.csv`](resultados/classificacao_teste.csv). O recall médio é a
média macro do relatório de classificação do mesmo notebook (3 casas decimais).

## Por que o modelo final é o v2 exec. 2

O `v6 completo` (ArcFace, GeM, SupCon, label smoothing, SWA e TTA) teve R@1 de 0,8159, mas esse
valor foi medido com espelhamento no teste (TTA, `TTA=True` na saída do notebook), ao contrário do
modelo final. A classificação degradou nessa configuração: acurácia de tecido 0,2701 e de decote
0,3787 (saída de `execucoes/busca_visual_roupas_v6_completo_outputs.ipynb`). O objetivo do
trabalho é **um único embedding que sirva às duas tarefas**, e por isso o modelo final é a
configuração que mantém a classificação e a recuperação ao mesmo tempo.

## Histórico de experimentos

| Notebook | O que mudou | R@1 |
|---|---|---|
| `v2_exec1` | Primeira execução com divisão por peça (ResNet50, GAP, 256-d, cabeças NormFace). | 0,7823 |
| `v2_exec2` (final) | Mesmo código e semente da execução 1. | 0,7931 |
| `v3` | Cinco mudanças de uma vez (EfficientNetV2-S, 512-d, augmentação forte, SupCon, descongelamento); regrediu. Métrica sem o filtro de ≥ 2 vistas. | 0,6994 |
| `v4` | Corrige a medição e põe cada mudança atrás de uma flag. | 0,7613 |
| `v5` | ArcFace, SupCon com PK-sampling, TTA, re-ranking, SWA e Consumer-to-Shop (com TTA ligado). | 0,7790 |
| `v6` perfil `base` | Mesma configuração da v5 sem o limite aplicado ao cosseno; os recursos novos do notebook ficam desligados neste perfil. | 0,7564 |
| `v6` perfil `completo` | ArcFace, GeM, SupCon, label smoothing, SWA e TTA ligados (com TTA). | 0,8159 |
| `v7` | Diagnóstico da queda de `upper_fabric` a partir da v5. | 0,7531 |

## Limitações

- 984 das 1.949 peças de teste (50,5%) têm uma variante de cor no treinamento.
- Poucas execuções por configuração (variação de cerca de 1 ponto de R@1).

## Estrutura do repositório

```
├── notebooks/
│   ├── busca_visual_roupas_v7.ipynb   v7 (sem saídas)
│   ├── historico/                     v2 (exec. 1 e 2), v3, v4, v5, v6
│   └── execucoes/                     notebooks baixados do Colab, com as saídas salvas
├── scripts/                           código do notebook de recálculo, decodificado do base64
│   ├── recalculo_map.py               Recall@k e mAP corrigido (fix=True)
│   ├── verificacao_sufixos.py         variantes de cor entre treino e teste
│   └── recalculo_baseline_resnet50.py baseline ResNet50 com e sem a correção
└── resultados/                        artefatos leves da v2 exec. 2 — ver o README da pasta
    ├── log.csv, config.json
    ├── ablacao_retrieval.csv, classificacao_teste.csv, coerencia_at5.csv
    ├── curvas_treino.png, recomendacoes.png
    ├── matrizes_confusao.png / .txt   manga, estampa e tecido
    └── emb_test.npy + emb_test_index.csv   embeddings do teste (6348 × 256)
```

## Dataset e licença

O trabalho usa o **DeepFashion-MultiModal** (Jiang et al., 2022, publicado com o Text2Human),
derivado do DeepFashion (Liu et al., 2016, MMLab/CUHK): 42.544 imagens de 12.987 peças (média de
3,28 vistas por peça), divididas por peça em 29.819 / 6.377 / 6.348 imagens (9.090 / 1.948 / 1.949
peças). Este repositório **não inclui as imagens da base**; imagens do DeepFashion aparecem apenas
como exemplos de resultado, para fins acadêmicos. Quem quiser reproduzir deve baixar a base da fonte
oficial (https://github.com/yumingj/DeepFashion-MultiModal), aceitando a licença dos autores.

## Como executar

1. Abra [`notebooks/historico/busca_visual_roupas_v2_exec2.ipynb`](notebooks/historico/busca_visual_roupas_v2_exec2.ipynb)
   no Google Colab com GPU (T4).
2. Execute todas as células.

Para reexplorar os resultados **sem GPU**, use os embeddings versionados:

```python
import numpy as np, pandas as pd
emb = np.load('resultados/emb_test.npy')          # (6348, 256), L2-normalizado
idx = pd.read_csv('resultados/emb_test_index.csv') # img, item_id
S = emb @ emb.T                                    # similaridade por cosseno
```

Pesos treinados, caches de imagens e os embeddings usados no recálculo (`map_fix.zip`) são grandes
e não estão no repositório.

## Nota sobre o desenvolvimento

O código foi desenvolvido com o apoio do assistente Claude (Anthropic).
