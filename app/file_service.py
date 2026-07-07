import boto3
from uuid import uuid4
from .config import settings
from fastapi import UploadFile

railway_bucket = boto3.client(
    "s3",
    aws_access_key_id=settings.BUCKET_ACCESS_KEY_ID,
    aws_secret_access_key=settings.BUCKET_SECRET_ACCESS_KEY,
    endpoint_url=settings.BUCKET_ENDPOINT_URL,
    region_name="auto",
) # Railway bucket storage is compatible with the S3 client library

def upload_file(file: UploadFile):
    key = f"uploads/{uuid4()}-{file.filename}"
    
    railway_bucket.upload_fileobj(
        file.file, 
        settings.BUCKET_NAME, 
        key, 
        ExtraArgs={
            "ContentType": file.content_type
        }
    )

    return key