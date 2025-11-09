'''
app010 views
2025.10.27
'''
from django.http import HttpResponse
from django.template import loader




def root(request):
  template = loader.get_template('index.html')
  return HttpResponse(template.render())



# test without destroying data
def testing(request):
  #template = loader.get_template('template.html')
  context = {
    'fruits': ['Apple', 'Banana', 'Cherry'],
  }
  return HttpResponse(template.render(context, request))
