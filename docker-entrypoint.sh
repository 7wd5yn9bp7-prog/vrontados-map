#!/bin/sh
set -e

# Replace the placeholder API key in config.js with the runtime environment variable
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s|YOUR_API_KEY_HERE|${GOOGLE_MAPS_API_KEY}|g" /usr/share/nginx/html/config.js
fi

# Execute the CMD passed to the container (e.g., nginx -g daemon off;)
exec "$@"