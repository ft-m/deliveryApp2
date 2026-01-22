from django.urls import path
from . import views

urlpatterns = [
    # Categories
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    
    # Restaurants
    path('', views.RestaurantListView.as_view(), name='restaurant_list'),
    path('<int:pk>/', views.RestaurantDetailView.as_view(), name='restaurant_detail'),
    
    # Products (Restaurant Management)
    path('products/my/', views.restaurant_products, name='my_products'),
    path('products/create/', views.create_product, name='create_product'),
    path('products/<int:pk>/update/', views.update_product, name='update_product'),
    path('products/<int:pk>/delete/', views.delete_product, name='delete_product'),
    
    # Products (Public)
    path('products/', views.ProductListView.as_view(), name='product_list'),
    
    # Reviews
    path('reviews/', views.ReviewListView.as_view(), name='review_list'),
    path('reviews/create/', views.create_review, name='create_review'),
    path('reviews/<int:pk>/reply/', views.reply_to_review, name='reply_review'),
]
