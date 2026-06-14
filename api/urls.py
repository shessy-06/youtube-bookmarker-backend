from rest_framework.routers import DefaultRouter

from .views import (
    BookmarkViewSet,
    CollectionViewSet
)

router = DefaultRouter()

router.register(
    'bookmarks',
    BookmarkViewSet
)

router.register(
    'collections',
    CollectionViewSet
)

urlpatterns = router.urls