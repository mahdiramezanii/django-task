from apps.categories.models import Category
from apps.categories.utils import filter_active_categories


def get_category_queryset(
    user,
    parent=None,
    with_relations=False,
    ):
    queryset = Category.objects.all()

    if with_relations:
        queryset = queryset.select_related(
            "parent"
        ).prefetch_related("child")

    queryset = filter_active_categories(
        queryset,
        user
    )

    if parent in ["null", "none", "root"]:
        queryset = queryset.filter(parent__isnull=True)

    elif parent is not None:
        queryset = queryset.filter(parent_id=parent)

    return queryset