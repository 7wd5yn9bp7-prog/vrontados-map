#!/bin/sh
set -e

# Replace placeholder with actual API key in index.html if GOOGLE_MAPS_API_KEY is set
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/YOUR_GOOGLE_MAPS_API_KEY/$GOOGLE_MAPS_API_KEY/g" /usr/share/nginx/html/index.html
fi

exec "$@"
