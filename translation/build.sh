#!/bin/sh
# Build the Polish PDF in Docker and list LaTeX errors and missing glyphs.
#
#   translation/build.sh                  hpmor.pdf
#   translation/build.sh hpmor-1          hpmor-1.pdf, a print volume (1 to 6)
#   translation/build.sh layout/hpmor-dust-jacket-1    hpmor-dust-jacket-1.pdf
#   translation/build.sh ebook            hpmor.epub; needs hpmor.pdf for the cover
#   translation/build.sh 17               chapters/hpmor-chapter-017.pdf
#   translation/build.sh path/file.tex    tmp/file.pdf, for a file laid out like a chapter
#
# Exit code 1 if there is an error or a missing glyph.
# The image: docker build -t hpmor-pl translation
set -u
cd "$(dirname "$0")/.." || exit 2

# The version goes into the colophon. Git does not work in the container: .git points outside it.
mkdir -p tmp
version=$(git describe --tags --always --dirty 2>/dev/null)
printf '\\def\\hpversion{~z~wersji \\texttt{\\detokenize{%s}}}%%\n' "$version" > tmp/hpversion.tex

run() {
    dir=$1
    shift
    docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD:/app" -w "/app/$dir" \
        hpmor-pl latexmk -interaction=nonstopmode -file-line-error "$@" > "$console" 2>&1
}

console=tmp/build-console.txt
case ${1-} in
hpmor-[1-6] | layout/hpmor-dust-jacket-[1-6])
    log=$(basename "$1").log
    run . "$1"
    ;;
ebook)
    exec docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -e LANG=C.UTF-8 -v "$PWD:/app" -w /app \
        hpmor-pl python3 translation/tools/make_ebook.py
    ;;
'')
    log=hpmor.log
    run . hpmor
    ;;
*[!0-9]*)
    file=${1%.tex}
    log=tmp/$(basename "$file").log
    run . -norc -e "\$chapterfile='$file'" -r latexmkrc -outdir=tmp "$file"
    ;;
*)
    # Strip zeros: printf would read 017 as octal.
    number=$(echo "$1" | sed 's/^0*\(.\)/\1/')
    log=$(printf 'chapters/hpmor-chapter-%03d.log' "$number")
    run chapters -norc -e "\$chapter=$number" -r ../latexmkrc "$(basename "$log" .log)"
    ;;
esac
status=$?

if [ ! -f "$log" ]; then
    tail -n 30 "$console"
    exit 1
fi

# Fontspec measures the space of each font when it loads it; the star font has none.
# XeTeX wraps log lines at 79 bytes, which can split a character; -a keeps grep in text mode.
problems=$(grep -a -E '^!|^[^ ]+:[0-9]+: |Missing character|Emergency stop' "$log" |
    grep -a -v 'U+0020) in font \[Miscelanea' | sort | uniq -c)
if [ -n "$problems" ]; then
    printf '%s\n' "$problems"
elif [ $status -ne 0 ]; then
    tail -n 30 "$console"
fi
if [ $status -ne 0 ] || [ -n "$problems" ]; then
    echo "FAILED: ${log%.log}.pdf has the problems above; full log in $log"
    exit 1
fi
echo "OK: ${log%.log}.pdf"
