#!/usr/bin/env bash
gunicorn app:app --bind 0.0.0.0:7860 --workers 1 --threads 4 --timeout 300
