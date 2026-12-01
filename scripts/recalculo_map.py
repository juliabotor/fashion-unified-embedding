# Cópia legível do código que, no notebook notebooks/execucoes/tcc_recalculo_map_e_verificacoes.ipynb,
# estava codificado em base64 (célula 4). O código abaixo é o decodificado, sem alterações.
# O que faz: Recalcula Recall@k e mAP (com a correção fix=True) a partir dos embeddings salvos de cada run.
# O erro corrigido: no cálculo original, a própria imagem de consulta entrava como item relevante
# no fim do ranking, o que reduzia o AP. A correção é o parâmetro fix=True de retrieval_metrics.
# Dependências: <run>/emb_test.npy e <run>/emb_test_index.csv de cada run (arquivo map_fix.zip,
# que NÃO está neste repositório). No notebook, este código era gravado em step2.py e executado com exec().
# ----------------------------------------------------------------------------
import numpy as np, pandas as pd
from collections import Counter

def retrieval_metrics(emb, item_ids, ks=(1, 5, 10), block=512, fix=True):
    ids = np.asarray(item_ids); N = len(ids); cnt = Counter(ids)
    qok = np.array([cnt[i] >= 2 for i in ids])
    rec = {k: [] for k in ks}; aps = []
    for s in range(0, N, block):
        S = emb[s:s + block] @ emb.T
        for r in range(S.shape[0]):
            S[r, s + r] = -np.inf
        order = np.argsort(-S, axis=1)
        rel = ids[order] == ids[s:s + block, None]
        if fix:
            rel &= order != (s + np.arange(len(order)))[:, None]
        for r in range(S.shape[0]):
            if not qok[s + r]: continue
            rr = rel[r]
            for k in ks: rec[k].append(bool(rr[:k].any()))
            pos = np.flatnonzero(rr)
            aps.append(float(((np.arange(len(pos)) + 1) / (pos + 1)).mean()))
    out = {f'R@{k}': round(float(np.mean(rec[k])), 4) for k in ks}
    out['mAP'] = round(float(np.mean(aps)), 4); out['n_queries'] = int(qok.sum())
    return out

def binarizar(e):
    b = np.sign(e); b[b == 0] = 1
    return (b / np.sqrt(e.shape[1])).astype('float32')

runs = ['2026-11-01_v6_completo', '2026-08-04_v1', '2026-09-23_v5_base',
        '2026-09-10_v4_base', '2026-09-25_v6_base', '2026-09-27_v7_base', '2026-09-02_v2']
linhas = []
for run in runs:
    e = np.load(f'{run}/emb_test.npy').astype('float32')
    e /= np.linalg.norm(e, axis=1, keepdims=True)
    ids = pd.read_csv(f'{run}/emb_test_index.csv').item_id.values
    for nome, x in [('float32', e), ('binarizado', binarizar(e))]:
        bug = retrieval_metrics(x, ids, fix=False)
        ok = retrieval_metrics(x, ids, fix=True)
        linhas.append({'run': run, 'variante': nome, 'dim': x.shape[1],
                       'R@1': ok['R@1'], 'R@5': ok['R@5'], 'R@10': ok['R@10'],
                       'R@1_bug': bug['R@1'],
                       'mAP_com_bug': bug['mAP'], 'mAP_corrigido': ok['mAP'],
                       'n_queries': ok['n_queries']})
        print(run, nome, 'ok', flush=True)
pd.set_option('display.width', 250)
df = pd.DataFrame(linhas); print(df.to_string()); df.to_csv('map_corrigido.csv', index=False)
