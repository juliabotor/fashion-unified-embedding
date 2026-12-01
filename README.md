# Embedding Unificado Multitarefa para Busca Visual de Roupas Similares: um único vetor para classificar atributos e recuperar peças

Ferramenta de visão computacional para **buscar peças de roupa visualmente similares** a
partir de uma foto, inspirada na busca visual do Pinterest (Zhai et al., 2019).

Projeto de pesquisa de TCC — Ciência da Computação, CESAR School (Recife), 2026.
**Autora:** Júlia Boto Rodrigues · **Orientadora:** Laura Alves Pacífico

---

## Comece por aqui

### ➡️ [`notebooks/historico/busca_visual_roupas_v2_exec2.ipynb`](notebooks/historico/busca_visual_roupas_v2_exec2.ipynb)

É o notebook do modelo final (**v2, execução 2**), com as saídas salvas. As métricas de
recuperação corrigidas (mAP) estão em
[`notebooks/execucoes/tcc_recalculo_map_e_verificacoes.ipynb`](notebooks/execucoes/tcc_recalculo_map_e_verificacoes.ipynb).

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

### Modelo final (v2, execução 2)

Retrieval sobre **6.096 consultas** (peças com pelo menos 2 vistas) do conjunto de teste.
Baseline: ResNet50 ImageNet sem treino.

| Representação | Recall@1 | Recall@5 | mAP |
|---|---|---|---|
| **Embedding unificado (256-d, float32)** | **0,793** | **0,946** | **0,715** |
| ResNet50 sem ajuste (ImageNet, 2.048-d) | 0,292 | 0,470 | ver tabela de detalhes |

O mAP de 0,715 (0,7149) é o valor **corrigido**, do notebook de recálculo. O notebook original
imprime 0,5148 para o mesmo modelo, por um erro de cálculo descrito abaixo.

**Detalhes e fontes.** Os valores abaixo são copiados das saídas salvas. Quando a mesma métrica
aparece em duas fontes, os dois valores são mostrados, e eles vêm de execuções diferentes do
cálculo.

| Representação | R@1 | R@5 | R@10 | mAP | Fonte |
|---|---|---|---|---|---|
| Embedding 256-d float32 | 0,7931 | 0,9457 | 0,9672 | 0,5148 (com o erro) | `historico/busca_visual_roupas_v2_exec2.ipynb` |
| Embedding 256-d float32 | 0,7931 | 0,9457 | 0,9672 | **0,7149** (corrigido) | `execucoes/tcc_recalculo_map_e_verificacoes.ipynb` |
| Binarizado (256 bits) | 0,6911 | 0,8901 | 0,9323 | 0,4326 (com o erro) | `historico/busca_visual_roupas_v2_exec2.ipynb` |
| Binarizado (256 bits) | 0,6908 | 0,8889 | 0,9319 | 0,6003 (corrigido) | `execucoes/tcc_recalculo_map_e_verificacoes.ipynb` |
| ResNet50 sem ajuste | 0,2918 | 0,4697 | 0,5495 | 0,1599 (com o erro) | `historico/busca_visual_roupas_v2_exec2.ipynb` |
| ResNet50 sem ajuste | 0,2922 | 0,4700 | 0,5492 | 0,2226 (corrigido) | `execucoes/tcc_recalculo_map_e_verificacoes.ipynb` |

A binarização é o sinal do embedding (limiar em zero), com 32× menos memória de índice. Ela é
reportada como linha separada e não substitui o resultado em float32.

**Sobre o mAP.** No cálculo original, a própria imagem de consulta entrava como item relevante
no fim do ranking, o que reduzia a precisão média (AP). A correção é o parâmetro `fix=True` de
`retrieval_metrics`, em [`scripts/recalculo_map.py`](scripts/recalculo_map.py). O Recall@k não
muda com a correção.

**Classificação de atributos** (teste, modelo final):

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

O notebook [`execucoes/busca_visual_roupas_v2_exec2_outputs.ipynb`](notebooks/execucoes/busca_visual_roupas_v2_exec2_outputs.ipynb)
é uma **nova execução** do mesmo código e imprime valores ligeiramente diferentes (por exemplo,
R@1 0,7933, acurácia de tecido 0,7805 e F1-macro de tecido 0,4248). Ao citar números, use uma
única execução por tabela.

