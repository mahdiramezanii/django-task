from rest_framework.exceptions import ValidationError

def is_staff_user(user):
    return user.is_authenticated and user.is_staff


def filter_active_categories(queryset, user):
    if not is_staff_user(user):
        queryset = queryset.filter(is_active=True)

    return queryset


def validate_category_parent(instance, parent):
    if instance is None or parent is None:
        return parent

    seen = set()
    node = parent

    while node is not None and node.pk not in seen:
        if node.pk == instance.pk:
            raise ValidationError(
                "ایجاد چرخه در ساختار دسته‌بندی‌ها مجاز نیست."
            )

        seen.add(node.pk)
        node = node.parent

    return parent