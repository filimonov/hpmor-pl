# Image for the Polish PDFs and e-book. The upstream Dockerfile also carries calibre.
FROM ubuntu:26.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    ghostscript git latexmk pandoc poppler-utils \
    python3 python3-fonttools python3-pytest \
    texlive-extra-utils texlive-fonts-recommended texlive-lang-greek \
    texlive-lang-polish texlive-latex-extra texlive-xetex && \
    rm -rf /var/lib/apt/lists/* && \
    (userdel -r ubuntu || true) && useradd -m -u 1000 app
USER app
WORKDIR /app
