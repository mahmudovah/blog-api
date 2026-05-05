from rest_framework import serializers
from posts.models import Post


class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Post
        fields = ['id','title','content','author','is_public','created_at','updated_at']
        read_only_fields = ['created_at','updated_at']
    