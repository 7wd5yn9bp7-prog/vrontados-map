#!/bin/sh
set -e

# Replace the API key placeholder in index.html with the actual environment variable
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s/__GOOGLE_MAPS_API_KEY__/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
fi

# Execute the command passed to the container
exec "$@"
