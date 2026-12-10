from rest_framework import permissions


class IsModerator(permissions.BasePermission):
    """Проверка: пользователь входит в группу 'Модератор'"""
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Модератор').exists()


class IsOwner(permissions.BasePermission):
    """Проверка: пользователь — владелец объекта"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user
