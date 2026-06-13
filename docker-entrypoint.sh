#!/bin/sh
set -e

# Replace the API key placeholder with the actual environment variable
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/__GOOGLE_MAPS_API_KEY__/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
else
    echo "WARNING: GOOGLE_MAPS_API_KEY is not set."
fi

exec "$@"
