"""Вьюсеты приложения api."""

from django.shortcuts import get_object_or_404
from rest_framework import filters, mixins, permissions, viewsets
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from posts.models import Follow, Group, Post

from .serializers import (
    CommentSerializer,
    FollowSerializer,
    GroupSerializer,
    PostSerializer,
)


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Разрешение: изменять и удалять объект может только его автор.

    Чтение (GET, HEAD, OPTIONS) разрешено всем.
    """

    def has_object_permission(self, request, view, obj):
        """Проверяет, может ли пользователь изменять объект.

        Args:
            request: Текущий запрос.
            view: Текущее представление.
            obj: Объект, к которому запрошен доступ.

        Returns:
            True, если метод безопасный или пользователь — автор объекта,
            иначе False.
        """
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user


class BaseViewSet(viewsets.ModelViewSet):
    """Базовый вьюсет с пагинацией limit/offset и правами по умолчанию."""
    pagination_class = LimitOffsetPagination
    permission_classes = (IsAuthenticatedOrReadOnly,)


class PostViewSet(BaseViewSet):
    """Вьюсет для публикаций.

    Автор подставляется из request.user при создании.
    """

    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly)

    def perform_create(self, serializer):
        """Сохраняет публикацию, указывая автором текущего пользователя."""
        serializer.save(author=self.request.user)


class CommentViewSet(BaseViewSet):
    """Вьюсет для комментариев к конкретной публикации.

    Комментарии вложены в публикацию: /posts/{post_id}/comments/.
    Автор и пост подставляются автоматически.
    """

    serializer_class = CommentSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly)

    def get_queryset(self):
        """Возвращает комментарии только к указанной в URL публикации."""
        post_obj = get_object_or_404(Post, pk=self.kwargs['post_id'])
        return post_obj.comments.all()

    def perform_create(self, serializer):
        """Сохраняет комментарий с автором и привязкой к публикации."""
        post = get_object_or_404(Post, pk=self.kwargs['post_id'])
        serializer.save(author=self.request.user, post=post)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для сообществ (только чтение)."""

    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = (permissions.AllowAny,)


class FollowViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    viewsets.GenericViewSet,
):
    """Вьюсет для подписок.

    GET возвращает подписки текущего пользователя, POST создаёт новую.
    Поиск по подпискам — через параметр search (по following__username).
    """

    serializer_class = FollowSerializer
    permission_classes = (permissions.IsAuthenticated,)
    filter_backends = (filters.SearchFilter,)
    search_fields = ('following__username',)

    def get_queryset(self):
        """Возвращает подписки только текущего пользователя."""
        return Follow.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """Сохраняет подписку, указывая пользователем текущего."""
        serializer.save(user=self.request.user)
