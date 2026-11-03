# Busca Visual de Roupas

Ferramenta de visão computacional para **buscar peças de roupa visualmente similares** a
partir de uma foto, inspirada na busca visual do Pinterest (Zhai et al., 2019).

Projeto de pesquisa de TCC — Ciência da Computação, CESAR School (Recife).
**Autora:** Júlia Boto Rodrigues · **Orientadora:** Laura Alves Pacífico

---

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

Retrieval sobre **6.096 consultas de peças inéditas** (nenhuma identidade do teste aparece
no treino). Baseline: ResNet50 ImageNet sem treino.

| Versão | Run | R@1 | R@5 | mAP | Manga | Decote | Tecido |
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

Colunas de atributo = accuracy no teste. ¹ Medido com TTA (flip horizontal), não
diretamente comparável às linhas sem TTA. ² O zip da run registra R@1 = 0,7564; a tabela
usa o valor impresso no notebook versionado.

**Leitura:**
- O modelo treinado quase **triplica** o R@1 do baseline. O PCA-256 empata com o baseline
  de 2048-d, então o ganho vem da qualidade do embedding, não da redução de dimensão.
- **Melhor retrieval:** `v6 completo` (GeM + ArcFace + SupCon + SWA + TTA), R@1 = 0,8159.
  Mas as cabeças de atributo colapsam (tecido 0,27, decote 0,38).
- **Melhor equilíbrio retrieval × atributos:** `v2 execução 2` — é a run com artefatos em
  [`resultados/`](resultados/).
- Binarizar o embedding em 256 bits reduz a memória em 32× e custa ~10–13% de R@1, mas só
  ~4–6% de R@5.
- A v3 foi omitida: usava uma métrica com população de consultas diferente e baseline mal
  pré-processado para a ResNet50.

Ao citar números no texto do TCC, use **uma única run por tabela**: mesmo código e mesma
seed variam ~1 ponto de R@1 entre execuções (não-determinismo do cuDNN).

## Estrutura do repositório

```
├── notebooks/
│   ├── busca_visual_roupas_v7.ipynb   versão atual do código (sem outputs)
│   ├── historico/                     v2 (exec. 1 e 2), v3, v4, v5, v6
│   └── execucoes/                     notebooks baixados do Colab com os outputs
│                                      (v2 exec. 2, v6 base, v6 completo)
└── resultados/                        artefatos leves da v2 exec. 2 — ver o README da pasta
    ├── log.csv, config.json
    ├── ablacao_retrieval.csv, classificacao_teste.csv, coerencia_at5.csv
    ├── curvas_treino.png, recomendacoes.png
    ├── matrizes_confusao.png / .txt   manga, estampa e tecido
    └── emb_test.npy + emb_test_index.csv   embeddings do teste (6348 × 256)
```

## Dataset

**DeepFashion-MultiModal** — 42.544 imagens utilizáveis, **12.987 peças** (média de 3,28
vistas por peça). A identidade da peça sai do nome do arquivo:
`MEN-Denim-id_00000265-01_2_side.jpg` → `MEN-Denim-id_00000265-01`.

Atributos usados: tipo de manga, decote, comprimento inferior, estampa e tecido.
O dataset **não tem rótulo de cor**: o arquivo que o README do dataset chama de "color" é,
na verdade, de padrão (floral, listrado, liso…).

Split por identidade (`GroupShuffleSplit`, `SEED = 42`): **29.819 / 6.377 / 6.348**
imagens — 9.090 / 1.948 / 1.949 peças, sem interseção.

O download é feito pelo próprio notebook, via `gdown`, a partir de links públicos.

## Como executar

Tudo roda no **Google Colab gratuito** (GPU T4, 13,6 GB de RAM).

1. Abra [`notebooks/busca_visual_roupas_v7.ipynb`](notebooks/busca_visual_roupas_v7.ipynb)
   no Colab com GPU.
2. Na célula 1, escolha o `PERFIL` (`base`, `arcface`, `gem`, `metric`, `completo`,
   `v2_loss`, `atributos`) e **defina um `RUN_ID` novo** — reutilizar um `RUN_ID`
   sobrescreve os artefatos da run anterior.
3. Execute tudo. Treino completo: ~1h10 a 1h30, conforme o perfil (5 épocas na fase A + 20 na fase B).
4. A última célula baixa um zip com os pesos e o `img256.tar` (cache de imagens 256×256),
   que acelera a próxima sessão.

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

## Referência principal

ZHAI, A. et al. **Learning a Unified Embedding for Visual Search at Pinterest.**
In: *Proceedings of the 25th ACM SIGKDD*, 2019.
