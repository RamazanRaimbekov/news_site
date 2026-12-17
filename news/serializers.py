from rest_framework import serializers
from .models import Blog, Comment, Adv


class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = '__all__'


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ('id', 'full_name', 'email', 'subject', 'message', 'page', 'created_at')

class AdvSerializer(serializers.ModelSerializer):
    class Meta:
        model = Adv
        fields = '__all__'