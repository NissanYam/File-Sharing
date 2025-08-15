from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from datetime import datetime
import uvicorn
import boto3
# import psycopg2

app = FastAPI(title="File Sharing API")

# # חיבור ל־S3
s3 = boto3.client('s3')
BUCKET = "nisan-file-share"
#
# # חיבור ל־RDS
# conn = psycopg2.connect(
#     host="RDS_ENDPOINT",
#     database="postgres",
#     user="admin",
#     password="PASSWORD"
# )
# cur = conn.cursor()


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload a file to S3.
    """
    s3_key = f"{datetime.now().timestamp()}_{file.filename}"

    # s3.upload_fileobj(file.file, BUCKET, s3_key)
    # cur.execute(
    #     "INSERT INTO files (filename, s3_key, owner_id, upload_date) VALUES (%s, %s, %s, %s)",
    #     (file.filename, s3_key, 1, datetime.now())
    # )
    # conn.commit()

    return JSONResponse(content={"message": "File uploaded", "s3_key": s3_key})


@app.get("/files")
async def list_files():
    """
    Get a list of files for the current user.
    """
    # cur.execute("SELECT filename, s3_key FROM files WHERE owner_id = %s", (1,))
    # rows = cur.fetchall()
    # urls = []
    # for filename, key in rows:
    #     url = s3.generate_presigned_url(
    #         "get_object",
    #         Params={"Bucket": BUCKET, "Key": key},
    #         ExpiresIn=3600
    #     )
    #     urls.append({"filename": filename, "url": url})
    # return urls
    return {"files": []}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
