"""
URL configuration for styletransfer project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('login_get/',views.login_get),
    path('home_get/',views.home_get),
    path('block_unblock_get/',views. block_unblock_get),
    path('verify_expert_get/',views. verify_expert_get),
    path('view_auction_details_get/',views.view_auction_details_get),
    path('view_complaint_get/',views.view_complaint_get),
    path('view_feedback_get/',views.view_feedback_get),
    path('view_user_get/',views.view_user_get),
    path('view_work_get/',views.view_work_get),
    path('login_post/',views.login_post),
    path('expert_bidding_get/',views.expert_bidding_get),
    path('expert_class_schedule_get/',views.expert_class_schedule_get),
    path('expert_add_work_get/',views.expert_add_work_get),
    path('expert_edit_biding_get/',views.expert_edit_biding_get),
    path('delete_class_schedule/<id>',views.delete_class_schedule),
    path('expert_edit_class_schedule_get/<id>',views.expert_edit_class_schedule_get),
    path('expert_edit_class_schedule_post/',views.expert_edit_class_schedule_post),
    path('expert_edit_profile_get/',views.expert_edit_profile_get),
    path('expert_edit_work_get/<id>',views.expert_edit_work_get),
    path('expert_home_get/',views.expert_home_get),
    path('expert_view_biding_get/',views.expert_view_biding_get),
    path('expert_view_class_request_get/',views.expert_view_class_request_get),
    path('expert_view_class_schedule_get/',views.expert_view_class_schedule_get),
    path('expert_view_feedback_get/',views.expert_view_feedback_get),
    path('expert_view_profile_get/',views.expert_view_profile_get),
    path('expert_view_request_update_student_get/',views.expert_view_request_update_student_get),
    path('expert_edit_class_schedule_get/',views.expert_edit_class_schedule_get),
    path('expert_view_schedule_get/',views.expert_view_schedule_get),
    path('expert_view_work_request_get/',views.expert_view_work_request_get),
    path('expert_edit_class_schedule_get/',views.expert_edit_class_schedule_get),
    path('expert_auction_get/',views.expert_auction_get),
    path('add_auction_post/',views.add_auction_post),
    path('delete_auction/<id>',views.delete_auction),
    path('edit_auction_get/<id>',views.edit_auction_get),
    path('edit_auction_post/',views.edit_auction_post),
    path('expert_registration_post/',views.expert_registration_post),
    path('expert_registration_get/',views.expert_registration_get),
    path('accept_expert/<id>',views.accept_expert),
    path('reject_expert/<id>',views.reject_expert),
    path('expert_class_schedule_post/',views.expert_class_schedule_post),
    path('expert_add_work_post/',views.expert_add_work_post),
    path('expert_view_work_get/',views.expert_view_work_get),
    path('expert_edit_work_post/',views.expert_edit_work_post),
    path('view_auction_get/',views.view_auction_get),
    path('delete_work/<id>',views.delete_work),
    path('add_bid_get/', views.add_bid_get),
    path('edit_profile_get/', views.edit_profile_get),
    path('send_complaint_get/', views.send_complaint_get),
    path('send_complaint_post/', views.send_complaint_post),
    path('send_feedback_get/', views.send_feedback_get),
    path('send_request_get/', views.send_request_get),
    path('user_registration_get/', views.user_registration_get),
    path('user_view_auction_get/', views.user_view_auction_get),
    path('view_bid_get/', views.view_bid_get),
    path('view_classschedule_get/', views.view_classschedule_get),
    path('user_view_complaint_get/<id>', views.user_view_complaint_get),
    path('user_view_expert_get/', views.user_view_expert_get),
    path('view_profile_get/', views.view_profile_get),
    path('edit_profile_post/', views.edit_profile_post),
    path('user_view_work_get/<id>', views.user_view_work_get),
    path('user_home_get/', views.user_home_get),
    path('user_registration_post/', views.user_registration_post),
    path('user_view_expert_get/', views.user_view_expert_get),
    path('accept_work/<id>', views.accept_work),
    path('reject_work/<id>', views.reject_work),
    path('send_work_request/<id>', views.send_work_request),
    path('send_work_request_post/', views.send_work_request_post),
    path('view_work_req_status/', views.view_work_req_status),



]
