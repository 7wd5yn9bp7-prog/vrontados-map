#!/bin/sh

# Default to the placeholder if GOOGLE_MAPS_API_KEY is not set
API_KEY="${GOOGLE_MAPS_API_KEY:-YOUR_API_KEY_HERE}"

# Replace the placeholder in the example config and create the actual config
sed "s|YOUR_API_KEY_HERE|$API_KEY|g" /usr/share/nginx/html/config.example.js > /usr/share/nginx/html/config.js

# Execute the CMD passed to docker run
exec "$@"
