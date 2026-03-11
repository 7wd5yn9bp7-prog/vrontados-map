#!/bin/sh
set -e

# Generate config.js dynamically from environment variables
cat <<EOF > /usr/share/nginx/html/config.js
window.CONFIG = {
    GOOGLE_MAPS_API_KEY: '${GOOGLE_MAPS_API_KEY:-YOUR_API_KEY_HERE}'
};
EOF

# Execute the original CMD
exec "$@"