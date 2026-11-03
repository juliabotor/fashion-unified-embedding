# Resultados — run `2026-08-04_v1` (execução 2)

Artefatos leves da execução registrada em [busca_visual_roupas_v2_exec2.ipynb](../notebooks/historico/busca_visual_roupas_v2_exec2.ipynb).
Os números de execuções anteriores ficam em [Histórico de execuções](#histórico-de-execuções);
este arquivo é cumulativo — acrescente, não substitua.
Os pesos (383 MB) e o cache de imagens (611 MB) **não** estão versionados — veja
[Artefatos fora do repositório](#artefatos-fora-do-repositório).

## Configuração

Embedding de 256-d, ResNet50 (ImageNet) + softmax cosseno (NormFace, `scale = 30`) sobre
5 cabeças de atributo e 1 de identidade, seguindo Zhai et al. (2019).
Split por identidade (`GroupShuffleSplit`, `SEED = 42`): 29.819 / 6.377 / 6.348 imagens
e 9.090 / 1.948 / 1.949 peças. Fase A: 5 épocas, backbone congelada, Adam 1e-3.
Fase B: 20 épocas, últimas 30 camadas liberadas, Adam 1e-5.

Melhor checkpoint pelo `val_r_at_1`: **época 19 da fase B** (`val_r_at_1 = 0,8741`) — a
última. A métrica ainda subia quando o treino terminou.

## Retrieval — 6.096 queries, identidades inéditas

| Variante | R@1 | R@5 | R@10 | mAP |
|---|---|---|---|---|
| ResNet50 ImageNet puro (2048-d, sem treino) | 0,2918 | 0,4697 | 0,5495 | 0,1599 |
| **Modelo final (256-d, float32)** | **0,7931** | **0,9457** | **0,9672** | **0,5148** |
| Modelo final binarizado (256 bits) | 0,6911 | 0,8901 | 0,9323 | 0,4326 |

+172% em R@1 e +222% em mAP sobre o baseline, com 8× menos dimensões.
A binarização custa 12,9% de R@1 (mas só 5,9% de R@5) em troca de 32× menos memória.

## Classificação de atributos — conjunto de teste

| Atributo | n | Accuracy | F1-macro |
|---|---|---|---|
| sleeve | 6.340 | 0,9177 | 0,8352 |
| lower_length | 3.812 | 0,9462 | 0,8113 |
| upper_fabric | 6.195 | 0,7801 | 0,4232 |
| upper_pattern | 6.195 | 0,7740 | 0,6725 |
| neckline | 4.045 | 0,6944 | 0,5289 |

O F1-macro baixo de `upper_fabric` contra uma accuracy de 78% reflete as três classes
ultra-raras de tecido, penalizadas pela razão de 370× entre os class weights.

## Coerência de atributos no top-5

Fração das 5 recomendações que compartilham o atributo da consulta.

| Atributo | Modelo final | ResNet50 pura | Δ |
|---|---|---|---|
| lower_length | 0,8694 | 0,8756 | −0,7% |
| upper_fabric | 0,7687 | 0,7600 | +1,1% |
| sleeve | 0,7743 | 0,6734 | +15,0% |
| upper_pattern | 0,6385 | 0,5565 | +14,7% |
| neckline | 0,5712 | 0,5063 | +12,8% |

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `config.json` | Hiperparâmetros e caminhos da run |
| `log.csv` | 25 épocas: losses, accuracies e `val_r_at_1`. As duas fases reiniciam a contagem de `epoch` em 0 |
| `ablacao_retrieval.csv` | Tabela de retrieval acima |
| `classificacao_teste.csv` | Tabela de classificação acima |
| `coerencia_at5.csv` | Tabela de coerência acima |
| `curvas_treino.png` | Curvas de loss, `val_r_at_1` e accuracy por atributo |
| `recomendacoes.png` | Grade qualitativa consulta → top-5 |
| `emb_test.npy` | Embeddings L2-normalizados das 6.348 imagens de teste, `float32`, shape (6348, 256) |
| `emb_test_index.csv` | `img` e `item_id` na mesma ordem das linhas de `emb_test.npy` |

Para recalcular qualquer métrica sem GPU e sem recarregar o modelo:

```python
import numpy as np, pandas as pd
emb = np.load('resultados/emb_test.npy')
idx = pd.read_csv('resultados/emb_test_index.csv')
S = emb @ emb.T                      # matriz de similaridade por cosseno
```

## Artefatos fora do repositório

| Arquivo | Tamanho | Por que não está aqui |
|---|---|---|
| `best.weights.h5` | 383 MB | Acima do limite de 100 MB por arquivo do GitHub. Os pesos ocupam 3× o tamanho do modelo porque o estado do otimizador Adam é salvo junto |
| `img256.tar` | 611 MB | Cache reconstruível: as 42.544 imagens do dataset redimensionadas para 256×256 (célula 8) |
| `splits/*.csv` | — | Reprodutíveis por `GroupShuffleSplit` com `SEED = 42`. Confira 29.819 / 6.377 / 6.348 na célula 7 antes de comparar métricas |

Ambos são baixados pela última célula do notebook. Guarde-os em um Release do GitHub ou
no Drive; sem o `img256.tar` é preciso rebaixar os 6,82 GB do dataset.

## Histórico de execuções

Os artefatos deste diretório são da **execução 2**. A execução 1 rodou o mesmo código com
a mesma seed e teve os artefatos sobrescritos (as duas usaram `RUN_ID = '2026-08-04_v1'`);
seus números sobrevivem apenas nos outputs impressos do notebook anterior, e ficam
registrados aqui para não se perderem.

| | Execução 1 | Execução 2 |
|---|---|---|
| Notebook | `busca_visual_roupas_v2_exec1.ipynb` (commit `cc3505f`) | `busca_visual_roupas_v2_exec2.ipynb` |
| Melhor época (fase B) | 17 | 19 (a última) |
| R@1 | 0,7823 | **0,7931** |
| R@5 | 0,9411 | **0,9457** |
| R@10 | 0,9659 | **0,9672** |
| mAP | 0,5105 | **0,5148** |
| Binarizado R@1 | 0,6800 | **0,6911** |
| sleeve | 0,9181 | 0,9177 |
| neckline | 0,7070 | 0,6944 |
| lower_length | 0,9507 | 0,9462 |
| upper_pattern | 0,7761 | 0,7740 |
| upper_fabric | 0,7716 | 0,7801 |

Mesmo código e mesma seed, resultados diferentes: a causa é o não-determinismo do cuDNN na
GPU, que `tf.keras.utils.set_random_seed` não elimina. A dispersão de ~1 ponto em R@1 é
pequena diante dos +50 pontos sobre o baseline, e nenhuma conclusão do trabalho muda — mas
**não misture números das duas execuções numa mesma tabela do TCC**.

Para a próxima execução: mude o `RUN_ID` na célula 1 antes de treinar, e acrescente uma
coluna a esta tabela em vez de sobrescrever as existentes.
