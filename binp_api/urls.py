from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter

urlpatterns = [
    # Endpoints de la tabla CUENTA
    path('users/accounts/', views.UserListAPIView.as_view(), name='account-list'),

    # Endpoints de la tabla FUNCIONARIO
    path('users/', views.WorkerListAPIView.as_view(), name='user-list'),

    # Endpoints de la tabla ITEM
    path('items/', views.ItemListAPIView.as_view(), name='item-list'),

    # Endpoints de la tabla LOAN
    path('items/loans/', views.LoanListAPIView.as_view(), name='loan-list'),

    # Endpoints de la tabla LOANITEMS
    path('items/loans/details/', views.LoanItemsListAPIView.as_view(), name='loan-item-list'),

    # Endpoints de la tabla INVENTORY
    path('vaults/inventorys/', views.InventoryListAPIView.as_view(), name='intentory-list'),

    # Endpoints de la tabla VAULT
    path('vaults/', views.VaultListAPIView.as_view(), name='intentory-list'),

    # Endpoints de la tabla SCHEDULE
    path('vaults/schedules/', views.ScheduleListAPIView.as_view(), name='intentory-list'),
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
