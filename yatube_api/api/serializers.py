"""Сериализаторы приложения api."""

from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework.relations import SlugRelatedField


from posts.models import Comment, Follow, Group, Post

User = get_user_model()


class GroupSerializer(serializers.ModelSerializer):
    """Сериализатор сообщества (все поля модели Group)."""

    class Meta:
        """Мета-настройки сериализатора GroupSerializer."""
        fields = '__all__'
        model = Group


class PostSerializer(serializers.ModelSerializer):
    """Сериализатор публикации.

    Поле author отдаётся как username и доступно только для чтения.
    """

    author = SlugRelatedField(slug_field='username', read_only=True)

    class Meta:
        """Мета-настройки сериализатора PostSerializer."""
        fields = '__all__'
        model = Post


class CommentSerializer(serializers.ModelSerializer):
    """Сериализатор комментария.

    Поля author и post доступны только для чтения: автор подставляется
    из request.user, пост — из URL.
    """

    author = serializers.SlugRelatedField(
        read_only=True, slug_field='username'
    )

    class Meta:
        """Мета-настройки сериализатора CommentSerializer."""

        fields = '__all__'
        model = Comment
        read_only_fields = ('post',)


class FollowSerializer(serializers.ModelSerializer):
    """Сериализатор подписки.

    Поле user доступно только для чтения и содержит username текущего
    пользователя. Поле following принимает username пользователя, на
    которого оформляется подписка. Валидация запрещает подписку на себя
    и повторную подписку.
    """

    user = serializers.SlugRelatedField(
        slug_field='username', read_only=True)
    following = serializers.SlugRelatedField(
        slug_field='username', queryset=User.objects.all(), required=True)

    class Meta:
        """Мета-настройки сериализатора FollowSerializer."""

        fields = ('user', 'following')
        model = Follow

    def validate_following(self, follower):
        """Запрещает пользователю подписываться на самого себя.

        Args:
            value: Пользователь, на которого оформляется подписка.

        Returns:
            Пользователь, если проверка пройдена.

        Raises:
            serializers.ValidationError: Если пользователь пытается
                подписаться на себя.
        """
        request = self.context.get('request')
        if request and follower == request.user:
            raise serializers.ValidationError(
                'Нельзя подписаться на самого себя.')
        return follower

    def validate(self, attrs):
        """Запрещает повторную подписку на одного и того же пользователя.

        Args:
            attrs: Словарь валидируемых данных.

        Returns:
            Словарь attrs, если проверка пройдена.

        Raises:
            serializers.ValidationError: Если подписка уже существует.
        """
        request = self.context.get('request')
        following = attrs.get('following')
        if request and Follow.objects.filter(
            user=request.user, following=following
        ).exists():
            raise serializers.ValidationError(
                'Вы уже подписаны на этого пользователя.'
            )
        return attrs
