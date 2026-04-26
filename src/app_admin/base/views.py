from django.http import JsonResponse
from django.http.request import HttpRequest


def health_check(request: HttpRequest) -> JsonResponse:
    return JsonResponse({'status': 'healthy'})
