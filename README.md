# uv-glue

Reusable Python library classes and AWS Glue job scripts, managed with uv.

## Project layout
- src/uv_glue/: reusable library code
- glue_jobs/: Glue job entrypoints
- tests/: pytest tests
- docker/: Dockerfile for local Glue 5.0 pytest runs

## Setup with uv
```bash
uv venv
uv pip install -e .[dev]
```

## Run tests locally
```bash
uv run pytest
```

## Run tests in Docker (Glue 5.0)
```bash
docker build -t uv-glue-test -f docker/Dockerfile .
docker run --rm uv-glue-test
```

## Deploy Glue jobs to S3
```bash
aws s3 cp glue_jobs/ s3://my-bucket/glue/jobs/ --recursive
```

## Deploy library to S3 (recommended: wheel)
Build the wheel locally and upload it, then reference it via `--extra-py-files`.

```bash
uv build
aws s3 cp dist/uv_glue-0.1.0-py3-none-any.whl s3://my-bucket/glue/libs/uv_glue-0.1.0-py3-none-any.whl
```

Or use the helper script (env vars optional):
```bash
S3_PREFIX=s3://my-bucket/glue JOB_NAME=sample_job.py ./scripts/deploy.sh
```

Configure the Glue job with:
- Script location: `s3://my-bucket/glue/jobs/sample_job.py`
- Job parameters: `--extra-py-files s3://my-bucket/glue/libs/uv_glue-0.1.0-py3-none-any.whl`

## Alternative: zip library (simple, manual)
```bash
python -m zipfile -c uv_glue.zip src/uv_glue
aws s3 cp uv_glue.zip s3://my-bucket/glue/libs/uv_glue.zip
```
