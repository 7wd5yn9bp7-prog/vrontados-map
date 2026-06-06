#!/bin/sh
set -e

# Security: Inject API key at runtime to avoid hardcoding secrets
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/GOOGLE_MAPS_API_KEY_PLACEHOLDER/$GOOGLE_MAPS_API_KEY/g" /usr/share/nginx/html/index.html
fi

exec "$@"
