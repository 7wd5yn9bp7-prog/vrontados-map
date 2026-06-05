#!/bin/sh
set -e

# Replace the API key placeholder in index.html with the value from the environment variable
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/GOOGLE_MAPS_API_KEY_PLACEHOLDER/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
fi

exec "$@"
