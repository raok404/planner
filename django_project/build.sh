#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

python django_project/manage.py collectstatic --no-input

python django_project/manage.py migrate