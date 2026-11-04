from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter

urlpatterns = [
    # Endpoints de la tabla CUENTA
    path('user/account/list/', views.UserListAPIView.as_view(), name='account-list'),
    path('user/account/add/', views.UserCreateAPIView.as_view(), name='account-add'),
    path('user/account/edit/<int:account>/', views.UserUpdateAPIView.as_view(), name='account-edit'),
    path('user/account/delete/<int:account>/', views.UserDestroyAPIView.as_view(), name='account-delete'),

    # Endpoints de la tabla FUNCIONARIO
    path('user/list/', views.WorkerListAPIView.as_view(), name='user-list'),
    path('user/add/', views.WorkerCreateAPIView.as_view(), name='user-add'),
    path('user/edit/<int:user>/', views.WorkerUpdateAPIView.as_view(), name='user-edit'),
    path('user/delete/<int:user>/', views.WorkerDestroyAPIView.as_view(), name='user-delete'),

    # Endpoints de la tabla ITEM
    path('item/list/', views.ItemListAPIView.as_view(), name='item-list'),
    path('item/add/', views.ItemCreateAPIView.as_view(), name='item-add'),
    path('item/edit/<int:item_id>/', views.ItemUpdateAPIView.as_view(), name='item-edit'),
    path('item/delete/<int:item_id>/', views.ItemDestroyAPIView.as_view(), name='item-delete'),

    # Endpoints de la tabla LOAN
    path('item/loan/list/', views.LoanListAPIView.as_view(), name='loan-list'),
    path('item/loan/add/', views.LoanCreateAPIView.as_view(), name='loan-add'),
    path('item/loan/edit/<int:loan_id>/', views.LoanUpdateAPIView.as_view(), name='loan-edit'),
    path('item/loan/delete/<int:loan_id>/', views.LoanDestroyAPIView.as_view(), name='loan-delete'),

    # Endpoints de la tabla LOANITEMS
    path('item/loan/detail/list/', views.LoanItemsListAPIView.as_view(), name='loan-item-list'),
    path('item/loan/detail/add/', views.LoanItemsCreateAPIView.as_view(), name='loan-item-add'),
    path('item/loan/detail/edit/<int:loan_items_id>/', views.LoanItemsUpdateAPIView.as_view(), name='loan-item-edit'),
    path('item/loan/detail/delete/<int:loan_items_id>/', views.LoanItemsDestroyAPIView.as_view(), name='loan-item-delete'),

    # Endpoints de la tabla INVENTORY
    #path('vault/inventory/list/', views.InventoryListAPIView.as_view(), name='intentory-list'),
    #path('vault/inventory/add/', views.InventoryCreateAPIView.as_view(), name='intentory-add'),
    #path('vault/inventory/edit/<int:vault_id>/', views.InventoryCreateAPIView.as_view(), name='intentory-edit'),
    #path('vault/inventory/delete/<int:vault_id>/', views.InventoryCreateAPIView.as_view(), name='intentory-delete'),

    # Endpoints de la tabla VAULT
    path('vault/list/', views.VaultListAPIView.as_view(), name='vault-list'),
    path('vault/add/', views.VaultCreateAPIView.as_view(), name='vault-add'),
    path('vault/edit/<int:vault_id>/', views.VaultUpdateAPIView.as_view(), name='vault-edit'),
    path('vault/delete/<int:vault_id>/', views.VaultDestroyAPIView.as_view(), name='vault-delete'),

    # Endpoints de la tabla SCHEDULE
    path('vault/schedule/list/', views.ScheduleListAPIView.as_view(), name='intentory-list'),
    path('vault/schedule/add/', views.ScheduleCreateAPIView.as_view(), name='intentory-add'),
    path('vault/schedule/edit/<int:schedule_id>/', views.ScheduleUpdateAPIView.as_view(), name='intentory-add'),
    path('vault/schedule/delete/<int:schedule_id>/', views.ScheduleDestroyAPIView.as_view(), name='intentory-add'),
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
