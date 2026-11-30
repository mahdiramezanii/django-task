from rest_framework import serializers
from apps.categories.models import Category
from django.utils.text import slugify
from apps.categories.services import create_category
from apps.categories.utils import validate_category_parent


# لیست دسته‌بندی‌ها
class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = "__all__"


# جزئیات دسته‌بندی
class CategoryDetailSerializer(serializers.ModelSerializer):
    child = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            "id",
            "title",
            "description",
            "parent",
            "child",
            "is_active",
            "created_at",
            "updated_at",
        ]

    def get_child(self, obj):
        children = obj.child.all()

        request = self.context.get("request")

        if not (
            request
            and request.user.is_authenticated
            and request.user.is_staff
        ):
            children = [
                child for child in children
                if child.is_active
            ]

        return self.__class__(
            children,
            many=True,
            context=self.context,
        ).data


# ایجاد دسته‌بندی
class CategoryCreateSerializer(serializers.ModelSerializer):
    
    parent = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        required=False,
        allow_null=True
    )
    
    title = serializers.CharField(
        required=True,
        allow_blank=False,
        allow_null=False,
        error_messages={
            "blank": "عنوان دسته‌بندی نمی‌تواند خالی باشد.",
            "required": "وارد کردن عنوان دسته‌بندی الزامی است.",
            "null": "عنوان دسته‌بندی نمی‌تواند null باشد.",
        }
    )
    
    slug = serializers.SlugField(
        required=False,
        allow_blank=False,
        allow_null=False,
        error_messages={
            "blank": "Slug نمی‌تواند خالی باشد.",
            "null": "Slug نمی‌تواند null باشد.",
            "invalid": "فرمت Slug معتبر نیست. فقط حروف انگلیسی، اعداد، خط تیره و زیرخط مجاز هستند.",
        }
    )

    class Meta:
        model = Category
        fields = ["title", "slug", "parent", "description", "is_active"]


    def validate_slug(self, value):
        if Category.objects.filter(slug=value).exists():
            raise serializers.ValidationError(
                "این Slug قبلاً استفاده شده است."
            )

        return value

    def create(self, validated_data):
        return create_category(validated_data)


# ویرایش دسته‌بندی    
class CategoryUpdateSerializer(serializers.ModelSerializer):

    parent = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        required=False,
        allow_null=True
    )
    
    title = serializers.CharField(
        required=False,
        allow_null=False,
        allow_blank=False,
        error_messages={
            "blank": "عنوان دسته‌بندی نمی‌تواند خالی باشد.",
            "required": "وارد کردن عنوان دسته‌بندی الزامی است.",
            "null": "عنوان دسته‌بندی نمی‌تواند null باشد.",
        }
    )
    
    slug = serializers.SlugField(
        required=False,
        allow_blank=False,
        error_messages={
            "blank": "Slug نمی‌تواند خالی باشد.",
            "null": "Slug نمی‌تواند null باشد.",
            "invalid": "فرمت Slug معتبر نیست. فقط حروف انگلیسی، اعداد، خط تیره و زیرخط مجاز هستند.",
        }
    )

    class Meta:
        model = Category
        fields = ["title", "slug", "parent", "description", "is_active"]


    def validate_slug(self, value):
        queryset = Category.objects.filter(slug=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "این Slug قبلاً استفاده شده است."
            )

        return value

    def validate_parent(self, parent):
        return validate_category_parent(
            self.instance,
            parent
        )
    

