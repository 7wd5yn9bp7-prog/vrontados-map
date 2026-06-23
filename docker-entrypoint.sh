#!/bin/sh
set -e

if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/GOOGLE_MAPS_API_KEY_PLACEHOLDER/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
fi

exec "$@"
