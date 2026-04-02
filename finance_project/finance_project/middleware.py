import jwt
import re
import os
from django.http import JsonResponse

SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'arjunps10231231ewacw')

OPEN_ROUTES = ['/api/users/login/', '/api/schema/', '/api/docs/']

ROLE_PERMISSIONS = [
    (r'^/api/users/create/$',                       ['admin']),
    (r'^/api/users/all/$',                          ['admin']),
    (r'^/api/users/\d+/update/$',                   ['admin']),
    (r'^/api/finance/records/create/$',             ['admin']),
    (r'^/api/finance/records/dashboard/$',          ['admin', 'analyst']),
    (r'^/api/finance/records/filter/$',             ['admin', 'analyst', 'viewer']),
    (r'^/api/finance/records/$',                    ['admin', 'analyst', 'viewer']),
    (r'^/api/finance/records/\d+/update/$',         ['admin']),
    (r'^/api/finance/records/\d+/delete/$',         ['admin']),
]


class RoleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path

        if path in OPEN_ROUTES:
            return self.get_response(request)

        token = request.headers.get('Authorization')
        if not token:
            return JsonResponse({'error': 'token required'}, status=401)

        try:
            token = token.replace('Bearer ', '')
            payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            request.user_id = payload.get('id')
            request.user_role = payload.get('role')
        except jwt.ExpiredSignatureError:
            return JsonResponse({'error': 'token expired'}, status=401)
        except jwt.InvalidTokenError:
            return JsonResponse({'error': 'invalid token'}, status=401)

        allowed_roles = None
        for pattern, roles in ROLE_PERMISSIONS:
            if re.match(pattern, path):
                allowed_roles = roles
                break
        if allowed_roles:
            if request.user_role not in allowed_roles:
                return JsonResponse({'error': 'access denied'}, status=403)

        return self.get_response(request)
