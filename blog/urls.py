from django.urls import path
from .views import (
    ObtainTokenView,
    PostListCreateView,
    PostDetailView,
    CommentListCreateView,
)

urlpatterns = [
    path("auth/token/", ObtainTokenView.as_view()),
    path("posts/", PostListCreateView.as_view()),
    path("posts/<int:pk>/", PostDetailView.as_view()),
    path("posts/<int:post_id>/comments/", CommentListCreateView.as_view()),
]
