import logging
import os
from dotenv import load_dotenv
from urllib.request import urlopen
import json
import pandas as pd
from io import BytesIO
from google.cloud import storage
from urllib.error import HTTPError, URLError
import sys

load_dotenv()

SEASON = int(os.getenv("SEASON", ""))
GCS_BUCKET = os.getenv("GCS_BUCKET", "").strip()
GCS_MEDAL_PUSH = os.getenv("GCS_MEDAL_PUSH", "").strip()
BLOB_PATH = f"{GCS_MEDAL_PUSH}/season={SEASON}/meetings.parquet"
LINK = f"https://api.openf1.org/v1/meetings?year={SEASON}"

logger = logging.getLogger(__name__)


def _configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S",
    )


def upload_parquet(df, bucket, path):
    buf = BytesIO()
    df.to_parquet(buf, index=False)
    buf.seek(0)
    payload = buf.getvalue()

    client = storage.Client()
    bucket = client.bucket(bucket)
    blob = bucket.blob(path)
    blob.upload_from_file(
        BytesIO(payload),
        content_type="application/vnd.apache.parquet",
        size=len(payload),
    )


def main():
    _configure_logging()
    logger.info(f"Fetching meetings for season: {SEASON}")

    try:
        with urlopen(LINK, timeout=120) as resp:
            raw = resp.read().decode("UTF-8")
        data = json.loads(raw)
        if not isinstance(data, list):
            raise TypeError(f"Expected list, got {type(data)}")
        df = pd.DataFrame(data)
        logger.info(f"Rows: {len(df)}")
        upload_parquet(df, GCS_BUCKET, BLOB_PATH)
        logger.info(f"Uploaded to GCS")
    except (HTTPError, URLError, OSError, ValueError, TypeError):
        logger.exception("Meetings Bronze Failed")
        return 1


if __name__ == "__main__":
    sys.exit(main() or 0)
