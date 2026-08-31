from PIL import Image
from pathlib import Path

# Folder containing your images
input_folder = Path("Members\ExCom")

# Supported image formats
extensions = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif"}

for image_path in input_folder.iterdir():
    if image_path.suffix.lower() not in extensions:
        continue

    try:
        with Image.open(image_path) as img:
            # Convert to RGB for formats like PNG with transparency
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGBA")
            else:
                img = img.convert("RGB")

            output_path = image_path.with_suffix(".webp")

            img.save(
                output_path,
                "WEBP",
                quality=85,
                method=6
            )

            print(f"Converted: {image_path.name} → {output_path.name}")

    except Exception as e:
        print(f"Error processing {image_path.name}: {e}")

print("Done!")