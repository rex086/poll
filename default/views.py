from django.shortcuts import render
from .models import Poll,Option
from django.views.generic import ListView
from django.views.generic import DetailView
from django.views.generic import RedirectView,CreateView,UpdateView,DeleteView
from django.urls import reverse,reverse_lazy
#from django.views.generic import *
# Create your views here.
def poll_list(req):
    polls = Poll.objects.all()
    return render(req,'list.html',{'poll_list': polls,})

class Polllist(ListView):
    model = Poll

class PollView(DetailView):
    model = Poll
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['option_list']=Option.objects.filter(poll_id=self.object.id)
        return ctx

class PollVote(RedirectView):
    def get_redirect_url(self, *args,**kwargs):
        option =Option.objects.get(id = self.kwargs['oid'])
        option.votes +=1
        option.save()
        # return reverse('pv', args=[option.poll_id])
        return reverse('pv', kwargs={'pk': option.poll_id})


class PollCreate(CreateView):#model和createview一定要放 沒指定的話不知道放什麼
    model = Poll
    #fields = "__all__"
    fields = ["subject","desc"]
    success_url= reverse_lazy('pl')#每次創立完之後你要回哪裡
    def get_success_url(self):
        return reverse_lazy("pv",kwargs ={'pk': self.object.id})
class PollEdit(UpdateView):
    model = Poll
    fields = '__all__'

    def get_success_url(self):
        return reverse_lazy("pv",kwargs ={'pk': self.object.id})
class PollDelete(DeleteView):
    model = Poll
    success_url = reverse_lazy('pl')


class OptionCreate(CreateView):
    model = Option
    fields = ['title']
    
        
    def form_valid(self, form): #做表單的檢查
        form.instance.poll_id = self.kwargs['pk']
        return super().form_valid(form)
    def get_success_url(self):  #回去的路徑是不固定的
        return reverse('pv',kwargs = {'pk': self.object.poll_id})
class OptionEdit(UpdateView):
    model = Option
    fields = ['title']
    pk_url_kwarg ='oid'
    def get_success_url(self):  #回去的路徑是不固定的
        return reverse('pv',kwargs = {'pk': self.object.poll_id})
class OptionDelete(DeleteView):
    model = Option
    
    def get_success_url(self):  #回去的路徑是不固定的
        return reverse('pv',kwargs = {'pk': self.object.poll_id})
    