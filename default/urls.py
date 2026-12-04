from django.urls import path
from .views import poll_list, Polllist,PollView,PollVote,PollCreate
urlpatterns = [
    path("",Polllist.as_view(), name='pl'),
    path("<int:pk>/",PollView.as_view(), name='pv'),
    path("vote/<int:oid>/", PollVote.as_view(), name="vote"),
    path("new/",PollCreate.as_view(),name = "pc"),
]