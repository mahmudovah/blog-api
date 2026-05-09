from rest_framework import serializers
from posts.models import Post, Category


class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Post
        fields = ['id','title','content','author','is_public','created_at','updated_at']
        read_only_fields = ['created_at','updated_at']


class SubCategorySerializer(serializers.ModelSerializer):
     class Meta:
        model = Category
        fields = ['id', 'title', 'slug']


class CategorySerializer(serializers.ModelSerializer):
    subcategories = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'title', 'subcategories']

    def get_subcategories(self, obj):
        """fetch subcategories"""
        subcategories = obj.subcategories.all()
        if subcategories.exists():
            return SubCategorySerializer(subcategories, many=True).data
        return []