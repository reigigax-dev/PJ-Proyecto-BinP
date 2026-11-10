import base64, json
from django.db.models import Max, Prefetch
from django.utils.decorators import method_decorator
from django.views.decorators.vary import vary_on_headers
from django.views.decorators.cache import cache_page
from rest_framework import generics, filters, viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view, action
from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from .models import (
    User, Worker,
    Item, Loan, LoanItems,
    Vault, Inventory,
    Schedule,
)
from .serializers import (
    # [LIST]
        LoanListSerializer,
        MyUserInfoSerializer,

    # [LIST - CREATE]
        UserListCreateSerializer,

    # [UPDATE - DESTROY]
        UserUpdateDestroySerializer, 

    # [CREATE - UPDATE - DESTROY]
        LoanCreateUpdateDestroySerializer,

    # [LIST - CREATE - UPDATE - DESTROY]
        WorkerSerializer,
        ItemSerializer, LoanItemsSerializer,
        VaultSerializer, InventorySerializer, ScheduleSerializer,
)
#from .filters import ProductFilter, InStockFilterBackend, OrderFilter



# USER Endpoints
class UserListAPIView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserListCreateSerializer

class UserCreateAPIView(generics.CreateAPIView):
    serializer_class = UserListCreateSerializer

class UserUpdateAPIView(generics.UpdateAPIView):
    queryset = User.objects.prefetch_related('groups', 'user_permissions')
    serializer_class = UserUpdateDestroySerializer
    lookup_url_kwarg = 'account'

