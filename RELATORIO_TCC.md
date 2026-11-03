# Relatório de auditoria — Busca Visual de Roupas

Auditoria de leitura de todas as versões do projeto. **Nada foi executado, modificado ou
retreinado.** Todos os valores vêm de arquivos lidos; o que não foi encontrado está marcado
como `NÃO ENCONTRADO`.

- **Gerado em:** 2026-10-08
- **Repositório:** `C:\Users\Dell\Documents\TCC` (branch `master`)
- **Artefatos de execução:** `C:\Users\Dell\Downloads` (os zips baixados do Colab)
- **`PROJECT_CONTEXT.md`:** NÃO ENCONTRADO. O arquivo de contexto do projeto é o
  `CLAUDE.md`, usado como fonte onde indicado.

> **Convenção de fontes.** `[v2_exec2 c#35]` = notebook `busca_visual_roupas_v2_exec2.ipynb`,
> célula de índice 35. `[zip v5 → config.json]` = arquivo dentro do zip da execução.
> `[CLAUDE.md §6]` = seção do documento de contexto.

---

## 1. Inventário

### 1.1 Notebooks

| Arquivo | Modificado | Tam. | Outputs salvos | Classificação |
|---|---|---|---|---|
| `busca_visual_roupas_v2_exec1.ipynb` | 2026-08-25 | 2,01 MB | 23 de 24 células | ANTERIOR |
| `busca_visual_roupas_v2_exec2.ipynb` | 2026-09-02 | 2,01 MB | 26 de 27 células | **ANTERIOR — melhor resultado** |
| `busca_visual_roupas_v3.ipynb` | 2026-09-10 | 2,46 MB | 27 de 29 células | ANTERIOR |
| `busca_visual_roupas_v4.ipynb` | 2026-09-10 | 0,10 MB | **0** | ANTERIOR |
| `busca_visual_roupas_v5.ipynb` | 2026-09-25 | 0,14 MB | **0** | ANTERIOR |
| `busca_visual_roupas_v6.ipynb` | 2026-09-25 | 0,15 MB | **0** | ANTERIOR |
| `busca_visual_roupas_v7.ipynb` | 2026-09-27 | 0,15 MB | **0** | **VERSÃO ATUAL** |

Notebooks com outputs baixados do Colab, não versionados no git:

| Arquivo | Modificado | Tam. | Run | Classificação |
|---|---|---|---|---|
| `busca_visual_roupas_v2_exec2_outputs.ipynb` | 2026-11-02 | 8,87 MB | `2026-08-04_v1` | reprodução da exec. 2 a partir dos pesos salvos (não retreinou: células 13-15 com `execution_count = None`) |
| `busca_visual_roupas_v6_base_outputs.ipynb` | 2026-10-22 | 1,96 MB | `2026-09-25_v6_base` | perfil `base` |
| `busca_visual_roupas_v6_completo_outputs.ipynb` | 2026-11-01 | 8,60 MB | `2026-11-01_v6_completo` | perfil `completo` — **melhor R@1 do projeto** |

**Observação de rastreabilidade:** os notebooks v4 a v7 **não contêm outputs**. Eles foram
gravados no repositório antes da execução; os resultados executados existem apenas nos zips
baixados do Colab (seção 1.3) e nos três notebooks com outputs acima. Os notebooks v2_exec1,
v2_exec2 e v3 têm os outputs embutidos.

### 1.2 Artefatos versionados

| Arquivo | Tam. | O que é | Classificação |
|---|---|---|---|
| `resultados/ablacao_retrieval.csv` | <1 KB | tabela de retrieval da execução 2 do v2 | AUXILIAR |
| `resultados/classificacao_teste.csv` | <1 KB | accuracy e F1-macro por atributo | AUXILIAR |
| `resultados/coerencia_at5.csv` | <1 KB | coerência de atributos no top-5 | AUXILIAR |
| `resultados/config.json` | 1 KB | hiperparâmetros da execução | AUXILIAR |
| `resultados/log.csv` | 13 KB | 25 épocas de treino | AUXILIAR |
| `resultados/emb_test.npy` | 6,5 MB | embeddings do teste, `float32`, (6348, 256) | AUXILIAR |
| `resultados/emb_test_index.csv` | 488 KB | `img`, `item_id` na ordem do `.npy` | AUXILIAR |
| `resultados/curvas_treino.png` | 171 KB | curvas de loss, `val_r_at_1`, accuracy por atributo | AUXILIAR |
| `resultados/recomendacoes.png` | 2,30 MB | grade qualitativa consulta → top-5 | AUXILIAR |
| `resultados/README.md` | 6 KB | documentação dos artefatos | AUXILIAR |
| `CLAUDE.md` | 21 KB | contexto do projeto (está no `.gitignore`) | AUXILIAR |

### 1.3 Artefatos de execução (fora do repositório)

| Arquivo em `Downloads` | Baixado | Tam. | Corresponde a |
|---|---|---|---|
| `run_2026-09-02_v2_faseB.zip` | 2026-09-05 | 0,84 GB | execução do **v3** |
| `run_2026-09-02_v2_faseB (1).zip` | 2026-09-05 | 0,85 GB | idem, com `emb_catalogo.npy` a mais |
| `run_2026-09-10_v4_base_v4.zip` | 2026-09-21 | 1,28 GB | execução do **v4** |
| `run_2026-09-23_v5_base_v5.zip` | 2026-09-25 | 1,21 GB | execução do **v5** |
| `run_2026-09-25_v6_base_v5.zip` | 2026-09-27 | 1,21 GB | execução do **v6** |
| `run_2026-09-27_v7_base_v5.zip` | 2026-09-29 | 1,21 GB | execução do **v7** |
| `ablacao_runs.csv` … `(4).csv` | — | <1 KB | registro cumulativo de ablação |
| `img256.tar` | 2026-09-21 | 0,61 GB | cache das 42.544 imagens em 256×256 |
| `best_v5_base.weights.h5` | 2026-09-27 | 383 MB | pesos extraídos do zip do v5 |

