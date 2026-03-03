FROM nginx:alpine

# Copy the static files to nginx html directory
COPY index.html /usr/share/nginx/html/
COPY config.example.js /usr/share/nginx/html/

# Copy custom nginx config for Cloud Run (uses PORT env variable)
COPY nginx.conf /etc/nginx/nginx.conf

# Add entrypoint script
COPY docker-entrypoint.sh /docker-entrypoint.sh

# Make sure it's executable (should be, but just in case)
RUN chmod +x /docker-entrypoint.sh

# Expose port 8080 (Cloud Run default)
EXPOSE 8080

# Use the entrypoint script
ENTRYPOINT ["/docker-entrypoint.sh"]

CMD ["nginx", "-g", "daemon off;"]
