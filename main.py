from speechbrain.pretrained import EncoderClassifier
import torchaudio
from sklearn.metrics.pairwise import cosine_similarity

import warnings
warnings.filterwarnings("ignore")

classifier = EncoderClassifier.from_hparams(
    source="speechbrain/spkrec-ecapa-voxceleb"
)

signal, fs = torchaudio.load("voices_wav/VOVA_1.wav")
emb_1 = classifier.encode_batch(signal)  # shape: [1, 192]
vector_1 = emb_1.squeeze().detach().numpy()

signal, fs = torchaudio.load("voices_wav/SID_2.wav")
emb_2 = classifier.encode_batch(signal)  # shape: [1, 192]
vector_2 = emb_2.squeeze().detach().numpy()


score = cosine_similarity([vector_1], [vector_2])[0][0]
print("cosine similarity:", score)
print('new_print')