class UserDestroyAPIView(generics.DestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserUpdateDestroySerializer
    lookup_url_kwarg = 'account'



# WORKER Endpoints
class WorkerListAPIView(generics.ListAPIView):
    queryset = Worker.objects.all()
    serializer_class = WorkerSerializer

class WorkerCreateAPIView(generics.CreateAPIView):
    serializer_class = WorkerSerializer

class WorkerUpdateAPIView(generics.UpdateAPIView):
    queryset = Worker.objects.all()
    serializer_class = WorkerSerializer
    lookup_url_kwarg = 'user'

class WorkerDestroyAPIView(generics.DestroyAPIView):
    queryset = Worker.objects.all()
    serializer_class = WorkerSerializer
    lookup_url_kwarg = 'user'



# ITEM Endpoints
class ItemListAPIView(generics.ListAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

class ItemCreateAPIView(generics.CreateAPIView):
    serializer_class = ItemSerializer

class ItemUpdateAPIView(generics.UpdateAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    lookup_url_kwarg = 'item_id'

class ItemDestroyAPIView(generics.DestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    lookup_url_kwarg = 'item_id'



# LOANITEMS Endpoints
class LoanItemsListAPIView(generics.ListAPIView):
    queryset = LoanItems.objects.all()
    serializer_class = LoanItemsSerializer

class LoanItemsCreateAPIView(generics.CreateAPIView):
    serializer_class = LoanItemsSerializer

class LoanItemsUpdateAPIView(generics.UpdateAPIView):
    queryset = LoanItems.objects.all()
    serializer_class = LoanItemsSerializer
    lookup_url_kwarg = 'loan_id'

class LoanItemsDestroyAPIView(generics.DestroyAPIView):
    queryset = LoanItems.objects.all()
    serializer_class = LoanItemsSerializer
    lookup_url_kwarg = 'loan_id'



# LOAN Endpoints
class LoanListAPIView(generics.ListAPIView):
    serializer_class = LoanListSerializer

    def get_queryset(self):
        return (Loan.objects.prefetch_related(
            Prefetch('loanitems_set', queryset=LoanItems.objects.select_related('item_fk'),)
        ))

class LoanCreateAPIView(generics.CreateAPIView):
    serializer_class = LoanCreateUpdateDestroySerializer

class LoanUpdateAPIView(generics.UpdateAPIView):
    queryset = Loan.objects.prefetch_related(
        Prefetch('loanitems_set', queryset=LoanItems.objects.select_related('item_fk'))
    )
    serializer_class = LoanCreateUpdateDestroySerializer
    lookup_url_kwarg = 'loan_id'

class LoanDestroyAPIView(generics.DestroyAPIView):
    queryset = Loan.objects.all()
    serializer_class = LoanCreateUpdateDestroySerializer
    lookup_url_kwarg = 'loan_id'



# VAULT Endpoints
class VaultListAPIView(generics.ListAPIView):
    queryset = Vault.objects.prefetch_related('schedule_fk','items')
    serializer_class = VaultSerializer

class VaultCreateAPIView(generics.CreateAPIView):
    serializer_class = VaultSerializer

class VaultUpdateAPIView(generics.UpdateAPIView):
    queryset = Vault.objects.all()
    serializer_class = VaultSerializer
    lookup_url_kwarg = 'vault_id'

class VaultDestroyAPIView(generics.DestroyAPIView):
    queryset = Vault.objects.all()
    serializer_class = VaultSerializer
    lookup_url_kwarg = 'vault_id'



# INVENTORY Endpoints
class InventoryListAPIView(generics.ListAPIView):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer

class InventoryCreateAPIView(generics.CreateAPIView):
    serializer_class = InventorySerializer

class InventoryUpdateAPIView(generics.UpdateAPIView):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
    lookup_url_kwarg = 'inventory_id'

class InventoryDestroyAPIView(generics.DestroyAPIView):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
    lookup_url_kwarg = 'inventory_id'



# SCHEDULE Endpoints
class ScheduleListAPIView(generics.ListAPIView):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer

class ScheduleCreateAPIView(generics.CreateAPIView):
    serializer_class = ScheduleSerializer

class ScheduleUpdateAPIView(generics.UpdateAPIView):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer
    lookup_url_kwarg = 'schedule_id'

class ScheduleDestroyAPIView(generics.DestroyAPIView):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer
    lookup_url_kwarg = 'schedule_id'




#
class MyUserInfoListAPIView(generics.ListAPIView):
    serializer_class = MyUserInfoSerializer
    
    def get_queryset(self):
        email_user = self.kwargs.get('email_user')

        if len(email_user) > 3:
            return User.objects.filter(email=email_user)
        else:
            user_id = int(email_user)
            return User.objects.filter(id=user_id)

@api_view(['POST'])
def TokenDecoderAPIView(request):
    token = request.data.get("token")
    enco_header, enco_payload, enco_signature = token.split(".")
    payload = enco_payload + "=" * (-len(enco_payload) % 4)
    payload_json = base64.urlsafe_b64decode(payload)
    payload_data = json.loads(payload_json)
    return Response({"decoded_token": payload_data})


"""
EJEMPLOS DE VISTAS DE LOS ENDPOINTS DE LAS API'S
# Endpoints de la tabla --TEST--
class TestListAPIView(generics.ListAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSeralizer

class TestDetailAPIView(generics.RetrieveAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSeralizer



# Endpoints de la tabla --PRODUCT--
class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.order_by('pk')
    serializer_class = ProductSerializer
    filterset_class = ProductFilter
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
        InStockFilterBackend,
    ]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price', 'stock']
    pagination_class = None
#   pagination_class.page_size = 2
#   pagination_class.page_query_param = 'pagemun'
#   pagination_class.page_size_query_param = 'size'
#   pagination_class.max_page_size = 4

    @method_decorator(cache_page(60 * 15, key_prefix='product_list'))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    def get_queryset(self):
        import time
        time.sleep(2)
        return super().get_queryset()

    def get_permissions(self):
        self.permission_classes = [AllowAny]
        if self.request.method == 'POST':
            self.permission_classes = [IsAdminUser]
        return super().get_permissions()

class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_url_kwarg = 'product_id'

    def get_permissions(self):
        self.permission_classes = [AllowAny]
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            self.permission_classes = [IsAdminUser]
        return super().get_permissions()

class ProductInfoView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductInfoSerializer({
            'products': products,
            'count': len(products),
            'max_price': products.aggregate(max_price=Max('price'))['max_price'],
        })
        return Response(serializer.data)



# Endpoints de la tabla --ORDER--
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related('items__product')
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = None
    filterset_class = OrderFilter
    filter_backends = [DjangoFilterBackend,]

    @method_decorator(cache_page(60 * 15, key_prefix='order_list'))
    @method_decorator(vary_on_headers('Authorization'))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_class(self):
        if self.action == 'create' or self.action == 'update':
            return OrderCreateSerializer
        return super().get_serializer_class()

    def get_queryset(self):
        qs = super().get_queryset()
        if not self.request.user.is_staff:
            qs = qs.filter(user=self.request.user)
        return qs

# Endpoints de la tabla --ORDER ITEM--
class OrderItemListAPIView(generics.ListAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

# Endpoints de la tabla --USER--
class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    pagination_class = None
"""