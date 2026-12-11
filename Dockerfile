FROM --platform=linux/amd64 python:3.11.18-slim-trixie@sha256:b701198cb708b68d9413ca67d6311bd97c9389a2c5fe4da0511fc652642366cd

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

RUN set -eux; \
    apt-get update; \
    apt-get install -y --no-install-recommends \
      'libc6=2.41-12+deb13u6' \
      'libc-bin=2.41-12+deb13u6' \
      'openssl=3.5.10-1~deb13u1' \
      'libssl3t64=3.5.10-1~deb13u1' \
      'openssl-provider-legacy=3.5.10-1~deb13u1'; \
    dpkg-query -W -f='${Version}\n' libc6 \
      | grep -Fx '2.41-12+deb13u6'; \
    dpkg-query -W -f='${Version}\n' libc-bin \
      | grep -Fx '2.41-12+deb13u6'; \
    dpkg-query -W -f='${Version}\n' openssl \
      | grep -Fx '3.5.10-1~deb13u1'; \
    dpkg-query -W -f='${Version}\n' libssl3t64 \
      | grep -Fx '3.5.10-1~deb13u1'; \
    dpkg-query -W -f='${Version}\n' openssl-provider-legacy \
      | grep -Fx '3.5.10-1~deb13u1'; \
    apt-get download 'zlib1g=1:1.3.dfsg+really1.3.1-1+deb13u1'; \
    DEB_FILE="$(find . -maxdepth 1 -type f -name 'zlib1g_*_amd64.deb' -print -quit)"; \
    test -n "$DEB_FILE"; \
    printf '%s  %s\n' \
      '8c27c342230503b73dfde629642c3b352e87b554e06d60cf58772f236a305ceb' \
      "$DEB_FILE" \
      | sha256sum -c -; \
    dpkg -i "$DEB_FILE"; \
    apt-get install -y --no-install-recommends \
      'libzstd1=1.5.7+dfsg-1+deb13u1'; \
    dpkg-query -W -f='${Version}\n' libzstd1 \
      | grep -Fx '1.5.7+dfsg-1+deb13u1'; \
    dpkg-query -W zlib1g \
      | grep -F '1:1.3.dfsg+really1.3.1-1+deb13u1'; \
    rm -f "$DEB_FILE"; \
    rm -rf /var/lib/apt/lists/*
    
COPY requirements-lock.txt ./requirements-lock.txt
RUN python -m pip install \
      --no-cache-dir \
      --only-binary=:all: \
      --require-hashes \
      -r requirements-lock.txt \
    && python -m pip check

RUN groupadd --gid 10001 app \
    && useradd \
      --uid 10001 \
      --gid app \
      --create-home \
      --shell /usr/sbin/nologin \
      app

COPY --chown=10001:10001 . .

USER 10001:10001

ENTRYPOINT ["python", "-m", "scripts.generate_report"]
CMD ["--help"]
