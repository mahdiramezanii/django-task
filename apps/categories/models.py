from django.db import models

# Create your models here.
class Category(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=400, unique=True, blank=True)
    description = models.TextField(max_length=800, blank=True)
    parent = models.ForeignKey("self", related_name="child", on_delete=models.PROTECT, blank=True, null=True)
    is_active = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'ModelName'
        verbose_name_plural = 'ModelNames'
        ordering = ["updated_at"]
        indexes = [
            models.Index(fields=["title"]),
        ]
        
    def __str__(self):
        return self.title
    
    def get_ancestors(self):
        seen = set()
        node = self.parent

        while node is not None and node.pk not in seen:
            seen.add(node.pk)
            yield node
            node = node.parent
    