# Project Plan

## Goals
- Provide a reusable Python library package and AWS Glue job scripts.
- Use uv for dependency management.
- Enable testing via pytest and Docker (Glue 5.0).
- Keep structure and naming simple and conventional.

## Structure
- src/uv_glue/: reusable library code
- glue_jobs/: AWS Glue entrypoints
- tests/: pytest tests for library and job logic
- docker/: Dockerfile for Glue 5.0 pytest runs

## Steps
1. Add pyproject.toml configured for uv, pytest, and metadata.
2. Add .gitignore for Python, uv, pytest, and Docker.
3. Implement minimal reusable classes in src/uv_glue/.
4. Add a single sample Glue job in glue_jobs/.
5. Add pytest tests for library + Glue job logic.
6. Add Dockerfile for Glue 5.0 pytest execution.
7. Document usage, tests, and S3 deployment commands.
