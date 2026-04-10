import shutil
from pathlib import Path

dataset_origem = Path("C:/Users/gabriel.santos/Downloads/playingcards public dataset")

path_base = Path("dataset")

#Criando pastas
for split in ["train", "val", "test"]:
    (path_base / "images" / split).mkdir(parents=True, exist_ok=True)
    (path_base / "labels"/ split).mkdir(parents=True, exist_ok=True)


pastas = {
    "train": "train",
    "valid": "val",
    "test": "test"
}


#Copiar imagens e labels para as pastas de destino
for pasta_origem, pasta_destino in pastas.items():

    #define o caminho dos dados de origem para listagem
    images_path_origem = dataset_origem / pasta_origem / "images"
    labels_path_origem = dataset_origem / pasta_origem / "labels"

    image_list = list(images_path_origem.glob("*.jpg"))


    for image_path in image_list:

        #caminho da pasta de destino
        images_path_destino = path_base / "images" / pasta_destino / image_path.name

        #pega e copia a label (txt) correspondente a imagem (jpg) copiada
        nome_label = image_path.stem + ".txt"
        label_origem = labels_path_origem / nome_label
        labels_path_destino = path_base / "labels" / pasta_destino / nome_label

        #copia a imagem
        shutil.copy(image_path, images_path_destino) 

        #copia label (se existir)
        if label_origem.exists():
            shutil.copy(label_origem, labels_path_destino) 
        
        else:
            print(f"Label não encontrada para {image_path.name}")