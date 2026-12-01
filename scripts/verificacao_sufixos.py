# Cópia legível do código que, no notebook notebooks/execucoes/tcc_recalculo_map_e_verificacoes.ipynb,
# estava codificado em base64 (célula 5). O código abaixo é o decodificado, sem alterações.
# O que faz: Verifica o particionamento: recria a divisão por item_id, confere que reproduz o teste salvo e mede
# quantas peças de teste têm uma variante de cor (mesmo id-base, sufixo -01, -02) no treino/validação,
# quantos erros de top-1 devolvem essa variante e o R@1 contando a variante como acerto.
# Dependências: pasta img256/ (extraída de img256.tar, NÃO versionado) e 2026-08-04_v1/emb_test*.
# No notebook, este código era gravado em leak.py e executado com exec().
# ----------------------------------------------------------------------------
import os, re, numpy as np, pandas as pd
from sklearn.model_selection import GroupShuffleSplit
imgs = sorted(os.listdir('img256'))
df = pd.DataFrame({'img': imgs})
df['item_id'] = df.img.str.replace(r'_\d+_[a-zA-Z]+\.jpg$', '', regex=True)
def gs(frame, frac, seed):
    a, b = next(GroupShuffleSplit(n_splits=1, test_size=frac, random_state=seed).split(frame, groups=frame.item_id))
    return frame.iloc[a].reset_index(drop=True), frame.iloc[b].reset_index(drop=True)
tr, tmp = gs(df, 0.30, 42); va, te = gs(tmp, 0.50, 42)
idx = pd.read_csv('2026-08-04_v1/emb_test_index.csv')
print('imagens:', len(df), '| treino/val/teste:', len(tr), len(va), len(te))
print('teste reproduzido == emb_test_index:', set(te.img) == set(idx.img))
base = lambda s: s.str.replace(r'-\d+$', '', regex=True)
for f in (tr, va, te, idx): f['base'] = base(f.item_id)
print('pecas teste:', idx.item_id.nunique(), '| ids-base teste:', idx.base.nunique())
vc = idx.groupby('base').item_id.nunique()
sib = vc[vc > 1].index
print('pecas do teste com irma no proprio teste: %d de %d (%.1f%%)' % (idx[idx.base.isin(sib)].item_id.nunique(), idx.item_id.nunique(), 100*idx[idx.base.isin(sib)].item_id.nunique()/idx.item_id.nunique()))
tb = set(tr.base); vb = set(va.base)
cross_tr = idx[idx.base.isin(tb)].item_id.nunique()
cross_va = idx[idx.base.isin(vb)].item_id.nunique()
print('pecas do teste cujo id-base aparece no TREINO: %d (%.1f%%)' % (cross_tr, 100*cross_tr/idx.item_id.nunique()))
print('pecas do teste cujo id-base aparece na VALIDACAO: %d' % cross_va)
num = lambda s: s.str.extract(r'(id_\d+)')[0]
print('pecas do teste cujo id numerico aparece no treino:', idx[num(idx.item_id).isin(set(num(tr.item_id)))].item_id.nunique())
# erros top-1 que devolvem a irma
e = np.load('2026-08-04_v1/emb_test.npy').astype('float32'); e /= np.linalg.norm(e, axis=1, keepdims=True)
ids = idx.item_id.values; bs = idx.base.values
from collections import Counter
cnt = Counter(ids); q = np.array([cnt[i] >= 2 for i in ids])
S = e @ e.T; np.fill_diagonal(S, -np.inf); nn = S.argmax(1)
err = q & (ids[nn] != ids)
sis = err & (bs[nn] == bs)
print('consultas %d | erros top-1 %d | erros que devolvem a irma %d (%.1f%%)' % (q.sum(), err.sum(), sis.sum(), 100*sis.sum()/err.sum()))
# R@1 se irma contasse como acerto
print('R@1 oficial %.4f | R@1 contando irma como acerto %.4f' % ((ids[nn][q] == ids[q]).mean(), (bs[nn][q] == bs[q]).mean()))
# pares para inspecao: teste x treino (mesmo id-base)
rng = np.random.default_rng(0)
pares = []
cands = sorted(set(idx.base) & tb); rng.shuffle(cands)
for b in cands[:12]:
    a = idx[idx.base == b].sort_values('img').img.iloc[0]; c = tr[tr.base == b].sort_values('img').img.iloc[0]; pares.append(('teste x treino', a, c))
cands2 = list(sib); rng.shuffle(cands2)
for b in cands2[:8]:
    its = sorted(idx[idx.base == b].item_id.unique())[:2]
    a = idx[idx.item_id == its[0]].sort_values('img').img.iloc[0]; c = idx[idx.item_id == its[1]].sort_values('img').img.iloc[0]; pares.append(('teste x teste', a, c))
from PIL import Image, ImageDraw
W = 160; H = 160
grid = Image.new('RGB', (4 * W + 30, 10 * (H + 18)), 'white'); d = ImageDraw.Draw(grid)
for k, (tipo, a, c) in enumerate(pares):
    r, col = divmod(k, 2); x0 = col * (2 * W + 30); y0 = r * (H + 18)
    grid.paste(Image.open('img256/' + a).resize((W, H)), (x0, y0 + 16)); grid.paste(Image.open('img256/' + c).resize((W, H)), (x0 + W, y0 + 16))
    d.text((x0 + 2, y0 + 2), '%d %s' % (k + 1, tipo), fill='black')
grid.save('pares.png'); pd.DataFrame(pares, columns=['tipo', 'img_a', 'img_b']).to_csv('pares.csv', index=False)
print('grade salva: pares.png')
