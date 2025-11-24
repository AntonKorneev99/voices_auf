import os
from pydub import AudioSegment

# Укажите пути к папкам
input_folder = "voices"  # Замените на ваш путь
output_folder = "voices_wav"  # Замените на ваш путь

# Создаем выходную папку, если она не существует
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Конвертируем все OGG файлы
for filename in os.listdir(input_folder):
    if filename.lower().endswith('.ogg'):
        input_path = os.path.join(input_folder, filename)
        output_filename = os.path.splitext(filename)[0] + '.wav'
        output_path = os.path.join(output_folder, output_filename)

        try:
            # Загружаем и конвертируем
            audio = AudioSegment.from_ogg(input_path)
            audio.export(output_path, format="wav")
            print(f"Конвертирован: {filename} -> {output_filename}")
        except Exception as e:
            print(f"Ошибка с файлом {filename}: {e}")


print("Все файлы обработаны!")
