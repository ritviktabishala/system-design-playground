from enum import Enum

class ComponentType(str, Enum):
    LOAD_BALANCER = "load_balancer"
    API_SERVER = "api_server"
    DATABASE = "database"
    CACHE = "cache"
    MESSAGE_QUEUE = "message_queue"
    CDN = "cdn"
    STORAGE = "storage"