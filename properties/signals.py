from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from .models import Property

@receiver(post_save, sender=Property)
def invalidate_property_cache_on_save(sender, instance, **kwargs):
    """
    Invalidates the 'all_properties' cache key when a Property object is saved.
    """
    cache.delete('all_properties')
    print("Cache invalidated due to Property save.")

@receiver(post_delete, sender=Property)
def invalidate_property_cache_on_delete(sender, instance, **kwargs):
    """
    Invalidates the 'all_properties' cache key when a Property object is deleted.
    """
    cache.delete('all_properties')
    print("Cache invalidated due to Property delete.")
