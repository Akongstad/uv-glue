FROM amazon/aws-glue-libs:5

WORKDIR /workspace

ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

USER root

COPY pyproject.toml README.md ./
COPY src/ ./src/
COPY glue_jobs/ ./glue_jobs/
COPY tests/ ./tests/

RUN python -m pip install --upgrade pip setuptools wheel && \
    pip install -e .[dev] && \
    chown -R hadoop:hadoop /workspace

USER hadoop

ENTRYPOINT ["bash", "-lc"]
CMD ["python -m pytest -q"]
