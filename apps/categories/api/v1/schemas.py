
from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiResponse,
)

from apps.categories.api.v1.serializers import (
    CategorySerializer,
    CategoryCreateSerializer,
    CategoryDetailSerializer,
    CategoryUpdateSerializer,
)


# =========================================================
# Category List / Create
# =========================================================

category_list_schema = extend_schema_view(

    # -----------------------------------------------------
    # GET /api/v1/categories/
    # -----------------------------------------------------
    get=extend_schema(
        tags=["دسته‌بندی‌ها"],
        summary="دریافت لیست دسته‌بندی‌ها",
        description="""
            دریافت لیست دسته‌بندی‌های فروشگاه.

            قابلیت‌ها:
            - کاربران عادی فقط دسته‌بندی‌های فعال را مشاهده می‌کنند.
            - کاربران staff تمام دسته‌بندی‌ها را مشاهده می‌کنند.
            - امکان فیلتر بر اساس دسته‌بندی والد وجود دارد.
            - امکان جستجو بر اساس عنوان دسته‌بندی وجود دارد.
            - امکان مرتب‌سازی بر اساس عنوان و تاریخ ایجاد وجود دارد.

            Permission:
            دسترسی برای تمام کاربران، شامل کاربران احراز هویت‌نشده، مجاز است.
        """,
        parameters=[
            OpenApiParameter(
                name="parent",
                type=str,
                location=OpenApiParameter.QUERY,
                required=False,
                description="""
                    فیلتر دسته‌بندی بر اساس والد.

                    مقادیر قابل استفاده:
                    - شناسه عددی والد: نمایش زیرمجموعه‌های آن دسته‌بندی
                    - null: نمایش دسته‌بندی‌های ریشه
                    - none: نمایش دسته‌بندی‌های ریشه
                    - root: نمایش دسته‌بندی‌های ریشه

                    در صورت عدم ارسال این پارامتر، فیلتر والد اعمال نمی‌شود.
                """,
            ),
            OpenApiParameter(
                name="search",
                type=str,
                location=OpenApiParameter.QUERY,
                required=False,
                description="""
                    جستجو در عنوان دسته‌بندی.

                    جستجو به‌صورت غیرحساس به حروف بزرگ و کوچک
                    و بر اساس بخشی از عنوان انجام می‌شود.

                    مثال:
                    search=لباس
                """,
            ),

            OpenApiParameter(
                name="ordering",
                type=str,
                location=OpenApiParameter.QUERY,
                required=False,
                enum=[
                    "title",
                    "-title",
                    "created_at",
                    "-created_at",
                ],
                description="""
                    مرتب‌سازی نتایج.

                    مقادیر قابل استفاده:
                    - title: عنوان، صعودی
                    - -title: عنوان، نزولی
                    - created_at: تاریخ ایجاد، صعودی
                    - -created_at: تاریخ ایجاد، نزولی

                    مقدار پیش‌فرض: -created_at
                """,
            ),
            
        ],
        responses={
            200: OpenApiResponse(
                response=CategorySerializer(many=True),
                description="لیست دسته‌بندی‌ها",
            ),
        },
    ),

    # -----------------------------------------------------
    # POST /api/v1/categories/
    # -----------------------------------------------------
    post=extend_schema(
        tags=["دسته‌بندی‌ها"],
        summary="ایجاد دسته‌بندی",
        description="""
            ایجاد دسته‌بندی جدید.

            قوانین:
            - عنوان دسته‌بندی الزامی است.
            - Slug اختیاری است.
            - در صورت ارسال نشدن Slug، توسط Service تولید می‌شود.
            - Slug باید یکتا باشد.
            - امکان تعیین دسته‌بندی والد وجود دارد.
            - در صورت عدم تعیین والد، دسته‌بندی به‌عنوان دسته‌بندی ریشه ایجاد می‌شود.

            Permission:
            فقط کاربران احراز هویت‌شده با دسترسی staff مجاز هستند.
        """,
        request=CategoryCreateSerializer,
        responses={
            201: OpenApiResponse(
                response=CategoryCreateSerializer,
                description="دسته‌بندی با موفقیت ایجاد شد",
            ),
            400: OpenApiResponse(
                description="""
                    خطای اعتبارسنجی ورودی، مانند:
                    - عنوان خالی یا نامعتبر
                    - Slug نامعتبر
                    - Slug تکراری
                    - والد نامعتبر
                """,
            ),
            403: OpenApiResponse(
                description="کاربر اجازه ایجاد دسته‌بندی را ندارد",
            ),
        },
    ),
)


# =========================================================
# Category Detail / Update / Delete
# =========================================================

