# Token expiry logic - enforces session timeouts
def is_token_expired(token_timestamp, ttl=3600):
    # TTL default: 1 hour
    import time
    return (time.time() - token_timestamp) > ttl
