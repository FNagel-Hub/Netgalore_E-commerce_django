from django import template # Importing the template module from Django

from store.models import Category

register = template.Library()# Creating a template library instance

@register.inclusion_tag('core/menu.html') # This decorator registers the function as a template inclusion tag
def menu():
    """
    Returns the context for the menu template.
    This function can be used in templates to include a menu.
    """
    categories = Category.objects.all()  # Fetching all categories from the database
    return {'categories': categories}