category_detail_schema = extend_schema_view(

    # -----------------------------------------------------
    # GET /api/v1/categories/{id}/
    # -----------------------------------------------------
    get=extend_schema(
        tags=["دسته‌بندی‌ها"],
        summary="دریافت جزئیات دسته‌بندی",
        description="""
            دریافت اطلاعات یک دسته‌بندی بر اساس شناسه.

            اطلاعات شامل:
            - عنوان
            - Slug
            - توضیحات
            - والد
            - وضعیت فعال بودن
            - تاریخ ایجاد و ویرایش
            - زیرمجموعه‌های دسته‌بندی به‌صورت بازگشتی

            قوانین نمایش:
            - کاربران عادی فقط دسته‌بندی‌های فعال را مشاهده می‌کنند.
            - کاربران staff امکان مشاهده دسته‌بندی‌های غیرفعال را نیز دارند.

            Permission:
            دسترسی برای تمام کاربران مجاز است.
        """,
        responses={
            200: OpenApiResponse(
                response=CategoryDetailSerializer,
                description="اطلاعات دسته‌بندی",
            ),
            404: OpenApiResponse(
                description="دسته‌بندی موردنظر یافت نشد",
            ),
        },
    ),

    # -----------------------------------------------------
    # PUT /api/v1/categories/{id}/
    # -----------------------------------------------------
    put=extend_schema(
        tags=["دسته‌بندی‌ها"],
        summary="ویرایش دسته‌بندی",
        description="""
            ویرایش اطلاعات دسته‌بندی موجود.

            فیلدهای قابل ویرایش:
            - title
            - slug
            - parent
            - description
            - is_active

            قوانین:
            - Slug باید یکتا باشد.
            - امکان تغییر والد وجود دارد.
            - تغییر والد نباید باعث ایجاد چرخه در ساختار دسته‌بندی‌ها شود.

            Permission:
            فقط کاربران احراز هویت‌شده با دسترسی staff مجاز هستند.
        """,
        request=CategoryUpdateSerializer,
        responses={
            200: OpenApiResponse(
                response=CategoryUpdateSerializer,
                description="دسته‌بندی با موفقیت ویرایش شد",
            ),
            400: OpenApiResponse(
                description="""
                    خطای اعتبارسنجی، مانند:
                    - عنوان یا Slug نامعتبر
                    - Slug تکراری
                    - ایجاد چرخه در ساختار دسته‌بندی‌ها
                """,
            ),
            403: OpenApiResponse(
                description="کاربر اجازه ویرایش دسته‌بندی را ندارد",
            ),
            404: OpenApiResponse(
                description="دسته‌بندی موردنظر یافت نشد",
            ),
        },
    ),

    # -----------------------------------------------------
    # PATCH /api/v1/categories/{id}/
    # -----------------------------------------------------
    patch=extend_schema(
        tags=["دسته‌بندی‌ها"],
        summary="ویرایش جزئی دسته‌بندی",
        description="""
            ویرایش بخشی از اطلاعات دسته‌بندی موجود.

            در این روش فقط فیلدهای ارسال‌شده در Request Body تغییر می‌کنند.

            فیلدهای قابل ویرایش:
            - title
            - slug
            - parent
            - description
            - is_active

            قوانین:
            - Slug باید یکتا باشد.
            - تغییر والد نباید باعث ایجاد چرخه در ساختار دسته‌بندی‌ها شود.

            Permission:
            فقط کاربران احراز هویت‌شده با دسترسی staff مجاز هستند.
        """,
        request=CategoryUpdateSerializer,
        responses={
            200: OpenApiResponse(
                response=CategoryUpdateSerializer,
                description="دسته‌بندی با موفقیت ویرایش شد",
            ),
            400: OpenApiResponse(
                description="""
                    خطای اعتبارسنجی، مانند:
                    - عنوان یا Slug نامعتبر
                    - Slug تکراری
                    - ایجاد چرخه در ساختار دسته‌بندی‌ها
                """,
            ),
            403: OpenApiResponse(
                description="کاربر اجازه ویرایش دسته‌بندی را ندارد",
            ),
            404: OpenApiResponse(
                description="دسته‌بندی موردنظر یافت نشد",
            ),
        },
    ),

    # -----------------------------------------------------
    # DELETE /api/v1/categories/{id}/
    # -----------------------------------------------------
    delete=extend_schema(
        tags=["دسته‌بندی‌ها"],
        summary="حذف دسته‌بندی",
        description="""
            حذف دسته‌بندی موجود بر اساس شناسه.

            در صورت وجود زیرمجموعه یا وابستگی محافظت‌شده،
            حذف دسته‌بندی امکان‌پذیر نیست.

            Permission:
            فقط کاربران احراز هویت‌شده با دسترسی staff مجاز هستند.
        """,
        responses={
            204: OpenApiResponse(
                description="دسته‌بندی با موفقیت حذف شد",
            ),
            400: OpenApiResponse(
                description="""
                    حذف دسته‌بندی به دلیل وجود زیرمجموعه
                    یا وابستگی محافظت‌شده امکان‌پذیر نیست.
                """,
            ),
            403: OpenApiResponse(
                description="کاربر اجازه حذف دسته‌بندی را ندارد",
            ),
            404: OpenApiResponse(
                description="دسته‌بندی موردنظر یافت نشد",
            ),
        },
    ),
)
