#!/bin/sh
set -e
# Replace placeholder with the actual API key from environment
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/GOOGLE_MAPS_API_KEY_PLACEHOLDER/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
fi
exec "$@"
