from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0010_remove_categoryspecification_unique_category_specification_and_more"),
    ]

    operations = [
        migrations.AddIndex(
            model_name="category",
            index=models.Index(
                fields=["parent", "active", "sort_order"],
                name="catalog_cat_parent_active_idx",
            ),
        ),
        migrations.AddIndex(
            model_name="product",
            index=models.Index(
                fields=["category", "active", "sort_order"],
                name="cat_prod_cat_act_idx",
            ),
        ),
        migrations.AddIndex(
            model_name="product",
            index=models.Index(
                fields=["active", "featured", "sort_order"],
                name="cat_prod_act_feat_idx",
            ),
        ),
    ]
