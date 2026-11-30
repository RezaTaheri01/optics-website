
from django.urls import path

from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.catalog_index, name="index"),

    path(
        "<str:main_slug>/",
        views.main_category_detail,
        name="main_category_detail",
    ),

    path(
        "<str:main_slug>/<str:sub_slug>/",
        views.subcategory_detail,
        name="subcategory_detail",
    ),

    path(
        "<str:main_slug>/<str:sub_slug>/<str:product_slug>/",
        views.product_detail,
        name="product_detail",
    ),
]
