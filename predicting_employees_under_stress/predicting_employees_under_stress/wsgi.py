"""
WSGI config for predicting_employees_under_stress project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'predicting_employees_under_stress.settings')

application = get_wsgi_application()
