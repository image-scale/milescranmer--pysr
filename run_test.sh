#!/bin/bash
set -eo pipefail

export PYTHONDONTWRITEBYTECODE=1
export PYTHONUNBUFFERED=1
export CI=true
export PATH="$HOME/.juliaup/bin:/usr/local/bin:$PATH"
export PYTHON_JULIACALL_HANDLE_SIGNALS=yes
export PYTHON_JULIACALL_THREADS=auto
export PYTHON_JULIACALL_OPTLEVEL=3

cd /workspace/pysr

rm -rf .pytest_cache

python -m pytest -v --tb=short --no-cov -p no:cacheprovider \
    pysr/test/ \
    --ignore=pysr/test/test_jax.py \
    --ignore=pysr/test/test_torch.py \
    --ignore=pysr/test/test_dev.py \
    --ignore=pysr/test/test_slurm.py \
    --ignore=pysr/test/test_cli.py \
    --deselect=pysr/test/test_startup.py::TestStartup::test_notebook

