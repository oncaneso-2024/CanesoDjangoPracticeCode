from django.template import loader
from django.http import HttpResponse
from .models import Member

def members(request):
    mymembers = Member.objects.all()
    template = loader.get_template('myfirst.html')
    context = {
        'mymembers': mymembers,
    }
    return HttpResponse(template.render(context, request))