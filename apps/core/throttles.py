from rest_framework.throttling import SimpleRateThrottle
from django.core.exceptions import ImproperlyConfigured

class CustomScopedThrottle(SimpleRateThrottle):
    scope_attr = 'throttle_scope'

    def __init__(self):
        pass

    def get_cache_key(self, request, view):
        if request.user and request.user.is_authenticated:
            ident = request.user.pk
        else:
            ident = self.get_ident(request)

        return self.cache_format % {
            'scope': f"{self.scope}_{request.method}",
            'ident': ident
        }

    def allow_request(self, request, view):
        self.scope = getattr(view, self.scope_attr, None)
        if not self.scope:
            return True
        self.rate = self.get_rate(request.method)
        self.num_requests, self.duration = self.parse_rate(self.rate)
        return super().allow_request(request, view)
    
    def get_rate(self, method):
        try:
            return self.THROTTLE_RATES[f"{self.scope}_{method}"]
        except KeyError:
            try:
                return self.THROTTLE_RATES[self.scope]
            except KeyError:
                msg = "No default throttle rate set for '%s' scope" % self.scope
                raise ImproperlyConfigured(msg)