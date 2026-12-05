bind = "0.0.0.0:8000"
workers = 2

# Request handling
timeout = 30          # Worker timeout in seconds
keepalive = 2         # Keep-alive connection timeout

# Worker recycling to prevent memory leaks
max_requests = 1000           # Recycle worker after N requests
max_requests_jitter = 50      # Randomize to avoid all workers recycling at once

# Logging
accesslog = "-"    # Log to stdout (captured by journalctl)
errorlog = "-"     # Log to stderr
loglevel = "info"