### Comparação entre versões

| Versão | Run | R@1 | R@5 | mAP ³ | Manga | Decote | Tecido |
|---|---|---|---|---|---|---|---|
| Baseline ResNet50 (2048-d) | — | 0,2918 | 0,4697 | 0,1599 | — | — | — |
| Baseline ResNet50 + PCA-256 | — | 0,2881 | 0,4695 | 0,1652 | — | — | — |
| v2 — execução 1 | `2026-08-04_v1` | 0,7823 | 0,9411 | 0,5105 | 0,918 | 0,707 | 0,772 |
| **v2 — execução 2** | `2026-08-04_v1` | 0,7931 | 0,9457 | 0,5148 | **0,918** | **0,694** | **0,780** |
| v4 — base | `2026-09-10_v4_base` | 0,7613 | 0,9334 | 0,4962 | 0,900 | 0,580 | 0,726 |
| v5 — base ¹ | `2026-09-23_v5_base` | 0,7790 | 0,9421 | 0,5123 | 0,891 | 0,555 | 0,587 |
| v6 — base ² | `2026-09-25_v6_base` | 0,7531 | 0,9313 | 0,4912 | 0,891 | 0,559 | 0,582 |
| **v6 — completo** ¹ | `2026-11-01_v6_completo` | **0,8159** | **0,9529** | **0,5371** | 0,888 | 0,379 | 0,270 |
| v7 — base | `2026-09-27_v7_base` | 0,7531 | 0,9309 | 0,4913 | 0,891 | 0,559 | 0,581 |

Colunas de atributo = acurácia no teste. ¹ Medido com TTA (flip horizontal), não diretamente
comparável às linhas sem TTA. ² `v6_base`: R@1 0,7564 (recálculo). O `v6_base_outputs.ipynb`
imprime 0,7531 porque restaurou os pesos do v7 (nome do zip). ³ mAP **original**, com o erro
descrito acima; os valores corrigidos de cada run estão em
`execucoes/tcc_recalculo_map_e_verificacoes.ipynb`.

**Leitura:**
- O modelo treinado quase **triplica** o R@1 do baseline. O PCA-256 empata com o baseline
  de 2048-d, então o ganho vem da qualidade do embedding, não da redução de dimensão.
- **Melhor retrieval:** `v6 completo` (GeM + ArcFace + SupCon + SWA + TTA), R@1 = 0,8159.
  Mas as cabeças de atributo colapsam (tecido 0,27, decote 0,38).
- **Melhor equilíbrio retrieval × atributos:** `v2 execução 2` — é a run com artefatos em
  [`resultados/`](resultados/).
- Binarizar o embedding em 256 bits reduz a memória em 32× e custa ~10–13% de R@1, mas só
  ~4–6% de R@5.
- A v3 foi omitida da tabela: usava uma métrica com população de consultas diferente e baseline
  mal pré-processado para a ResNet50.

Ao citar números no texto do TCC, use **uma única run por tabela**: mesmo código e mesma
seed variam ~1 ponto de R@1 entre execuções (não-determinismo do cuDNN).

### Por que o modelo final é o v2 execução 2

O `v6 completo` (ArcFace, GeM, SupCon, label smoothing, SWA e TTA) teve R@1 de 0,8159, mas esse
valor foi medido com espelhamento no teste (TTA, `TTA=True` na saída do notebook), ao contrário do
modelo final. A classificação degradou nessa configuração: acurácia de tecido 0,2701 e de decote
0,3787 (saída de `execucoes/busca_visual_roupas_v6_completo_outputs.ipynb`). O objetivo do
trabalho é **um único embedding que sirva às duas tarefas**, e por isso o modelo final é a
configuração que mantém a classificação e a recuperação ao mesmo tempo.

## Histórico de experimentos

