from sklearn.model_selection import train_test_split
import shutil
from pathlib import Path

imagens_path_original = Path("C:/Users/gabriel.santos/Downloads/Projeto visão computacional/label-studio-cartas/images")
labels_path_original = Path("C:/Users/gabriel.santos/Downloads/Projeto visão computacional/label-studio-cartas/labels")

db = Path("dataset")

#Criando pastas
(db / "images" / "train").mkdir(parents=True, exist_ok=True)
(db / "images"/ "val").mkdir(parents=True, exist_ok=True)
(db / "images" / "test").mkdir(parents=True, exist_ok=True)

(db / "labels" / "train").mkdir(parents=True, exist_ok=True)
(db / "labels"/ "val").mkdir(parents=True, exist_ok=True)
(db / "labels" / "test").mkdir(parents=True, exist_ok=True)


#Listando as imagens
images = list(imagens_path_original.glob("*.jpg"))


#Dividindo em treino, validação e teste (70, 20, 10)
train_images, val_test = train_test_split(images, test_size=0.3, random_state=42)
val_images, test_images = train_test_split(val_test, test_size=0.33, random_state=42)


pastas = {
    "train": train_images,
    "val": val_images,
    "test": test_images}


#Copiar imagens e labels
for split, image_list in pastas.items():
    for image_path in image_list:

        #caminho destino
        images_path_destino = db / "images" / split / image_path.name

        #pega a label (txt) correspondente a imagem (jpg)
        nome_label = image_path.stem + ".txt"
        label_origem = labels_path_original/nome_label
        labels_path_destino = db / "labels" / split / nome_label

        print("Destino:", images_path_destino)
        print("Existe pasta?", images_path_destino.parent.exists())

        shutil.copy(image_path, images_path_destino) 

        if label_origem.exists():
            shutil.copy(label_origem, labels_path_destino) 
        
        else:
            print(f"Label não encontrada para {image_path.name}")