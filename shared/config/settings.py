"""
ملف الإعدادات المشتركة للمشروع
"""

import os
from typing import Dict, Any

# إعدادات قاعدة البيانات
DATABASE_CONFIG = {
    'prix': {
        'host': os.getenv('PRIX_DB_HOST', 'prix-db'),
        'port': int(os.getenv('PRIX_DB_PORT', 27017)),
    },
    'produits': {
        'host': os.getenv('PRODUITS_DB_HOST', 'produits-db'),
        'port': int(os.getenv('PRODUITS_DB_PORT', 27017)),
    }
}

# إعدادات الخدمات
SERVICES_CONFIG = {
    'agent_intelligent': {
        'host': os.getenv('AGENT_HOST', 'localhost'),
        'port': int(os.getenv('AGENT_PORT', 8001)),
    },
    'prix_service': {
        'host': os.getenv('PRIX_HOST', 'localhost'),
        'port': int(os.getenv('PRIX_PORT', 8002)),
    },
    'produits_service': {
        'host': os.getenv('PRODUITS_HOST', 'localhost'),
        'port': int(os.getenv('PRODUITS_PORT', 8003)),
    }
}

# إعدادات Redis
REDIS_CONFIG = {
    'host': os.getenv('REDIS_HOST', 'localhost'),
    'port': int(os.getenv('REDIS_PORT', 6379)),
    'db': int(os.getenv('REDIS_DB', 0)),
}

# إعدادات التسجيل
LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
        },
    },
    'handlers': {
        'default': {
            'level': 'INFO',
            'formatter': 'standard',
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        '': {
            'handlers': ['default'],
            'level': 'INFO',
            'propagate': False
        }
    }
}

def get_database_url(service_name: str) -> str:
    """إرجاع رابط قاعدة البيانات لخدمة معينة"""
    config = DATABASE_CONFIG.get(service_name)
    if not config:
        raise ValueError(f"Database for service {service_name} not found in configuration")
    return f"mongodb://{config['host']}:{config['port']}"

def get_service_url(service_name: str) -> str:
    """إرجاع رابط الخدمة"""
    config = SERVICES_CONFIG.get(service_name)
    if not config:
        raise ValueError(f"Service {service_name} not found in configuration")
    return f"http://{config['host']}:{config['port']}"
