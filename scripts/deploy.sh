#!/usr/bin/env bash

set -euo pipefail

S3_PREFIX="${S3_PREFIX:-s3://my-bucket/glue}"
JOB_NAME="${JOB_NAME:-sample_job.py}"

uv build

WHEEL_PATH=$(ls dist/*.whl | head -n 1)

aws s3 cp "${WHEEL_PATH}" "${S3_PREFIX}/libs/"
aws s3 cp "glue_jobs/${JOB_NAME}" "${S3_PREFIX}/jobs/${JOB_NAME}"

echo "Uploaded ${WHEEL_PATH} to ${S3_PREFIX}/libs/"
echo "Uploaded glue_jobs/${JOB_NAME} to ${S3_PREFIX}/jobs/${JOB_NAME}"
echo "Glue job parameter: --extra-py-files ${S3_PREFIX}/libs/$(basename "${WHEEL_PATH}")"
