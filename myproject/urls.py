from django.urls import path, include

urlpatterns = [
    #
    path('dogs/', include('dogs.urls')),
    path('', views.dog_list, name='dog_list'),
    path('<int:pk>/', views.dog_detail, name='dog_detail'),
]

