from django.db import models

class CatShowroom(models.Model):
    cat_name = models.CharField()
    cat_picture = models.ImageField()
    cat_bio = models.CharField()

    def __str__(self):
        return self.cat_name