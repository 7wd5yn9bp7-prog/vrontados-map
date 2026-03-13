#!/bin/sh
set -e

# Replace the placeholder in config.js with the actual API key
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s|YOUR_API_KEY_HERE|${GOOGLE_MAPS_API_KEY}|g" /usr/share/nginx/html/config.js
fi

# Execute the CMD from the Dockerfile
exec "$@"
