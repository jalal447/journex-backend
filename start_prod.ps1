$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

Write-Host "Collecting static files..."
py manage.py collectstatic --noinput

Write-Host "Applying migrations..."
py manage.py migrate --noinput

Write-Host "Starting Gunicorn..."
py -m gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3 --timeout 120

