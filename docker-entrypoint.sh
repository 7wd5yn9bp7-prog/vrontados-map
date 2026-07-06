#!/bin/sh
set -e

if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/__GOOGLE_MAPS_API_KEY__/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
else
    echo "Warning: GOOGLE_MAPS_API_KEY environment variable is not set."
fi

exec "$@"
