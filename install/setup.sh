#!/usr/bin/env bash
# Install everything the benchmark needs into ./.venv (+ BioPerl and the BioJava jar).
#
#   bash install/setup.sh [path/to/gbff_toolbox-*.whl | path/to/gbff-toolbox repo]
#
# gbff-toolbox: if build, use release mode (it is built with
# maturin, in release mode -- never benchmark a debug build).
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
cd "$HERE"
GBFF_SRC="${1:-../gbff-toolbox}"

echo "== Python venv + BioPython, Biotite, gb-io"
python3 -m venv .venv
. .venv/bin/activate
pip install -U pip >/dev/null
pip install -r requirements.txt

GBFF_SRC="${1:-}"
echo "== gbff-toolbox"
if [[ -z "$GBFF_SRC" ]]; then
  pip install "gbff-toolbox==0.1.0"
elif [[ "$GBFF_SRC" == *.whl ]]; then
  pip install --force-reinstall "$GBFF_SRC"
else
  pip install "maturin>=1.9,<2.0"
  (cd "$GBFF_SRC" && maturin build --release -o "$HERE/.wheels")
  pip install --force-reinstall "$HERE"/.wheels/gbff_toolbox-*.whl
fi

echo "== BioPerl"
if ! perl -MBio::SeqIO -e1 2>/dev/null; then
  if command -v apt-get >/dev/null; then
    sudo apt-get install -y bioperl libjson-xs-perl
  elif command -v brew >/dev/null; then
    brew install cpanminus && cpanm --notest BioPerl JSON::XS
  else
    echo "   install BioPerl manually (cpanm BioPerl)"; fi
fi

echo "== BioJava (needs JDK >= 17 and Maven)"
if command -v mvn >/dev/null && command -v java >/dev/null; then
  (cd tools/java && mvn -q -B package -DskipTests)
  ls -l tools/java/target/bench-biojava.jar
else
  echo "   skipped: install a JDK 17+ and Maven (Ubuntu: apt install openjdk-17-jdk maven; macOS: brew install openjdk maven)"
fi

echo "== check"
python - <<'EOF'
import importlib
for m in ("gbff_toolbox", "Bio", "biotite", "gb_io"):
    mod = importlib.import_module(m)
    print(f"   {m:<13} {getattr(mod, '__version__', '?')}")
EOF
perl -MBio::Root::Version -e 'print "   bioperl       $Bio::Root::Version::VERSION\n"' || true
echo "done. Activate with: . .venv/bin/activate"
