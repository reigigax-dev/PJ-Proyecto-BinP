from django.urls import path
#from . import views
from rest_framework.routers import DefaultRouter

urlpatterns = [

]

"""
EJEMPLO DE ENRUTAMIENTO DE ENDPOINTS (MANUAL)
urlpatterns = [
    # Test actions con API
    path('test/', views.TestListAPIView.as_view()),
    path('test/<int:pk>', views.TestDetailAPIView.as_view()),

    # Product actions con API
    path('product/', views.ProductListCreateAPIView.as_view()),
    path('product/<int:product_id>/', views.ProductDetailAPIView.as_view(), name='product-detail'),
    path('product/info/', views.ProductInfoView.as_view()),

    # User actions con API
    path('user/', views.UserListView.as_view()),

    # Order actions con API
    # path('order/', views.OrderListAPIView.as_view()),
    # path('order/user/', views.UserOrderListAPIView.as_view(), name='user-orders'),

    # OrderItems actions con API
    # path('order/detail/', views.OrderItemListAPIView.as_view()),
]


EJEMPLO DE ENRUTAMIENTO DE ENDPOINTS (AUTOMATICO)
router = DefaultRouter()
router.register('orders', views.OrderViewSet)
urlpatterns += router.urls
"""
