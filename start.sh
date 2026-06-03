#!/bin/sh
# Security: Inject Google Maps API key from environment variable at runtime
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/__GOOGLE_MAPS_API_KEY__/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
fi
exec nginx -g "daemon off;"
