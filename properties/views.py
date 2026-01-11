from django.shortcuts import render
from django.core.cache import cache
from django.views.decorators.cache import cache_page
from django.http import JsonResponse
from .models import Property
from .utils import get_all_properties # Import the new function

@cache_page(60 * 15) # Cache for 15 minutes
def property_list(request):
    properties = get_all_properties().values('title', 'description', 'price', 'location', 'created_at')
    return JsonResponse(list(properties), safe=False)