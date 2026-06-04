#!/bin/sh
if [ -n "$MAPS_API_KEY" ]; then
    sed -i "s/__MAPS_API_KEY__/${MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
fi
