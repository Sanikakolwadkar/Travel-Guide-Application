from django.urls import path
from . import views
urlpatterns=[
    path('',views.home,name='home'),
    path('activity_list',views.activity_list,name='activity_list'),
    path('activity_create',views.activity_create,name='activity_create'),
    path('activity_update/<int:aid>',views.activity_update,name='activity_update'),
    path('activity_delete/<int:aid>',views.activity_delete,name='activity_delete'),
    path('activity_delete_permanent/<int:aid>',views.activity_delete_permanent,name='activity_delete_permanent'),
    path('activity_image_view/<int:aid>',views.activity_image_view,name='activity_image_view'),
    path('activity_history/',views.activity_history,name='activity_history'),
    path('activity_restore/<int:s_id>',views.activity_restore,name='activity_restore'),

    path('destinations/', views.destination_list, name='destination_list'),
    path('destinations/create/', views.destination_create, name='destination_create'),
    path('destination_update/<int:did>', views.destination_update, name='destination_update'),
    path('destination_delete/<int:did>', views.destination_delete, name='destination_delete'),
    path('destination_view/<int:did>', views.destination_view, name='destination_view'),
    path('destination_history/',views.destination_history,name='destination_history'),
    path('destination_restore/<int:s_id>',views.destination_restore,name='destination_restore'),
    path('destination_delete_permanent/<int:aid>',views.destination_delete_permanent,name='destination_delete_permanent'),
]