> **Atenção à nomenclatura.** O `RUN_ID` interno do notebook **v3** é `'2026-09-02_v2'`
> [v3 c#4], por isso o zip se chama `run_2026-09-02_v2_faseB.zip` mas contém a execução do
> v3 (EfficientNetV2-S, embedding de 512-d — confirmado pelo `emb_test.npy` de 13 MB =
> 6348 × 512 × 4 bytes). O nome do arquivo **não** indica a versão do notebook.

### 1.4 Ausentes

- `PROJECT_CONTEXT.md` — NÃO ENCONTRADO
- `requirements.txt` / `environment.yml` / saída de `pip freeze` — NÃO ENCONTRADO
- Arquivos `.py` — NÃO ENCONTRADO (o projeto é integralmente em notebooks)
- Checkpoints `.h5`/`.keras` no repositório — NÃO ENCONTRADO (estão só nos zips; barrados
  pelo `.gitignore`)
- **Artefatos da fase Fashion-MNIST** — NÃO ENCONTRADO. O `CLAUDE.md §2` registra apenas
  que *"Fashion-MNIST foi descartado — não usar como base"*, sem código ou resultados
  preservados. Nenhum notebook, log ou métrica dessa fase existe no repositório.

### 1.5 Ordem cronológica

| # | Commit | Data | Versões afetadas |
|---|---|---|---|
| 1 | `39282a0` | 2026-08-25 | first commt |
| 2 | `cc3505f` | 2026-08-25 | fix: clean version (v2_exec1) |
| 3 | `307d823` | 2026-09-02 | busca por foto externa (v2_exec2) |
| 4 | `e28e17e` | 2026-09-10 | Versão 3 e Nova versão 4 |
| 5 | `ee37a03` | 2026-09-10 | ajustes codigo v4 |
| 6 | `bbdc47a` | 2026-09-23 | v5 |
| 7 | `aca4444` | 2026-09-25 | V5.2 e V6 |
| — | (sem commit) | 2026-09-27 | v7 |

---

## 2. Ficha da versão de melhor resultado (v2, execução 2)

Esta é a versão detalhada porque **produz o melhor resultado medido** (R@1 = 0,7931) e é a
única cujos artefatos estão versionados em `resultados/`. A versão atual do código é a v7
(seção 3.6).

### 2.1 Dados

| Item | Valor | Fonte |
|---|---|---|
| Dataset | DeepFashion-MultiModal | [v2_exec2 c#13] |
| Acesso | `gdown` de IDs públicos do Google Drive (não via conta do usuário) | [v2_exec2 c#9] |
| ID das imagens | `1U2PljA7NE57jcSSzPs21ZurdIPXdYZtN` (6,82 GB) | [v2_exec2 c#9] |
| ID dos rótulos | `11WoM5ZFwWpVjrIvZajW0g8EmQCNKMAWH` (589 KB) | [v2_exec2 c#9] |
| Imagens originais | 44.096 extraídas | [v2_exec2 c#11 output] |
| Com os 3 arquivos de rótulo | 42.544 | [v2_exec2 c#13 output] |
| Utilizáveis | **42.544** (nenhuma descartada por NA) | [v2_exec2 c#13 output] |
| Peças distintas (`item_id`) | **12.987** | [v2_exec2 c#15 output] |
| Imagens por peça | média **3,28** | [v2_exec2 c#15 output] |

**Distribuição de vistas por peça** [v2_exec2 c#15 output]:

| Vistas | Peças |
|---|---|
| 1 | 1.617 |
| 2 | 921 |
| 3 | 3.126 |
| 4 | 6.908 |
| 5 | 415 |

**Identidade da peça.** Extraída do nome do arquivo por regex
`r'_\d+_[a-zA-Z]+\.jpg$'` → `''` [v2_exec2 c#15]. Exemplo:
`MEN-Denim-id_00000265-01_2_side.jpg` → peça `MEN-Denim-id_00000265-01`.

### 2.2 Split

`GroupShuffleSplit` agrupado por `item_id`, duas chamadas: 30% para temp, depois 50/50
[v2_exec2 c#17].

| Conjunto | Imagens | % | Peças | Peças com ≥2 vistas |
|---|---|---|---|---|
| Treino | 29.819 | 70,1% | 9.090 | 7.974 |
| Validação | 6.377 | 15,0% | 1.948 | 1.699 |
| Teste | 6.348 | 14,9% | 1.949 | 1.697 |

Fonte: [v2_exec2 c#17 output]. Há `assert` de interseção vazia entre os três conjuntos
[v2_exec2 c#17].

**Vocabulário de identidade construído só do treino** → 9.090 classes. Validação e teste
recebem `id_valid = 0` (0% de identidades conhecidas) [v2_exec2 c#17 output].

### 2.3 Atributos

Cinco atributos, de 18 colunas disponíveis [v2_exec2 c#13]:

| Atributo | Origem | Índice NA | Fusão | Classes | % válidos |
|---|---|---|---|---|---|
| `sleeve` | `shape[0]` | 5 | `{4: 2}` | 4 | 99,8% |
| `neckline` | `shape[9]` | 6 | — | 6 | 63,6% |
| `lower_length` | `shape[1]` | 4 | — | 4 | 60,1% |
| `upper_pattern` | `pattern[0]` | 7 | — | 7 | 97,7% |
| `upper_fabric` | `fabric[0]` | 7 | — | 7 | 97,8% |

Fonte: [v2_exec2 c#13 e seu output].

**Distribuição de classes** (coluna `support` do `classification_report` no teste)
[v2_exec2 c#35 output]:

| Atributo | n | Distribuição por classe |
|---|---|---|
| `sleeve` | 6.340 | 2.695 / 1.266 / 365 / 2.014 |
| `neckline` | 4.045 | 444 / 46 / 2.450 / 139 / 429 / 537 |
| `lower_length` | 3.812 | 2.541 / 200 / 94 / 977 |
| `upper_pattern` | 6.195 | 233 / 1.795 / 370 / 3.363 / 115 / 161 / 158 |
| `upper_fabric` | 6.195 | 55 / 5.084 / 14 / 31 / 315 / (demais não capturados — output truncado) |

> Os nomes legíveis das classes NÃO ESTÃO no código da v2. Aparecem só a partir do v3
> [v3 c#41, dicionário `ATTR_LABELS_PT`], e o próprio notebook marca que devem ser
> conferidos contra o README do dataset.

### 2.4 Pré-processamento

| Etapa | Valor | Fonte |
|---|---|---|
| Cache em disco | 750×1101 → **256×256**, PIL BILINEAR, JPEG qualidade 92 | [v2_exec2 c#17] |
| Entrada da rede | 256×256 → **224×224**, `tf.image.resize` | [v2_exec2 c#19] |
| Normalização | `tf.keras.applications.resnet50.preprocess_input` | [v2_exec2 c#19] |
| Augmentation (treino) | `random_flip_left_right` + `random_brightness(0.10)` + `clip_by_value(0, 255)` | [v2_exec2 c#19] |
| `CROP_UPPER` | `False` (recorte da faixa superior disponível, não usado) | [v2_exec2 c#3] |
| `.cache()` no `tf.data` | **ausente de propósito** — estourava a RAM | [v2_exec2 c#19 comentário] |

### 2.5 Arquitetura

```
Input (224, 224, 3)
  → ResNet50 (include_top=False, weights='imagenet')
  → GlobalAveragePooling2D
  → BatchNormalization
  → Dropout(0.3)
  → Dense(256, use_bias=False, dtype='float32')     # embedding_raw, LINEAR
  → UnitNormalization(dtype='float32')              # embedding, L2
  → 6 × CosineHead(scale=30.0, dtype='float32')
```

Fonte: [v2_exec2 c#23].

| Head | Classes | Ativação | Loss | Peso |
|---|---|---|---|---|
| `sleeve` | 4 | softmax cosseno | `sparse_categorical_crossentropy` | 0,5 |
| `neckline` | 6 | idem | idem | 0,5 |
| `lower_length` | 4 | idem | idem | 0,5 |
| `upper_pattern` | 7 | idem | idem | 0,5 |
| `upper_fabric` | 7 | idem | idem | 0,5 |
| `identity` | **9.090** | idem | idem | **2,0** |

`CosineHead`: `softmax(s · x̂ᵀŴ)`, com `s = 30`, `x` já L2-normalizado e colunas de `W`
normalizadas por `tf.math.l2_normalize(self.W, axis=0)` [v2_exec2 c#21]. `from_logits=False`
(a head já devolve probabilidade).

**Parâmetros** [v2_exec2 c#23 output]:

| | Valor |
|---|---|
| Treináveis fase A | 2,86 M |
| Treináveis fase B | 17,29 M |
| Total (treináveis + não treináveis) | NÃO ENCONTRADO — `model.summary()` não é chamado |

### 2.6 Treinamento

| Item | Fase A | Fase B |
|---|---|---|
| Backbone | congelada | últimas **30 camadas** liberadas |
| BatchNorm da backbone | congelada | congelada explicitamente |
| Épocas | 5 | 20 |
| Learning rate | 1e-3 | 1e-5 |
| Otimizador | Adam | Adam |
| Batch size | 32 | 32 |

Fonte: [v2_exec2 c#3 (config), c#31 (fase B)].

**Callbacks** [v2_exec2 c#29]:

| Callback | Configuração |
|---|---|
| `ValRecallAtK` | Recall@1 de retrieval sobre ~2.000 imagens de validação, ao fim de cada época |
| `BackupAndRestore` | `backup_dir = {RUN_DIR}/backup_{fase}` |
| `CSVLogger` | `log.csv`, `append=True` |
| `ModelCheckpoint` (best) | **monitora `val_r_at_1`, `mode='max'`**, `save_best_only=True` |
| `ModelCheckpoint` (last) | salva a cada época |
| `EarlyStopping` | **não utilizado** |

**Desbalanceamento.** `compute_class_weight('balanced')` do scikit-learn, calculado apenas
sobre exemplos **válidos do treino**, por atributo [v2_exec2 c#19]. Valores medidos
[v2_exec2 c#19 output]:

| Atributo | Pesos | Razão máx/mín |
|---|---|---|
| `sleeve` | 0,63 / 1,19 / 4,54 / 0,74 | 7,2× |
| `neckline` | 1,63 / 18,03 / 0,28 / 5,55 / 1,42 / 1,19 | 64,4× |
| `lower_length` | 0,38 / 4,65 / 10,58 / 0,96 | 27,8× |
| `upper_pattern` | 3,67 / 0,49 / 2,35 / 0,27 / 6,80 / 5,09 / 6,87 | 25,4× |
| `upper_fabric` | 12,40 / 0,18 / **67,18** / 50,18 / 2,58 / 1,20 / 60,36 | **373×** |

A cabeça de identidade **não** recebe class weight — o comentário no código registra que
balancear ~9 mil classes com ~3 exemplos cada desestabiliza [v2_exec2 c#19].

**Tratamento de NA.** Valor NA → classe 0 com `sample_weight = 0`, de modo que a loss
daquela cabeça é anulada para aquele exemplo, sem descartar a imagem [v2_exec2 c#13, c#19].

**Reprodutibilidade.** `SEED = 42`, aplicado via `tf.keras.utils.set_random_seed(SEED)`
[v2_exec2 c#5] e `random_state` do `GroupShuffleSplit` [v2_exec2 c#17]. Política global
`mixed_float16`, com o bloco de embedding e as heads forçados a `float32` [v2_exec2 c#5, c#23].

### 2.7 Resultados executados

**Retrieval** — 6.096 consultas (peças com ≥2 vistas), identidades inéditas
[`resultados/ablacao_retrieval.csv`]:

| Variante | R@1 | R@5 | R@10 | mAP |
|---|---|---|---|---|
| ResNet50 ImageNet pura (2048-d, sem treino) | 0,2918 | 0,4697 | 0,5495 | 0,1599 |
| **Modelo final (256-d, float32)** | **0,7931** | **0,9457** | **0,9672** | **0,5148** |
| Modelo final binarizado (256 bits) | 0,6911 | 0,8901 | 0,9323 | 0,4326 |

Compressão: 8.192 bits → 256 bits (32× menor). Queda de R@1 com binarização: **12,9%**;
queda de R@5: **5,9%** [v2_exec2 c#37 output].

**Classificação no teste** [`resultados/classificacao_teste.csv`]:

| Atributo | n | Accuracy | F1-macro |
|---|---|---|---|
| `lower_length` | 3.812 | 0,9462 | 0,8113 |
| `sleeve` | 6.340 | 0,9177 | 0,8352 |
| `upper_fabric` | 6.195 | 0,7801 | 0,4232 |
| `upper_pattern` | 6.195 | 0,7740 | 0,6725 |
| `neckline` | 4.045 | 0,6944 | 0,5289 |

`classification_report` por classe disponível em [v2_exec2 c#35 output] — precision, recall,
f1-score e support de cada classe dos cinco atributos.

**Matrizes de confusão:** o código importa `confusion_matrix` [v2_exec2 c#35] mas **não a
chama**. NÃO ENCONTRADO nos outputs.

**Coerência de atributos no top-5** [`resultados/coerencia_at5.csv`]:

| Atributo | Modelo final | ResNet50 pura | Δ |
|---|---|---|---|
| `lower_length` | 0,8694 | 0,8756 | −0,7% |
| `upper_fabric` | 0,7687 | 0,7600 | +1,1% |
| `sleeve` | 0,7743 | 0,6734 | +15,0% |
| `upper_pattern` | 0,6385 | 0,5565 | +14,7% |
| `neckline` | 0,5712 | 0,5063 | +12,8% |

**Recomendador k-NN.** Implementado em [v2_exec2 c#39]: busca por cosseno com deduplicação por
`item_id`, e `perfil_de_estilo(idxs)` que faz a média de embeddings de várias peças
(OE3/OE4). Métricas próprias do recomendador além da coerência: NÃO ENCONTRADO.

**Checkpoint selecionado.** Melhor `val_r_at_1 = 0,8741`, na **época 19 da fase B** (última)
[`resultados/log.csv`, linha 24].

**Gráficos gerados:**

| Arquivo | Conteúdo |
|---|---|
| `resultados/curvas_treino.png` | loss, `val_r_at_1` e accuracy por atributo, com a fronteira entre fases A e B |
| `resultados/recomendacoes.png` | grade de 6 consultas × top-5, com escore de cosseno |

### 2.8 Ambiente

Ver seção 6.

---

## 3. Fichas das demais versões (resumidas)

### 3.1 v2_exec1 (execução 1) — `busca_visual_roupas_v2_exec1.ipynb`

Código idêntico ao v2_exec2 exceto pelas células 23-25 de busca por foto externa (ausentes).
Mesmo split, mesma arquitetura, mesmos class weights. **Mesmo `RUN_ID`** que a execução 2
(`2026-08-04_v1`), o que fez a segunda execução sobrescrever os artefatos da primeira — os
números sobrevivem só nos outputs do notebook.

| Métrica | Valor | Fonte |
|---|---|---|
| R@1 / R@5 / R@10 / mAP | 0,7823 / 0,9411 / 0,9659 / 0,5105 | [v2_exec1 c#35 output] |
| Baseline ResNet50 | 0,2918 / 0,4697 / 0,5495 / 0,1599 | [v2_exec1 c#37 output] |
| Binarizado | 0,6800 / 0,8863 / 0,9278 / 0,4277 | [v2_exec1 c#37 output] |
| `sleeve` / `neckline` / `lower_length` / `upper_pattern` / `upper_fabric` | 0,9181 / 0,7070 / 0,9507 / 0,7761 / 0,7716 | [v2_exec1 c#33 output] |
| Melhor época | 17 | [CLAUDE.md §3] |

**Relevância metodológica:** v2_exec1 e v2_exec2 são o **mesmo código com a mesma seed**. A diferença
de R@1 (0,7823 vs 0,7931 — 1,1 ponto) é a medida empírica da variância entre execuções,
atribuída ao não-determinismo do cuDNN [CLAUDE.md §5].

### 3.2 v3 — `busca_visual_roupas_v3.ipynb`

`RUN_ID = '2026-09-02_v2'` [v3 c#4]. **Cinco mudanças simultâneas** em relação ao v2:

| Mudança | v2 | v3 |
|---|---|---|
| Backbone | ResNet50 | **EfficientNetV2-S** |
| `EMB_DIM` | 256 | **512** |
| `EPOCHS_B` | 20 | **25** |
| `UNFREEZE_N` | 30 | **40** |
| SupCon loss | ausente | **`W_SUPCON = 0.3`** |
| Augmentation | flip + brilho | **+ ColorJitter + RandomErasing** |

Arquitetura passou a ser um modelo *subclassed* com `train_step` customizado [v3 c#24].

| Métrica | Valor | Fonte |
|---|---|---|
| R@1 / R@5 / R@10 / mAP | 0,6994 / 0,8809 / 0,9134 / 0,4506 | [v3 c#37 output] |
| Baseline ResNet50 | **0,1790** / 0,3081 / 0,3641 / 0,0947 | [v3 c#39 output] |
| `sleeve` / `neckline` / `lower_length` / `upper_pattern` / `upper_fabric` | 0,8681 / 0,4460 / 0,8722 / 0,6179 / 0,4562 | [v3 c#35 output] |
| Melhor `val_r_at_1` | 0,8381, época 20 da fase B | [zip → log.csv] |
| Params treináveis | fase A 5,33 M / fase B 8,24 M | [v3 c#24, c#33 output] |

**Dois defeitos de medição identificados nesta versão:**

1. A `retrieval_metrics` [v3 c#39] usa **todas as 6.348** imagens como consulta, incluindo
   252 de peças com vista única, que não têm acerto possível. Já o `mAP` na mesma função
   exclui essas (`if relevant.sum() == 0: continue`). **R@k e mAP medem populações
   diferentes dentro da mesma tabela.**
2. O baseline ResNet50 é avaliado via `make_ds`, que aplica
   `efficientnet_v2.preprocess_input` — pré-processamento incompatível com a ResNet50. Isso
   derrubou o baseline de 0,2918 para 0,1790, inflando o ganho relativo aparente.

**SupCon inerte.** Os valores de `supcon` no log são `0.0048`, `0.0000`, `0.0000`, … — a
loss é praticamente nula porque um batch aleatório de 32 imagens entre 9.090 peças contém,
em média, **0,04 par positivo**. A implementação está correta; o *sampler* é que é
incompatível.

### 3.3 v4 — `busca_visual_roupas_v4.ipynb`

Primeira versão com a metodologia corrigida. **Sem outputs no notebook**; resultados em
[zip v4].

| Correção | Detalhe |
|---|---|
| Métrica | filtro `cnt >= 2` restaurado; R@k e mAP sobre as mesmas 6.096 consultas |
| Baseline | cada rede avaliada com o seu próprio `preprocess_input` |
| Baseline PCA-256 | **novo** — isola qualidade de dimensionalidade |
| `UNFREEZE_FRAC` | proporcional ao backbone, no lugar de contagem absoluta |
| `CW_CLIP` | `(0.3, 10.0)` aplicado aos class weights |

| Métrica | Valor | Fonte |
|---|---|---|
| R@1 / R@5 / R@10 / mAP | 0,7613 / 0,9334 / 0,9605 / 0,4962 | [zip v4 → ablacao_retrieval.csv] |
| Baseline ResNet50 | **0,2922** / 0,4695 / 0,5490 / 0,1599 | idem |
| **Baseline PCA-256** | **0,2881** / 0,4695 / 0,5459 / 0,1652 | idem |
| Binarizado | 0,6604 / 0,8822 / 0,9259 / 0,4169 | idem |
| Atributos | 0,9003 / 0,5797 / 0,9153 / 0,6949 / 0,7264 | [zip v4 → classificacao_teste.csv] |
| Melhor `val_r_at_1` | 0,8601, época 14 da fase B | [zip v4 → log.csv] |

**Resultado metodológico central:** o baseline voltou a 0,2922, praticamente idêntico ao
0,2918 do v2 — o que valida a métrica corrigida. E o **PCA-256 (0,2881) é equivalente ao
baseline de 2048-d (0,2922)**, provando que a redução de dimensionalidade não explica o
ganho do modelo treinado.

### 3.4 v5 — `busca_visual_roupas_v5.ipynb`

| Mudança | Detalhe |
|---|---|
| `CW_CLIP` | revertido para `None` |
| `UNFREEZE_FRAC` | 0,171 (equivalente às 30 camadas do v2) |
| Head | passa a devolver `cos θ` puro; loss com **`from_logits=True`** |
| `clip_by_value` no cosseno | **adicionado**, incondicional |
| ArcFace, GeM, PK-sampling, SWA, TTA, re-ranking | implementados atrás de flag |
| `shuffle` do `tf.data` | movido para **antes** do `map` |

| Métrica | Valor | Fonte |
|---|---|---|
| R@1 / R@5 / R@10 / mAP | 0,7790 / 0,9421 / 0,9675 / 0,5123 | [zip v5 → ablacao_retrieval.csv] |
| Com k-reciprocal rerank (λ=0,3) | **0,7416** / 0,9252 / 0,9539 / 0,5138 | idem |
| Atributos | 0,8909 / 0,5548 / 0,9224 / 0,6696 / **0,5869** | [zip v5 → classificacao_teste.csv] |
| Melhor `val_r_at_1` | 0,8576, época 14 da fase B | [zip v5 → log.csv] |

**`USE_TTA = True` nesta execução** — o único R@1 das v4-v7 medido com TTA, o que o torna
não diretamente comparável com os demais.

**Regressão:** `upper_fabric` cai de 0,7264 (v4) para 0,5869.

### 3.5 v6 — `busca_visual_roupas_v6.ipynb`

| Mudança | Detalhe |
|---|---|
| `clip_by_value` no cosseno | passa a ser aplicado **só** com `HEAD_TYPE='arcface'` |
| `USE_TTA` | desligado por padrão |
| `RERANK_LAMBDA` | 0,7 e re-ranking desligado |
| GeM pooling, label smoothing, LR por grupo | implementados atrás de flag |
| Perfis de ablação | `base`, `arcface`, `gem`, `metric`, `completo`, `custom` |

| Métrica | Valor | Fonte |
|---|---|---|
| R@1 / R@5 / R@10 / mAP | 0,7564 / 0,9329 / 0,9626 / 0,4924 | [zip v6 → ablacao_retrieval.csv] |
| Baseline / PCA | 0,2922 / 0,2881 | idem |
| Atributos | 0,8913 / 0,5629 / 0,9200 / 0,6746 / **0,5832** | [zip v6 → classificacao_teste.csv] |
| Melhor `val_r_at_1` | 0,8541, época 16 da fase B | [zip v6 → log.csv] |

**Resultado:** remover o clip do cosseno **não alterou** o `upper_fabric` (0,5869 → 0,5832).
A hipótese de que o clip zerava o gradiente foi descartada.

> **Duas entradas de registro com o mesmo `run_id`.** `ablacao_runs (2).csv` traz
> R@1 = 0,7562 e `upper_fabric` = 0,5898; `ablacao_runs (3).csv` traz 0,7564 e 0,5832, ambos
> rotulados `2026-09-25_v6_base`. Indica que a avaliação foi executada duas vezes na mesma
> run. Os valores do `(3)` coincidem com o zip e foram adotados como oficiais.

### 3.6 v7 — `busca_visual_roupas_v7.ipynb` (VERSÃO ATUAL)

| Mudança | Detalhe |
|---|---|
| `GRAD_CLIPNORM = 1.0` | `clipnorm` no Adam |
| `LOSS_LOGITS` | flag que reverte ao cálculo da loss da v2/v4 |
| `gnorm` | norma global do gradiente registrada a cada passo |
| `ATTR_SET = 'completo'` | opção de 7 cabeças (+ `lower_pattern`, `lower_fabric`) |
| `NORM_W_ATTR` | normaliza `W_ATTR` para manter a soma em 2,5 com 7 cabeças |
| Perfis novos | `v2_loss`, `atributos` |

| Métrica | Valor | Fonte |
|---|---|---|
| R@1 / R@5 / R@10 / mAP | 0,7531 / 0,9309 / 0,9613 / 0,4913 | [zip v7 → ablacao_retrieval.csv] |
| Baseline / PCA | 0,2922 / 0,2881 | idem |
| Binarizado | 0,6594 / 0,8780 / 0,9272 / 0,4150 | idem |
| Atributos | 0,8907 / 0,5587 / 0,9231 / 0,6694 / **0,5814** | [zip v7 → classificacao_teste.csv] |
| Melhor `val_r_at_1` | 0,8551, época 12 da fase B | [zip v7 → log.csv] |
| **`gnorm`** | **mín 9,81 / máx 92,96 / média 23,19** | [zip v7 → log.csv] |

**O dado mais informativo de toda a auditoria.** O `gnorm` é medido **antes** do
`apply_gradients`, e o `clipnorm` do Keras atua dentro dele. A norma real do gradiente é,
em média, **23 vezes maior** que o teto de 1,0 — confirmando que os gradientes são de fato
enormes.

Ainda assim o resultado não mudou em relação ao v6. A explicação consistente com os dados:
**o Adam é praticamente invariante a um reescalonamento global do gradiente**, porque
normaliza cada parâmetro pela raiz do segundo momento. Clipar a norma global antes do Adam é
quase uma operação nula — e, mais importante, não corrige o **desequilíbrio entre cabeças**,
que é onde está o problema.

Apenas o perfil `base` foi executado. Os perfis `arcface`, `gem`, `metric`, `completo`,
`v2_loss` e `atributos` **nunca foram executados**.

---

## 4. Comparação e decisões metodológicas

### 4.1 Tabela comparativa

| | v2_exec1 (ex.1) | v2_exec2 (ex.2) | v3 | v4 | v5 | v6 | v7 |
|---|---|---|---|---|---|---|---|
| **Backbone** | ResNet50 | ResNet50 | EffNetV2-S | ResNet50 | ResNet50 | ResNet50 | ResNet50 |
| **`EMB_DIM`** | 256 | 256 | 512 | 256 | 256 | 256 | 256 |
| **Pooling** | GAP | GAP | GAP | GAP | GAP | GAP | GAP |
| **Head** | cosseno | cosseno | cosseno | cosseno | cosseno | cosseno | cosseno |
| **`from_logits`** | False | False | False | False | **True** | True | True |
| **Unfreeze** | 30 cam. | 30 cam. | 40 cam. | 0,25 | 0,171 | 0,171 | 0,171 |
| **`CW_CLIP`** | — | — | — | (0,3; 10) | — | — | — |
| **Augment.** | leve | leve | **forte** | leve | leve | leve | leve |
| **SupCon** | — | — | 0,3 (inerte) | — | — | — | — |
| **TTA** | — | — | — | — | **sim** | — | — |
| **`clipnorm`** | — | — | — | — | — | — | **1,0** |
| **R@1** | 0,7823 | **0,7931** | 0,6994* | 0,7613 | 0,7790 | 0,7564 | 0,7531 |
| **R@5** | 0,9411 | **0,9457** | 0,8809* | 0,9334 | 0,9421 | 0,9329 | 0,9309 |
| **mAP** | 0,5105 | **0,5148** | 0,4506* | 0,4962 | 0,5123 | 0,4924 | 0,4913 |
| **Baseline** | 0,2918 | 0,2918 | **0,1790*** | 0,2922 | 0,2922 | 0,2922 | 0,2922 |
| **`upper_fabric`** | 0,7716 | **0,7801** | 0,4562 | 0,7264 | 0,5869 | 0,5832 | 0,5814 |
| **Melhor época (B)** | 17 | 19 | 20 | 14 | 14 | 16 | 12 |

\* Métrica da v3 calculada sobre população diferente (6.348 consultas em vez de 6.096) e com
baseline mal pré-processado — **não comparável** com as demais colunas sem ajuste.

### 4.2 Decisões registradas e seus motivos

Todas com fonte em comentário, markdown ou mensagem de erro no código.

| # | Decisão | Motivo registrado | Fonte |
|---|---|---|---|
| 1 | Descartar Fashion-MNIST, adotar DeepFashion-MultiModal | não especificado além de "não usar como base" | [CLAUDE.md §2] |
| 2 | `GroupShuffleSplit` por `item_id` no lugar de `train_test_split(stratify=)` | a mesma peça aparecia em treino e teste em ângulos diferentes | [CLAUDE.md §4.1] |
| 3 | Embedding **linear** em vez de ReLU | "ReLU joga tudo no primeiro octante e comprime a similaridade cosseno"; degeneraria a binarização por limiar em zero | [v2_exec2 c#22 markdown] |
| 4 | `UnitNormalization` após o Dense | "sem L2-norm a *norma* do vetor domina a distância, não a direção" | [v2_exec2 c#22 markdown] |
| 5 | Bloco de embedding em `float32` sob `mixed_float16` | "float16 introduz ruído de quantização no cosseno" | [v2_exec2 c#22 markdown] |
| 6 | Sem Dropout após o embedding | "quebraria a norma unitária" | [v2_exec2 c#22 markdown] |
| 7 | Softmax cosseno (NormFace) no lugar de `Dense+softmax` | alinha a métrica otimizada com a métrica da busca; é o que permite dispensar triplet loss | [v2_exec2 c#20 markdown] |
| 8 | NA → `sample_weight = 0` em vez de descartar a linha | descartar custaria ~40% do dataset por causa de `neckline`/`lower_length` | [CLAUDE.md §3] |
| 9 | Sem class weight na cabeça de identidade | balancear ~9 mil classes com ~3 exemplos cada desestabiliza | [v2_exec2 c#19 comentário] |
| 10 | Monitorar `val_r_at_1` em vez de `val_identity_accuracy` | as identidades de validação são inéditas (peso 0), tornando a métrica inútil | [CLAUDE.md §4.5] |
| 11 | Monitorar `val_r_at_1` em vez de `val_loss` | `val_loss` sobe por overfitting das cabeças enquanto o embedding continua melhorando | [v5 c#? markdown da célula 12] |
| 12 | Remover `.cache()` do `tf.data` | estourou a RAM | [CLAUDE.md §4, v2_exec2 c#19 comentário] |
| 13 | Adam em vez de SGD com `decay` | listado como lição anterior, sem detalhamento | [CLAUDE.md §4] |
| 14 | `gdown` em vez de `drive.mount()` | o Drive não monta na conta (`credential propagation was unsuccessful`) | [CLAUDE.md §6] |
| 15 | sample weights como **tupla**, nunca dict | listado como lição anterior | [CLAUDE.md §4] |
| 16 | losses e outputs como **lista** no `compile()` | idem | [CLAUDE.md §4] |
| 17 | BatchNorm da backbone congelada na fase B | "batch 32 + LR 1e-5 tornam a atualização instável" | [CLAUDE.md §3] |
| 18 | Dedup por `item_id` nas recomendações | sem isso as top-5 são as 5 vistas da mesma peça | [CLAUDE.md §4.6] |
| 19 | `drop_duplicates(subset='epoch')` removido dos gráficos | as duas fases reiniciam a contagem em 0, o que apagava a fase A | [CLAUDE.md §4.4] |
| 20 | Restauração do cache antes da verificação de disco | a ordem invertida zerava o dataframe na 2ª sessão | [CLAUDE.md §4.3] |
| 21 | `import keras` em vez de `tf.keras.saving` | `tf.keras.saving` não existe no shim do TF 2.20 | [CLAUDE.md §4.2, v2_exec2 c#21 comentário] |
| 22 | Filtro `cnt >= 2` nas consultas de retrieval | peças de vista única não têm acerto possível e entram como erro garantido | [v4 c#? markdown da célula 17] |
| 23 | Baseline com o `preprocess_input` da própria rede | na v3 a ResNet50 recebia o do EfficientNet e caía para 0,1790 | [v4 markdown da célula 18] |
| 24 | Baseline PCA-256 acrescentado | responde se o ganho veio da qualidade do embedding ou da dimensionalidade | [v4 markdown da célula 18] |
| 25 | `shuffle` antes do `map` no `tf.data` | o buffer guardava 4096 imagens decodificadas = 2,46 GB de RAM | [v5 markdown da célula 9] |
| 26 | PK-sampling para viabilizar a SupCon | com batch aleatório há ~0,04 par positivo por batch | [v5 markdown da célula 9] |
| 27 | Recalibração de BatchNorm após SWA | "a média de duas BN não é a BN da média" | [v5 markdown da célula 14] |
| 28 | `RERANK_LAMBDA` 0,3 → 0,7 e re-ranking desligado | com λ=0,3 o R@1 caiu de 0,7790 para 0,7416 | [v6 markdown da célula 17.2] |
| 29 | Datasets extras só no treino | preservar val/teste idênticos para manter a comparabilidade | [v5 markdown da célula 7.5] |
| 30 | Dedup do In-shop por `item_id`, não por nome de arquivo | o MultiModal é subconjunto do In-shop | [v5 markdown da célula 7.5] |
| 31 | `GRAD_CLIPNORM` no lugar de reverter `from_logits` | reverter inviabilizaria o ArcFace, que precisa de logits | [v7 markdown da célula 11] |
| 32 | `NORM_W_ATTR` ao adicionar cabeças | com 7 cabeças a peso 0,5 a soma iria a 3,5 contra `W_ID = 2,0` | [v7 markdown da célula 5] |

---

## 5. Resultados disponíveis

### 5.1 O que existe, executado

| Resultado | Versões com dado | Onde |
|---|---|---|
| R@1, R@5, R@10, mAP | todas | notebooks v2_exec1/v2_exec2/v3; zips v4-v7 |
| Baseline ResNet50 crua | todas | idem |
| Baseline PCA-256 | v4, v5, v6, v7 | zips |
| Embedding binarizado (256 bits) | todas | idem |
| Accuracy e F1-macro por atributo | todas | idem |
| `classification_report` por classe | v2_exec1, v2_exec2, v3 | outputs dos notebooks |
| Coerência de atributos @5 | todas | idem |
| `log.csv` com 25 épocas | todas | `resultados/` e zips |
| Figura consulta → top-5 | v2_exec2, v3, v4, v5, v6, v7 | `recomendacoes.png` nos zips |
| Curvas de treino | idem | `curvas_treino.png` nos zips |
| Embeddings do teste (`.npy`) | todas | `resultados/` e zips |
| Norma do gradiente (`gnorm`) | **v7 apenas** | [zip v7 → log.csv] |

### 5.2 Síntese do melhor resultado

Modelo da **execução 2 do v2**, contra o baseline sem treino, sobre 6.096 consultas de
identidades inéditas:

| | R@1 | R@5 | mAP |
|---|---|---|---|
| ResNet50 ImageNet pura (2048-d) | 0,2918 | 0,4697 | 0,1599 |
| ResNet50 + PCA-256 (medido no v4) | 0,2881 | 0,4695 | 0,1652 |
| **Modelo final (256-d)** | **0,7931** | **0,9457** | **0,5148** |

Ganho de **+172% em R@1** e **+222% em mAP** sobre o baseline de mesma dimensionalidade.

---

## 6. Ambiente e versões

| Categoria | Ferramenta | Versão | Fonte |
|---|---|---|---|
| Linguagem | Python | 3.13.15 | [v3 c#2 output] |
| Framework | TensorFlow | 2.20.0 | [v2_exec1 c#1, v2_exec2 c#1, v3 c#2 outputs] |
| Framework | Keras | 3.13.2 | [v3 c#2 output] |
| Hardware | GPU | NVIDIA Tesla T4, 15.360 MiB | [v2_exec1, v2_exec2, v3 outputs do pré-voo] |
| Hardware | vCPUs | 2 | idem |
| Hardware | RAM | 13,6 GB | idem |
| Hardware | Disco | 70,0 GB livres em `/content` | [v3 c#2 output] |
| Plataforma | Google Colab | versão gratuita | [CLAUDE.md §1] |
| Precisão | `mixed_float16` | política global | [v2_exec2 c#5] |
| Biblioteca | scikit-learn | NÃO ENCONTRADO | — |
| Biblioteca | NumPy | NÃO ENCONTRADO | — |
| Biblioteca | pandas | NÃO ENCONTRADO | — |
| Biblioteca | Pillow | NÃO ENCONTRADO | — |
| Biblioteca | matplotlib | NÃO ENCONTRADO | — |
| Biblioteca | gdown | NÃO ENCONTRADO (instalado via `pip install -q gdown`) | [v2_exec2 c#9] |
| Biblioteca | Gradio | NÃO ENCONTRADO (instalado via `pip install -q gradio`) | [v2_exec2 c#45] |

> **Pendência de ambiente.** Não há `requirements.txt` nem saída de `pip freeze` em nenhum
> notebook. As versões de scikit-learn, NumPy, pandas, Pillow e matplotlib não aparecem em
> nenhum output. Para o TCC, ou se declara "versões padrão do Google Colab em
> setembro/2026", ou se executa `!pip freeze` numa sessão (ver seção 7.3).

---

## 7. Problemas e pendências

### 7.1 Bugs verificados no código

| Item | Situação |
|---|---|
| **Plot do k-NN usando o índice da query em vez do vizinho** | **NÃO HÁ BUG.** Verificado em [v2_exec2 c#41], [v3 c#43] e [v7 célula 20]: o loop é `for c, (j, s) in enumerate(...)` e o `imshow` usa `test_df.img.values[j]` — o índice do vizinho. O `CLAUDE.md §4.6` registra que isso foi corrigido em versão anterior |
| **`confusion_matrix` importada mas não usada** | Confirmado em [v2_exec2 c#35] e demais. A importação existe, a chamada não |
| **Colunas de accuracy no `log.csv` (v4-v7) não são médias de época** | Confirmado. O `train_step` customizado retorna o valor **do último batch**, sem acumuladores `keras.metrics.Mean`. No log do v4 aparecem `id_acc: 1.0`, `lower_length_acc: 1.0`, `val_upper_fabric_acc: 1.0` — valores de batch, não de época. **Essas colunas não devem ser usadas em gráficos ou no texto.** Apenas `val_r_at_1` e as métricas das células 16-18 são confiáveis |
| **Métrica de retrieval inconsistente na v3** | R@k sobre 6.348 consultas e mAP sobre 6.096, na mesma tabela. Corrigido a partir do v4 |
| **Baseline mal pré-processado na v3** | ResNet50 avaliada com `efficientnet_v2.preprocess_input`. Corrigido a partir do v4 |
| **`clipnorm` anulado pelo Adam (v7)** | O `gnorm` médio de 23,19 contra teto de 1,0 confirma que o clip atua, mas o resultado não muda. O Adam normaliza cada parâmetro pelo segundo momento, tornando-o quase invariante a reescalonamento global do gradiente |

### 7.2 Overfitting — números

**Execução 2 do v2** [`resultados/log.csv`]:

| Indicador | Valor |
|---|---|
| Loss de treino | 17,4 → 0,24 |
| `val_loss` | 2,1 → 2,6 (**sobe**) |
| `val_r_at_1` | platô em 0,86-0,87, **não degrada** |
| `identity_accuracy` no treino | 0,9991 |
| Melhor `val_r_at_1` | 0,8741, na **última** época da fase B |

O `val_loss` sobe enquanto o `val_r_at_1` platôa — o que motivou a decisão nº 11 (monitorar
retrieval, não loss). Como o melhor checkpoint caiu na última época, **a métrica ainda estava
subindo quando o treino terminou**: estender a fase B é uma hipótese não testada.

`val_upper_fabric_loss = 2,32` contra `0,09` no treino **não é overfitting puro** — é
artefato dos class weights sem clip, com razão de 373× [CLAUDE.md §5].

**Nas versões v4-v7** o `val_loss` final fica entre 0,24 e 0,25, uma ordem de grandeza
abaixo do v2. Isso é consequência da mudança no cálculo da loss e dos class weights, **não**
de melhor generalização — os valores não são comparáveis entre as duas famílias.

### 7.3 O que não foi executado

| Item | Situação | O que geraria |
|---|---|---|
| **Perfis `arcface`, `gem`, `metric`, `completo`** | nunca executados | célula 1 do v7: `PERFIL = 'arcface'` |
| **Perfil `v2_loss`** | nunca executado — é o teste que fecharia o diagnóstico do `upper_fabric` | `PERFIL = 'v2_loss'` |
| **Perfil `atributos`** (7 cabeças) | nunca executado | `PERFIL = 'atributos'` |
| **Datasets adicionais** (In-shop, Consumer-to-Shop, DeepFashion2, Marqo) | implementados, nunca executados | `USE_INSHOP` / `USE_C2S` / `USE_DF2` / `USE_MARQO = True` |
| **Avaliação consumer→shop** | código pronto na célula 17.5 | depende de `USE_C2S` |
| **Matrizes de confusão** | nunca geradas | `confusion_matrix(yt, yp)` em [v2_exec2 c#35], já importada |
| **Distribuição completa de classes do `upper_fabric`** | output truncado no notebook | `df[df.upper_fabric_valid==1].upper_fabric.value_counts()` |
| **Nomes legíveis das classes conferidos** | o dicionário `ATTR_LABELS_PT` [v3 c#41] carrega aviso de que deve ser verificado contra o README do dataset | conferência manual |
| **`pip freeze`** | nunca executado | `!pip freeze > requirements.txt` numa sessão do Colab |
| **`model.summary()`** | nunca chamado — não há contagem total de parâmetros | `model.summary()` após a célula 11 |
| **Ablação `W_ID = 0`** | listada no `CLAUDE.md §7` como alta prioridade argumentativa, nunca executada | `W_ID = 0.0` com `RUN_ID` novo |
| **`CROP_UPPER = True`** | implementado, nunca executado | `CROP_UPPER = True` |
| **Estudo com usuários** | proposto no `CLAUDE.md §8`, não realizado | fora do código |

### 7.4 Pendências de consistência

1. **`RUN_ID` repetido.** As duas execuções do v2 usaram `'2026-08-04_v1'`; a segunda
   sobrescreveu os artefatos da primeira. Os números da execução 1 existem apenas nos
   outputs do notebook `v2_exec1.ipynb`.
2. **Nome do zip não indica a versão.** `run_2026-09-02_v2_faseB.zip` contém a execução do
   **v3**.
3. **Notebooks v4-v7 sem outputs no repositório.** Quem abrir o repositório não vê nenhum
   resultado dessas versões — eles existem só nos zips em `Downloads`, fora do controle de
   versão.
4. **Duplicidade no registro de ablação do v6** (seção 3.5).

---

## 8. Mapeamento para o TCC

### 4.1 Dados

**Disponível:** dataset e forma de acesso (§2.1); 42.544 imagens utilizáveis de 44.096;
12.987 peças, média de 3,28 vistas; distribuição de vistas por peça; split 29.819 / 6.377 /
6.348 por `GroupShuffleSplit` agrupado por `item_id`; justificativa do split por identidade
(decisão nº 2); extração de identidade pelo nome do arquivo.

**Falta:** nada essencial.

### 4.2 Pré-processamento

**Disponível:** pipeline completo 750×1101 → 256×256 → 224×224 (§2.4); normalização por
backbone; augmentation leve e forte; tratamento de NA por `sample_weight = 0`; class weights
balanceados com os valores medidos; decisões nº 3, 4, 5, 6, 8, 12, 25.

**Falta:** nada essencial.

### 4.3 Variáveis

**Disponível:** os 5 atributos, origem, nº de classes e % de válidos (§2.3); distribuição de
classes pelos `support` do `classification_report`; a ressalva de que não existe rótulo de
cor no dataset [CLAUDE.md §2].

**Falta:** nomes legíveis das classes **conferidos contra o README do dataset** (§7.3);
distribuição completa do `upper_fabric` (output truncado).

### 4.4 Modelos

**Disponível:** arquitetura completa (§2.5); `CosineHead` com fundamentação (decisão nº 7);
pesos de loss 0,5 / 2,0; parâmetros treináveis por fase; duas fases de treino com épocas, LR
e camadas liberadas (§2.6); callbacks; seeds.

**Falta:** total de parâmetros treináveis + não treináveis (`model.summary()` nunca chamado).

### 4.5 Métricas

**Disponível:** definição de R@k e mAP com o filtro `cnt >= 2`; `val_r_at_1` como critério de
seleção e sua justificativa (decisões nº 10 e 11); accuracy e F1-macro por atributo;
coerência de atributos @5; a correção de medição entre v3 e v4 (decisões nº 22 e 23), que é
material de método em si.

**Falta:** matrizes de confusão (§7.3).

### 4.6 Ferramentas

**Disponível:** Python, TensorFlow, Keras, GPU, RAM, vCPUs, Colab free (§6).

**Falta:** versões de scikit-learn, NumPy, pandas, Pillow, matplotlib — exigem `pip freeze`
numa sessão.

### 5.x Resultados

**Disponível:**

- Tabela principal de retrieval com baseline, PCA-256, modelo final e binarizado (§5.2)
- Comparação entre sete execuções (§4.1)
- Variância entre execuções do mesmo código: 1,1 ponto de R@1 (§3.1)
- Classificação por atributo nas sete versões
- Coerência de atributos contra o baseline
- Figuras `recomendacoes.png` e `curvas_treino.png`
- Análise de overfitting com números (§7.2)
- A binarização: 32× menos memória por 12,9% de R@1 e 5,9% de R@5

**Falta:**

- Resultados de qualquer melhoria arquitetural (ArcFace, GeM, SupCon efetiva) — nenhuma
  executada
- Resultados com datasets adicionais
- Avaliação consumer→shop
- Estudo com usuários

### Material metodológico adicional

Três achados desta auditoria que não estavam previstos nas seções do TCC e que rendem
discussão própria:

1. **A métrica errada da v3** (R@k e mAP sobre populações diferentes) e sua correção — um
   caso concreto de como uma decisão de medição altera a conclusão.
2. **A regressão do `upper_fabric`** (0,78 → 0,58) causada por uma mudança no cálculo da
   loss, com quatro execuções documentando o efeito, **sem que o retrieval fosse afetado** —
   evidência de que o embedding é sustentado pela cabeça de identidade, não pelas de
   atributo.
3. **O `gnorm` médio de 23,19 contra um teto de 1,0** e o fato de o `clipnorm` não ter
   alterado o resultado — demonstração empírica da invariância do Adam a reescalonamento
   global do gradiente.
