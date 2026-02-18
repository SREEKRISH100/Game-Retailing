"""
URL configuration for Ediagnostic project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from EdiagApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Index),
    path('login/',views.login),
    path('cust_reg',views.cust_reg),
    path('rent_reg',views.rent_reg),
    path('deliv_reg',views.deliv_reg),
    path('adm_home',views.adm_home),
    path('rent_home',views.rent_home),
    path('user_home',views.user_home),
    path('delivery_home',views.delivery_home),
    path('adm_users',views.adm_users),
    path('adm_renters',views.adm_renters),
    path('adm_deliv',views.adm_deliv),
    path('adm_app_user',views.adm_app_user),
    path('adm_rej_user',views.adm_rej_user),
    path('adm_app_renter',views.adm_app_renter),
    path('adm_rej_renter',views.adm_rej_renter),
    path('adm_app_deliv',views.adm_app_deliv),
    path('adm_rej_deliv',views.adm_rej_deliv),
    path('user_profile',views.user_profile),
    path('rent_profile',views.rent_profile),
    path('deliv_profile',views.deliv_profile),
    path('deliv_vw_alloc',views.deliv_vw_alloc),
    path('rent_add_prod',views.rent_add_prod),
    path('rent_update_prod',views.rent_update_prod),
    path('rent_del_prod',views.rent_del_prod),
    path('deliv_mark_deliv_to_cust',views.deliv_mark_deliv_to_cust),
    path('deliv_mark_deliv_to_rent',views.deliv_mark_deliv_to_rent),
    path('rent_vw_prod',views.rent_vw_prod),
    path('rent_vw_reqs',views.rent_vw_reqs),
    path('rent_vw_more',views.rent_vw_more),
    path('user_vw_more',views.user_vw_more),
    path('rent_vw_deliv',views.rent_vw_deliv),
    path('rent_assign_delivery',views.rent_assign_delivery),
    path('user_vw_prods',views.user_vw_prods),
    path('user_req_prod',views.user_req_prod),
    path('user_vw_reqs',views.user_vw_reqs),
    path('user_vw_noti',views.user_vw_noti),
    path('rent_appr_req',views.rent_appr_req),
    path('user_pay',views.user_pay),
    path('user_add_feed',views.user_add_feed),
    path('rent_vw_feed',views.rent_vw_feed),
    path('admin_vw_feed',views.admin_vw_feed),
    path('adm_vw_orders',views.adm_vw_orders),
    path('adm_vw_more',views.adm_vw_more),
    path('adm_vw_progress',views.adm_vw_progress),
    

    
    # path('client_reg',views.client_reg),
    # path('lab_reg',views.lab_reg),

    # path('admin_home',views.admin_home),

    # path('lab_home',views.lab_home),
    # path('lab_tests',views.lab_tests),
    # path('labDelTest',views.labDelTest),
    # path('lab_slots',views.lab_slots),

    # path('user_home',views.user_home),
]
