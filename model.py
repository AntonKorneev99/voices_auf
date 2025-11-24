from speechbrain.inference import EncoderClassifier
import torchaudio

try:
    # Используем новый синтаксис
    classifier = EncoderClassifier.from_hparams(
        source="speechbrain/spkrec-ecapa-voxceleb",
        savedir="pretrained_models/spkrec-ecapa-voxceleb"
    )
    print("Классификатор успешно загружен!")

except Exception as e:
    print(f"Ошибка: {e}")