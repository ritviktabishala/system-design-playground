from pydantic import BaseModel


class ArchitectureSummary(BaseModel):
    total_components: int
    total_connections: int

    load_balancers: int
    api_servers: int
    databases: int
    caches: int
    message_queues: int
    cdns: int
    storages: int