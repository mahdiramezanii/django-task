from django.db import transaction
from django.utils.text import slugify

from apps.categories.models import Category


def generate_category_slug(title):
    base_slug = slugify(title, allow_unicode=True)

    if not base_slug:
        base_slug = "category"

    slug = base_slug
    counter = 1

    while Category.objects.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1

    return slug


@transaction.atomic
def create_category(validated_data):
    if not validated_data.get("slug"):
        validated_data["slug"] = generate_category_slug(
            validated_data["title"]
        )

    return Category.objects.create(**validated_data)