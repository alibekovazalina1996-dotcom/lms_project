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


class IsModeratorOrOwner(permissions.BasePermission):
    """Модератор или владелец"""
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.user.groups.filter(name='Модератор').exists():
            return True
        return obj.owner == request.user


class IsNotModerator(permissions.BasePermission):
    """Не модератор (для запрета создания)"""
    def has_permission(self, request, view):
        return not request.user.groups.filter(name='Модератор').exists()