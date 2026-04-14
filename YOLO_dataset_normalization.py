import shutil
from pathlib import Path

# Path to the original dataset (downloaded location)
source_dataset = Path("C:/Users/gabriel.santos/Downloads/playingcards public dataset")

# Base path where the organized dataset will be created
path_base = Path("dataset")

# Create folder structure for YOLO format: images/labels with train, val, test
for split in ["train", "val", "test"]:
    (path_base / "images" / split).mkdir(parents=True, exist_ok=True)
    (path_base / "labels"/ split).mkdir(parents=True, exist_ok=True)


# Mapping between source folder names and target folder names
folders = {
    "train": "train",
    "valid": "val",
    "test": "test"
}


# Copy images and labels into the correct destination folders
for source_folder, target_folder in folders.items():

    # Define source paths for images and labels to list it
    source_images_path = source_dataset / source_folder / "images"
    source_labels_path = source_dataset / source_folder / "labels"

    # Get list of all .jpg images in the source folder
    image_list = list(source_images_path.glob("*.jpg"))

    # Iterate in each image of the list
    for image_path in image_list:

        # Destination path for the image
        images_path_destino = path_base / "images" / target_folder / image_path.name

        # Build corresponding label filename (.txt) based on image name
        nome_label = image_path.stem + ".txt"

        # Source and destination paths for the label file builded
        label_origem = source_labels_path / nome_label
        labels_path_destino = path_base / "labels" / target_folder / nome_label


        # Copy image file to destination
        shutil.copy(image_path, images_path_destino) 

        # Copy label file if it exists
        if label_origem.exists():
            shutil.copy(label_origem, labels_path_destino) 
        
        else:
            print(f"Label não encontrada para {image_path.name}")