#!/bin/sh
set -e

# Default to example config if no config.js exists
if [ ! -f /usr/share/nginx/html/config.js ]; then
    cp /usr/share/nginx/html/config.example.js /usr/share/nginx/html/config.js
fi

# If GOOGLE_MAPS_API_KEY is provided, inject it into config.js
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/YOUR_API_KEY_HERE/$GOOGLE_MAPS_API_KEY/g" /usr/share/nginx/html/config.js
fi

# Execute the CMD from the Dockerfile
exec "$@"
