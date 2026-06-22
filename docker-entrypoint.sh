#!/bin/sh

# Replace the placeholder with the actual API key from environment
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/__GOOGLE_MAPS_API_KEY__/$GOOGLE_MAPS_API_KEY/g" /usr/share/nginx/html/index.html
fi

# Execute the CMD from the Dockerfile
exec "$@"
