# Cópia legível do código que, no notebook notebooks/execucoes/tcc_recalculo_map_e_verificacoes.ipynb,
# estava codificado em base64 (célula 12). O código abaixo é o decodificado, sem alterações.
# O que faz: Extrai embeddings da ResNet50 ImageNet sem ajuste (baseline) e calcula as métricas com e sem a correção.
# Dependências: usa np, pd e retrieval_metrics, definidos antes no notebook (veja recalculo_map.py);
# também precisa de img256/ e 2026-08-04_v1/emb_test_index.csv. No notebook, era gravado em step4.py.
# ----------------------------------------------------------------------------
import tensorflow as tf, os
idx = pd.read_csv('2026-08-04_v1/emb_test_index.csv')
print('colunas:', list(idx.columns), len(idx))
print('existem:', sum(os.path.exists('img256/' + p) for p in idx.img))
net = tf.keras.applications.ResNet50(weights='imagenet', include_top=False, pooling='avg')
pre = tf.keras.applications.resnet50.preprocess_input
def load(p):
    x = tf.image.decode_jpeg(tf.io.read_file(p), 3)
    return pre(tf.cast(tf.image.resize(x, (224, 224)), tf.float32))
ds = tf.data.Dataset.from_tensor_slices('img256/' + idx.img).map(load).batch(64)
eb = net.predict(ds, verbose=2).astype('float32')
eb /= np.linalg.norm(eb, axis=1, keepdims=True)
np.save('emb_base_test.npy', eb)
print('bug:', retrieval_metrics(eb, idx.item_id.values, fix=False))
print('ok :', retrieval_metrics(eb, idx.item_id.values, fix=True))
