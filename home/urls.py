# from django.contrib import admin
# from django.urls import path

# from . import views

# urlpatterns = [
#     path('', views.home, name='home'),
#     path('authentication/', views.authentication, name='authentication'),
#     path('get-parties/', views.get_parties, name='get-parties'),
#     path('create-vote/', views.create_vote, name='create-vote'),
#     path('send-otp/', views.send_otp, name='send-otp'),
#     path('verify-otp/', views.verify_otp, name='verify-otp'),
#     path('create-dummy-data/', views.create_dummy_data, name='create-dummy-data'),
#     path('show-result/', views.show_result, name='show-result'),
#     path('mine-block/', views.mine_block, name='mine-block'),
#     path('start-mining/', views.start_mining, name='start-mining'),
#     path('blockchain/', views.blockchain, name='blockchain'),
#     path('block-info/', views.block_info, name='block-info'),
#     path('sync-block/', views.sync_block, name='sync-block'),
#     path('verify-block/', views.verify_block, name='verify-block'),
#     path('track-server/', views.track_server, name='track-server'),
# ]

from django.contrib.auth import views as auth_views
from django.urls import path
from . import views
from .views import admin_login, admin_home, voter_home


urlpatterns = [
    path('', views.main_home, name='main_home'),  # New: Select Voter or Admin
    path('voter_home/', views.voter_home, name='voter_home'),  # New: Voter Home
    path('admin_login/', admin_login, name='admin_login'),
    path('admin_home/', views.admin_home, name='admin_home'),  # New: Admin Home
    path('admin_logout/', views.admin_logout, name='admin_logout'),
    path('mine_block/', views.mineblock, name='mineblock'),
    path('authentication/', views.authentication, name='authentication'),
    path('get-parties/', views.get_parties, name='get-parties'),
    path('create-vote/', views.create_vote, name='create-vote'),
    path('send-otp/', views.send_otp, name='send-otp'),
    path('verify-otp/', views.verify_otp, name='verify-otp'),
    
    # Admin-Only Features
    path('create-dummy-data/', views.create_dummy_data, name='create-dummy-data'),
    path('show-result/', views.show_result, name='show-result'),
    path('mine-block/', views.mine_block, name='mine-block'),
    path('start-mining/', views.start_mining, name='start-mining'),
    path('blockchain/', views.blockchain, name='blockchain'),
    path('block-info/', views.block_info, name='block-info'),
    path('sync-block/', views.sync_block, name='sync-block'),
    path('verify-block/', views.verify_block, name='verify-block'),
    path('track-server/', views.track_server, name='track-server'),
]
