"""Pure URL-discovery helpers shared by browser review and unit tests."""
from urllib.parse import urlsplit, urlunsplit

def canonical_url(value):
    p=urlsplit(value)
    return urlunsplit((p.scheme,p.netloc,p.path,p.query,''))

def collect_links(hrefs, origin, base_path, seen, queue):
    local=[]; external=[]
    for raw in hrefs:
        url=canonical_url(raw); p=urlsplit(url)
        if p.scheme=='http' and f'{p.scheme}://{p.netloc}'==origin and p.path.startswith(base_path):
            if url not in local: local.append(url)
            if url not in seen and url not in queue: queue.append(url)
        elif p.scheme in ('http','https') and url not in external:
            external.append(url)
    return local,external
