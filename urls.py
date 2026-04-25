"""
URL configuration for Garbage_collector project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path

from myapp import views

urlpatterns = [
    path('', views.home, name='home'),
    path('adminhome/', views.adminhome, name='adminhome'),
    path('addagent/', views.addagent, name='addagent'),
    path('member_register/', views.member_register, name='member_register'),
    path('Login/', views.login, name='login'),
    path('adminmanagecomplaint/', views.view_complaints, name='adminmanagecomplaint'),
    path('adminreply/<int:id>', views.adminreply, name='adminreply'),
    path('feedback/', views.feedback, name='feedback'),
    # path('viewreply/',views.view_replie,name='viewreply'),
    path('viewtrash/', views.view_trash, name='viewtrash'),
    path('agentedit/', views.agent_edit, name='agentedit'),
    path('agent/', views.agent, name='agent'),
    path('agentprofile/', views.agent_profile, name='agentprofile'),
    path('agentviewtrash/', views.agent_viewtrash, name='agentviewtrash'),
    path('viewmember/', views.view_member, name='viewmember'),
    path('member/', views.member, name='member'),
    path('view_memberprofile', views.view_memberprofile, name='view_memberprofile'),
    path('view_agents/', views.view_agents, name='view_agents'),
    path('member_complaint/', views.member_complaint, name='member_complaint'),
    path('member_feedback/', views.member_feedback, name='member_feedback'),
    path('image_upload/<int:id>', views.image_upload, name='image_upload'),
    path('memberviewagents/', views.memberviewagents, name='memberviewagents'),
    path('deleteagents/<int:id>', views.delete_agents, name='delete_agents'),
    path('editagent/<int:id>', views.editagent, name='editagent'),
    path('membertrashdetection/', views.member_trash_detection, name='membertrashdetection'),
    path('memberviewrequests', views.member_view_uploaded_requests, name='memberviewrequests'),
    # path('accept_request/<int:id>',views.accept_request,name='accept_request'),
    # path('reject_request/<int:id>',views.reject_request,name='reject_request'),
    # path('collection_status/<int:id>',views.collection_status,name='collection_status'),
    path('member_edit/<int:id>', views.member_profile_edit, name='member_edit'),
    path('about/', views.about, name='about'),
    path('logout/', views.user_logout, name='logout'),


# ===============================================================================================================

    path('member/detection/', views.member_trash_detection, name='member_trash_detection'),
    path('member/requests/', views.member_view_uploaded_requests, name='member_view_uploaded_requests'),
    path('member/send-request/<int:trash_id>/', views.member_send_request, name='member_send_request'),

    path('agent/trash/', views.agent_viewtrash, name='agent_viewtrash'),
    path('agent/detect/<int:request_id>/', views.agent_detect, name='agent_detect'),
    path('agent/accept/<int:request_id>/', views.agent_accept_request, name='agent_accept_request'),
    path('agent/reject/<int:request_id>/', views.agent_reject_request, name='agent_reject_request'),
    path('agent/collected/<int:request_id>/', views.agent_mark_collected, name='agent_mark_collected'),

]