Cada notebook é uma reescrita completa do pipeline (dados → modelo → treino → avaliação → demo).
Todos foram mantidos, porque os notebooks mais novos comparam seus resultados com os anteriores.
O R@1 é o de 256-d (512-d na v3) em 6.096 consultas, exceto onde indicado.

| Notebook | O que mudou | R@1 e fonte |
|---|---|---|
| `historico/busca_visual_roupas_v2_exec1` | Primeira execução com divisão por peça (ResNet50, GAP, 256-d, 6 cabeças NormFace). | 0,7823 (impresso no notebook) |
| `historico/busca_visual_roupas_v2_exec2` | **Modelo final.** Mesmo código e semente da execução 1; a diferença vem do não determinismo da GPU. | 0,7931 (impresso; recálculo: 0,7931) |
| `execucoes/busca_visual_roupas_v2_exec2_outputs` | Nova execução do mesmo código, com saídas completas. | 0,7933 (impresso no notebook) |
| `historico/busca_visual_roupas_v3` | Cinco mudanças simultâneas (backbone EfficientNetV2-S, embedding de 512 dimensões, augmentação forte, SupCon e fração de descongelamento). Regrediu e não permitiu atribuir causa. | 0,6994 (impresso; sem o filtro de ≥ 2 vistas). 0,7283 (recálculo, embeddings salvos de 512-d) |
| `historico/busca_visual_roupas_v4` | Corrige a medição (filtro de ≥ 2 vistas, pré-processamento por backbone) e põe cada mudança da v3 atrás de uma flag. Inclui `CW_CLIP` e descongelamento de 25%. | 0,7613 (impresso na referência do `v6_base_outputs`; recálculo: 0,7613; o notebook não tem saídas) |
| `historico/busca_visual_roupas_v5` | ArcFace, PK-sampling com SupCon, TTA, re-ranking k-reciprocal, SWA, warmup com cosine decay e Consumer-to-Shop, todos atrás de flags. | 0,7790 (idem; com TTA ligado; o notebook não tem saídas) |
| `historico/busca_visual_roupas_v6` | Perfis de ablação (`base`, `arcface`, `gem`, `metric`, `completo`), GeM pooling, label smoothing e LR por grupo. Notebook sem saídas. | ver as duas linhas abaixo |
| `execucoes/busca_visual_roupas_v6_base_outputs` | Perfil `base` executado. | `v6_base`: 0,7564 (recálculo). O notebook imprime 0,7531 porque restaurou os pesos do v7 (nome do zip) |
| `execucoes/busca_visual_roupas_v6_completo_outputs` | Perfil `completo` executado. | 0,8159 (impresso; `TTA=True`) |
| `busca_visual_roupas_v7` | Diagnóstico da queda de `upper_fabric` a partir da v5 e perfis de correção. Notebook sem saídas. | 0,7531 (recálculo, run `v7_base`) |

## Limitações

- **Variantes de cor entre treino e teste.** A identidade da peça é o `item_id` com o sufixo de
  cor (`-01`, `-02`). 984 das 1.949 peças de teste (50,5%) têm uma variante de cor do mesmo modelo
  no treinamento (notebook de recálculo). No mesmo notebook, 13,6% dos erros de top-1 devolvem uma
  variante, e o R@1 contando a variante como acerto seria 0,8212. Isto é apenas reportado: o
  código da verificação está em [`scripts/verificacao_sufixos.py`](scripts/verificacao_sufixos.py).
- Cada configuração foi treinada poucas vezes. A variação entre execuções do mesmo código é de
  cerca de 1 ponto percentual de R@1.

## Estrutura do repositório

