import uuid
from io import BytesIO
from pathlib import Path
from PIL import Image , ImageOps


PROFILE_PICS_DIR = Path("media/profile_pics")


def process_profile_image(content: bytes) -> str:
    with Image.open(BytesIO(content)) as original:
        img = ImageOps.exif_transpose(original)

        img = ImageOps.fit(img, (300, 300), method=Image.Resampling.LANCZOS)

        if img.mode in ("RGBA", "LA", "P"):
            img = img.convert("RGB")
            
        output = BytesIO()
        img.save(output, format="JPEG", quality=85, optimize=True)
            
    return output.getvalue()
