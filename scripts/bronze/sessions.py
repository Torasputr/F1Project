from dotenv import load_dotenv
import os
from urllib.request import urlopen
import json
import pandas as pd
from io import BytesIO
from google.cloud import storage
import logging

load_dotenv()

SEASON = int(os.getenv("SEASON", ""))
LINK = f"https://api.openf1.org/v1/sessions?year={SEASON}"
GCS_BUCKET = os.getenv("GCS_BUCKET", "").strip()
GCS_MEDAL_PUSH = os.getenv("GCS_MEDAL_PUSH", "").strip()
GCS_BLOB_PATH = f"{GCS_MEDAL_PUSH}/season={SEASON}/sessions.parquet"

logger = logging.getLogger(__name__)


def upload_parquet(df, BUCKET, blob_path):
    buf = BytesIO()
    df.to_parquet(buf, index=False)
    buf.seek(0)

    client = storage.Client()
    bucket = client.bucket(BUCKET)
    blob = bucket.blob(blob_path)
    blob.upload_from_file(
        buf, content_type="application/vnd.apache.parquet", size=len(buf.getvalue())
    )


def main():
    logger.info(f"Fetching Meetings for the {SEASON} season")
    with urlopen(LINK) as resp:
        raw = resp.read().decode("UTF-8")
    data = json.loads(raw)

    logger.info(f"Converting data to pandas DataFrame")
    df = pd.DataFrame(data)

    logger.info(f"Uploading DataFrame to GCS")
    upload_parquet(df, GCS_BUCKET, GCS_BLOB_PATH)
    logger.info(f"Uploaded DataFrame to GCS")


if __name__ == "__main__":
    main()