```
├── notebooks/
│   ├── busca_visual_roupas_v7.ipynb   versão atual do código (sem outputs)
│   ├── historico/                     v2 (exec. 1 e 2), v3, v4, v5, v6
│   └── execucoes/                     notebooks baixados do Colab com os outputs
│                                      (v2 exec. 2, v6 base, v6 completo) e o recálculo do mAP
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

Os scripts são cópias legíveis do código que, no notebook de recálculo, está codificado em
base64. O notebook não foi alterado.

## Dataset

**DeepFashion-MultiModal** — 42.544 imagens utilizáveis, **12.987 peças** (média de 3,28
vistas por peça). A identidade da peça sai do nome do arquivo:
`MEN-Denim-id_00000265-01_2_side.jpg` → `MEN-Denim-id_00000265-01`.

Atributos usados: tipo de manga, decote, comprimento inferior, estampa e tecido.
O dataset **não tem rótulo de cor**: o arquivo que o README do dataset chama de "color" é,
na verdade, de padrão (floral, listrado, liso…).

Split por identidade (`GroupShuffleSplit`, `SEED = 42`): **29.819 / 6.377 / 6.348**
imagens — 9.090 / 1.948 / 1.949 peças, sem interseção.

O download é feito pelo próprio notebook, via `gdown`, a partir de links públicos. Este
repositório **não inclui as imagens da base**.

**Base e licença.** O DeepFashion-MultiModal (Jiang et al., 2022, publicado com o Text2Human)
deriva do DeepFashion (Liu et al., 2016, MMLab/CUHK). Imagens do DeepFashion aparecem aqui apenas
como **exemplos de resultado, para fins acadêmicos**. A base não é redistribuída: quem quiser
reproduzir deve baixá-la da fonte oficial
(https://github.com/yumingj/DeepFashion-MultiModal), aceitando a licença dos autores.

## Como executar

Tudo roda no **Google Colab gratuito** (GPU T4, 13,6 GB de RAM).

1. Abra [`notebooks/busca_visual_roupas_v7.ipynb`](notebooks/busca_visual_roupas_v7.ipynb)
   no Colab com GPU. Para repetir o modelo final, use o código de
   [`notebooks/historico/busca_visual_roupas_v2_exec2.ipynb`](notebooks/historico/busca_visual_roupas_v2_exec2.ipynb)
   ou o perfil `base` do notebook da v6 (`historico/busca_visual_roupas_v6.ipynb`), que reproduz
   a configuração da v2.
2. Na célula 1, escolha o `PERFIL` (`base`, `arcface`, `gem`, `metric`, `completo`,
   `v2_loss`, `atributos`) e **defina um `RUN_ID` novo** — reutilizar um `RUN_ID`
   sobrescreve os artefatos da run anterior.
3. Execute tudo. Treino completo: ~1h10 a 1h30, conforme o perfil (5 épocas na fase A + 20 na fase B).
4. A última célula baixa um zip com os pesos e o `img256.tar` (cache de imagens 256×256),
   que acelera a próxima sessão.

Dependências: TensorFlow/Keras 3 e scikit-learn, matplotlib, Pillow e psutil (já presentes no
Colab), além de `gdown` e `gradio` (instalados por `!pip install` no próprio notebook).

Para reexplorar os resultados **sem GPU**, use os embeddings versionados:

```python
import numpy as np, pandas as pd
emb = np.load('resultados/emb_test.npy')          # (6348, 256), L2-normalizado
idx = pd.read_csv('resultados/emb_test_index.csv') # img, item_id
S = emb @ emb.T                                    # similaridade por cosseno
```

## Fora do repositório

Arquivos acima de 100 MB não vão para o GitHub (ver [`.gitignore`](.gitignore)):

| Arquivo | Tamanho | Observação |
|---|---|---|
| `best.weights.h5` | 383 MB | pesos da melhor época (inclui o estado do Adam) |
| `img256.tar` | 611 MB | cache reconstruível das imagens redimensionadas |
| `run_<RUN_ID>.zip` | ~1,2 GB | artefatos completos de cada run baixados do Colab |
| `map_fix.zip` | ~48 MB | embeddings de teste de cada run; o notebook de recálculo depende dele e do `img256.tar` |

## Referências

ZHAI, A. et al. **Learning a Unified Embedding for Visual Search at Pinterest.**
In: *Proceedings of the 25th ACM SIGKDD*, 2019.

LIU, Z. et al. **DeepFashion: powering robust clothes recognition and retrieval with rich
annotations.** In: *IEEE CVPR*, 2016.

## Nota sobre o desenvolvimento

O código foi desenvolvido com o apoio do assistente Claude (Anthropic).
