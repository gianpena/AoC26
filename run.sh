#!/usr/bin/env bash
cd "$(dirname "$0")"
PYTHONPATH=. exec .venv/bin/python "$@"
