from django.shortcuts import render,redirect 
from django.urls import reverse
# Create your views here.
from django.http import HttpResponse
from .models import Post,AboutUs
from .forms import ContactForm
from .models import Contact
# from django.http import Http404
# STATIC DATAS
# posts=[
#     {'post_id':1,'title':'first post','content':'this is the first post'},
#     {'post_id':2,'title':'second post','content':'this is the second post'},
#     {'post_id':3,'title':'third post','content':'this is the third post'},
#     {'post_id':4,'title':'forth post','content':'this is the forth post'},
#     {'post_id':5,'title':'fifth post','content':'this is the fifth post'},
# ]

def index(request):
    blog_title='Latest blog'
    #return HttpResponse("Hello World")
    # getting datas from post model
    posts=Post.objects.all()
    return render(request,"blog/index.html",{"posts":posts,'blog_title':blog_title} )
def detail(request,post_id):
    #return HttpResponse(f'you are viewing the page{post_id}')
    # post=next((post for post in post if post['post_id'] == post_id),None)
    # return render(request,"blog/detail.html",{"post":post}) 
    try:
        post=Post.objects.get(pk=post_id)
    except Post.DoesNotExist: 
        return HttpResponse("post not found")   
    return render(request,"blog/detail.html",{"post":post})
def old_url_redirect(request):
    return redirect(reverse("blog:new_page_url"))

def new_url_view(request):
    return HttpResponse("this is the new url")

def contact(request):
    if request.method=="POST":
        form=ContactForm(request.POST)
        if form.is_valid():
            #MANUALLY SAVE TO DB
            Contact.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message']
            )
            success_message='your message has been saved in the database!'
            return render(request,'blog/contact.html',{
                'form':ContactForm(), # reset form
                'success_message':success_message
            })
    else:
        form=ContactForm()
    return render(request,'blog/contact.html',{'form':form})    
def about(request):
    about_content=AboutUs.objects.first()
    if about_content is None or not about_content.content:
        about_content="Default content goes here."
    else:
        about_content=about_content.content 

    return render(request,'blog/about.html',{'about_content':about_content})