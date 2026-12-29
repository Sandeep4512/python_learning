import boto3
import os

s3 = boto3.client("s3")

file_name = r"D:\Python +AI learning\foundation of python\FastAPI\firstBuilding.py"
object_name = "firstBuilding.py"
bucket_name = "devops-ai-powered-texting"

if os.path.exists(file_name):
    print(f"File '{file_name}' exists. Proceeding with upload.")

    response = s3.upload_file(file_name, bucket_name, object_name)

    print("File uploaded successfully!")

else:
    print(f"File '{file_name}' does not exist. Upload aborted.")
    