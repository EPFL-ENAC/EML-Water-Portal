# Both stages start from Chainguard's Wolfi base: glibc, few packages, patched
# daily, so the venv is built against the libc and the Python it runs on.
# The digest pins the content of the tag.
FROM cgr.dev/chainguard/wolfi-base:latest@sha256:cfff18f50a493b2187d38f35387a4ba2c906ecbc9fc80c3434fdb526837ed063 AS builder

# git fetches the git dependencies. The compiler builds a package that has no
# wheel for the platform. Builder only.
RUN apk add --no-cache python-3.11 python-3.11-dev py3.11-pip git build-base

ENV POETRY_VERSION=2.1.3
RUN python3.11 -m venv /opt/poetry \
    && /opt/poetry/bin/pip install --no-cache-dir "poetry==$POETRY_VERSION"

WORKDIR /app
# Poetry installs into this venv, which has no pip.
RUN python3.11 -m venv --without-pip /app/.venv
ENV VIRTUAL_ENV=/app/.venv PATH="/app/.venv/bin:$PATH"

COPY poetry.lock pyproject.toml /app/
RUN /opt/poetry/bin/poetry config virtualenvs.create false \
    && /opt/poetry/bin/poetry config installer.max-workers 10 \
    && /opt/poetry/bin/poetry install --no-interaction --no-root --only main

# Runtime: Python and the venv only, no poetry, no pip, no git.
FROM cgr.dev/chainguard/wolfi-base:latest@sha256:cfff18f50a493b2187d38f35387a4ba2c906ecbc9fc80c3434fdb526837ed063

RUN apk upgrade --no-cache && apk add --no-cache python-3.11 libstdc++

WORKDIR /app
COPY --from=builder /app/.venv /app/.venv
COPY start.sh /app/
COPY api /app/api

# The image's nonroot user, numeric so k8s runAsNonRoot can verify it.
USER 65532:65532
ENV PATH="/app/.venv/bin:$PATH" PYTHONPATH="/app" PYTHONUNBUFFERED=1
EXPOSE 8000

ENTRYPOINT ["sh", "start.sh"]
