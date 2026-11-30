from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0007_alter_productimage_options_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="category",
            name="seo_title_en",
            field=models.CharField(blank=True, max_length=255, verbose_name="English SEO Title"),
        ),
        migrations.AddField(
            model_name="category",
            name="seo_description_en",
            field=models.TextField(blank=True, verbose_name="English SEO Description"),
        ),
        migrations.AddField(
            model_name="category",
            name="seo_title_fa",
            field=models.CharField(blank=True, max_length=255, verbose_name="Persian SEO Title"),
        ),
        migrations.AddField(
            model_name="category",
            name="seo_description_fa",
            field=models.TextField(blank=True, verbose_name="Persian SEO Description"),
        ),
    ]
