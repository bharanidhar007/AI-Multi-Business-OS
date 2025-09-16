# Very small illustrative tenant detection middleware
from fastapi import Request
async def get_tenant_from_request(request: Request):
    # Example: prefer header X-Tenant-ID, fallback to host subdomain parsing
    tenant = request.headers.get('X-Tenant-ID')
    if tenant:
        return tenant
    host = request.headers.get('host','')
    # naive subdomain parsing
    if host and '.' in host:
        sub = host.split('.')[0]
        if sub not in ('localhost','127'):
            return sub
    return 'public'
