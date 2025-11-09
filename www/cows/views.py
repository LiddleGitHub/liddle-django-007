'''
cows views
2025.10.27
'''
from django.http import HttpResponse
from django.template import loader
from .models import Cow

def cowsmain(request):
  template = loader.get_template('cowsmain.html')
  return HttpResponse(template.render())

def all_cows(request):
    mycows = Cow.objects.all().values()
    template = loader.get_template('all_cows.html')
    context = {
         'mycows': mycows,
    }
    return HttpResponse(template.render(context, request))

# details.html <li>....</li>
def cow_details(request, id):
  mycows = Cow.objects.get(id=id)
  template = loader.get_template('details.html')
  context = {
    'mycows': mycows,
  }
  return HttpResponse(template.render(context, request))




# test without destroying data
def testing(request):
  template = loader.get_template('template.html')
  context = {
    'fruits': ['Apple', 'Banana', 'Cherry'],
  }
  return HttpResponse(template.render(context, request))