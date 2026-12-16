import os
from supabase import create_client
from dotenv import load_dotenv
import uuid

load_dotenv()

SUPABASE_URL =os.getenv("SUPABASE_URL")
SUPABASE_SECRET_KEY=os.getenv("SUPABASE_SECRET_KEY")
SUPABASE_BUCKET=os.getenv("SUPABASE_BUCKET")

if not SUPABASE_URL or not SUPABASE_SECRET_KEY or not SUPABASE_BUCKET:
    raise ValueError("Missing Supabase environment variables")


supabase = create_client(
    SUPABASE_URL,
    SUPABASE_SECRET_KEY
)

def upload_profile_image(image_bytes: bytes) -> str:
    filename = f"{uuid.uuid4().hex}.jpg"
    file_path = f"profile_pics/{filename}"

    supabase.storage.from_(SUPABASE_BUCKET).upload(
        path=file_path,
        file=image_bytes,
        file_options={
            "content-type": "image/jpeg",
            "upsert": "false"
        }
    )

    return file_path

def delete_profile_image(file_path: str | None) -> None:
    if not file_path:
        return

    supabase.storage.from_(SUPABASE_BUCKET).remove([file_path])
    
    
def get_profile_image_url(file_path: str | None) -> str | None:
    if not file_path:
        return None

    return supabase.storage.from_(SUPABASE_BUCKET).get_public_url(file_path)