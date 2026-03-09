#!/bin/sh
set -e

# Create config.js from environment variable
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    echo "window.CONFIG = { GOOGLE_MAPS_API_KEY: '${GOOGLE_MAPS_API_KEY}' };" > /usr/share/nginx/html/config.js
else
    echo "window.CONFIG = { GOOGLE_MAPS_API_KEY: 'YOUR_API_KEY_HERE' };" > /usr/share/nginx/html/config.js
fi

# Execute the main process
exec "$@"
