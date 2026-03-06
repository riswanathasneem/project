from datetime import datetime
from django.contrib.auth.models import User, Group

from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect


# Create your views here.
from myapp.models import *


def login_get(request):
    return render(request,'login.html')


def login_post(request):
    username = request.POST['username']
    password = request.POST['password']

    ob = authenticate(request, username=username, password=password)
    if ob is not None:
        if ob.groups.filter(name='Admin').exists():
            login(request, ob)
            return redirect('/myapp/home_get/')
        elif ob.groups.filter(name='Expert').exists():
            obb = Expert_table.objects.get(LOGIN_id=ob.id)
            if obb.ststus == "accepted":
                login(request, ob)
                return redirect('/myapp/expert_home_get/')
        elif ob.groups.filter(name='User').exists():
            login(request, ob)
            return redirect('/myapp/user_home_get/')

        else:
            messages.error(request, 'invalid username or password')
            return redirect('/myapp/login/')
    else:
        messages.error(request, 'invalid username or password')
        return redirect('/myapp/login_get/')

def home_get(request):
    return render(request,'home.html')


def block_unblock_get(request):
    return render(request,'block and unblock expert.html')


def send_reply_get(request):
    return render(request,'send reply.html')


def verify_expert_get(request):
    a=Expert_table.objects.filter(ststus='pending')
    return render(request,'verify expert.html',{"data":a})
def accept_expert(request,id):
    a=Expert_table.objects.get(id=id)
    a.ststus='accepted'
    a.save()
    return redirect('/myapp/verify_expert_get/')
def reject_expert(request,id):
    a=Expert_table.objects.get(id=id)
    a.ststus='rejected'
    a.save()
    return redirect('/myapp/verify_expert_get/')

def view_auction_details_get(request):
    a=Auction_table.objects.all()
    return render(request,'view auction details.html',{"data":a})


def view_complaint_get(request):
    a=complaint_table.objects.all()
    return render(request,'view complaint.html',{"data":a})


def view_feedback_get(request):
    a=feedback_table.objects.all()
    return render(request,'view feedback.html',{"data":a})


def view_user_get(request):
    a=user_table.objects.all()
    return render(request,'view user.html',{"data":a})


def view_work_get(request):
    a=works_table.objects.all()
    return render(request,'view work.html',{'data':a})
####################################################################################



def expert_bidding_get(request):
    return render(request,'Expert/add bidding.html')

# def expert_bidding_post(request):



def expert_class_schedule_get(request):
    return render(request,'Expert/add class schedule.html')

def expert_class_schedule_post(request):
    date=request.POST['date']
    from_time=request.POST['from_time']
    To_time=request.POST['to_date']
    location=request.POST['location']

    a=class_schedule()
    a.date=date
    a.from_time=from_time
    a.To_time=To_time
    a.location=location
    a.EXPERT=Expert_table.objects.get(LOGIN_id=request.user.id)
    a.save()
    return redirect('/myapp/expert_view_class_schedule_get/')



def expert_add_work_get(request):
    return render(request,'Expert/add work.html')
def expert_add_work_post(request):
    work=request.POST['work']
    details=request.POST['details']
    date=request.POST['date']
    artstyle=request.POST['art style']

    a=works_table()
    a.work=work
    a.date=date
    a.details=details
    a.art_style=artstyle
    a.EXPERT=Expert_table.objects.get(LOGIN_id=request.user.id)
    a.save()
    return redirect('/myapp/expert_view_work_get/')



def expert_edit_biding_get(request):
    return render(request,'Expert/edit biding.html')




def expert_edit_profile_get(request):
    return render(request,'Expert/edit profile.html')
def expert_edit_profile_post(request):
    name=request.POST['name']
    photo=request.FILES['photo']
    phone=request.FILES['phone']
    email=request.POST['email']
    place=request.POST['place']
    pin=request.POST['pin']

    a=Expert_table.objects.get(LOGIN_id=request.user.id)
    a.name=name
    a.place=place
    a.photo=photo
    a.phoneno=phone
    a.email=email
    a.pin=pin
    a.save()
    return redirect('/myapp/expert_home_get/')


def expert_edit_work_get(request,id):
    request.session['wid']=id
    a=works_table.objects.get(id=id)
    return render(request,'Expert/edit work.html',{"data":a})

def expert_edit_work_post(request):
    work = request.POST['work']
    details = request.POST['details']
    date = request.POST['date']
    artstyle = request.POST['art style']

    a = works_table.objects.get(id=request.session['wid'])
    a.work = work
    a.date = date
    a.details = details
    a.art_style = artstyle
    a.save()
    return redirect('/myapp/expert_view_work_get/')

def delete_work(request,id):
    a=works_table.objects.get(id=id)
    a.delete()
    return redirect('/myapp/expert_view_work_get/')

def expert_home_get(request):
    return render(request,'Expert/Expert Home.html')


def user_home_get(request):
    return render(request,'user/userhome.html')


def expert_view_biding_get(request):
    return render(request,'Expert/view biding.html')


def expert_view_class_request_get(request):
    return render(request,'Expert/view class request.html')


def expert_view_class_schedule_get(request):
    a=class_schedule.objects.filter(EXPERT__LOGIN_id=request.user.id)
    return render(request,'Expert/view class schedule.html',{"data":a})


def expert_view_feedback_get(request):
    return render(request,'Expert/view feedback.html')


def expert_view_profile_get(request):
    a=Expert_table.objects.get(LOGIN_id=request.user.id)
    return render(request,'Expert/view profile.html',{"data":a})


def expert_view_request_update_student_get(request):
    return render(request,'Expert/view request_update student.html')


def expert_edit_class_schedule_get(request,id):
    request.session['cid']=id
    a=class_schedule.objects.get(id=id)
    return render(request,'Expert/edit class schedule.html',{"data":a})

def expert_edit_class_schedule_post(request):
    date = request.POST['date']
    from_time = request.POST['from_time']
    To_time = request.POST['to_time']
    location = request.POST['location']

    a = class_schedule.objects.get(id=request.session['cid'])
    a.date = date
    a.from_time = from_time
    a.To_time = To_time
    a.location = location
    a.save()
    return redirect('/myapp/expert_view_class_schedule_get/')

def delete_class_schedule(request,id):
    a=class_schedule.objects.get(id=id)
    a.delete()
    return redirect('/myapp/expert_view_class_schedule_get/')
def expert_view_schedule_get(request):
    return render(request,'Expert/view class schedule.html')


def expert_view_work_request_get(request):
    a=work_request_table.objects.filter(EXPERT__LOGIN_id=request.user.id)
    return render(request,'Expert/view work request.html',{"data":a})

def accept_work(request,id):
    a=work_request_table.objects.get(id=id)
    a.ststus='accepted'
    a.save()
    return redirect('/myapp/expert_view_work_request_get/')
def reject_work(request,id):
    a=work_request_table.objects.get(id=id)
    a.ststus='rejected'
    a.save()
    return redirect('/myapp/expert_view_work_request_get/')

def expert_auction_get(request):
    return render(request,'Expert/Auction.html')
def add_auction_post(request):
    painting=request.FILES['painting']
    details=request.POST['details']
    base_price=request.POST['base_price']
    ending_date=request.POST['ending_date']

    a=Auction_table()
    a.painting=painting
    a.details=details
    a.base_price=base_price
    a.ending_date=ending_date
    a.date=datetime.now().today()
    a.EXPERT=Expert_table.objects.get(LOGIN_id=request.user.id)
    a.save()
    return redirect('/myapp/view_auction_get')


def edit_auction_get(request,id):
    request.session['aid']=id
    a=Auction_table.objects.get(id=id)
    return render(request,'EXPERT/edit Auction.html',{"data":a})
def edit_auction_post(request):
    details = request.POST['details']
    base_price = request.POST['base_price']
    ending_date = request.POST['ending_date']

    a = Auction_table.objects.get(id=request.session['aid'])
    if 'painting' in request.FILES:
        painting = request.FILES['painting']
        a.painting = painting
    a.details = details
    a.base_price = base_price
    a.ending_date = ending_date
    a.date = datetime.now().today()
    a.save()
    return redirect('/myapp/view_auction_get')

def delete_auction(request,id):
    a=Auction_table.objects.get(id=id)
    a.delete()
    return redirect('/myapp/view_auction_get/')
def view_auction_get(request):
    a=Auction_table.objects.filter(EXPERT__LOGIN_id=request.user.id)
    return render(request,'EXPERT/view Auction.html',{"data":a})

def expert_registration_get(request):
    return render(request,'Expert/Expert registration.html')

def expert_registration_post(request):
    name=request.POST['name']
    photo=request.FILES['photo']
    gender=request.POST['gender']
    Dob=request.POST['Dob']
    Experience=request.POST['Experience']
    phoneno=request.POST['phoneno']
    email=request.POST['email']
    username=request.POST['username']
    password=request.POST['password']

    user=User.objects.create_user(username=username,password=password)
    user.save()
    user.groups.add(Group.objects.get(name='Expert'))

    a=Expert_table()
    a.name=name
    a.photo=photo
    a.gender=gender
    a.Dob=Dob
    a.phoneno=phoneno
    a.email=email
    a.Experience=Experience
    a.LOGIN=user
    a.ststus='pending'
    a.save()
    return redirect('/myapp/login_get/')


def expert_view_work_get(request):
    a=works_table.objects.filter(EXPERT__LOGIN_id=request.user.id)
    return render(request,'EXPERT/view work.html',{"data":a})










####################################################################################################


def add_bid_get(request):
    return render(request,'user/add bid.html')

def add_bid_post(request):
    aid=request.session['aid']
    amount=request.POST['amount']
    a=biding_table()
    a.Amount=amount
    a.date=datetime.now()
    a.ststus='pending'
    a.USER=user_table.objects.get(LOGIN_id=request.user.id)
    a.Auction_id=aid
    a.save()
    return redirect('/myapp/user_view_expert_get/')


def edit_profile_get(request):
    a=user_table.objects.get(LOGIN_id=request.user.id)
    return render(request,'user/edit profile.html',{"data":a})
def edit_profile_post(request):
    name=request.POST['name']
    image=request.FILES['image']
    phone=request.POST['phone']
    email=request.POST['email']
    place=request.POST['place']
    post=request.POST['post']
    pin=request.POST['pin']

    a=user_table.objects.get(LOGIN_id=request.user.id)
    a.name=name
    a.image=image
    a.phoneno=phone
    a.place=place
    a.email=email
    a.post=post
    a.pin=pin
    a.save()
    return redirect('/myapp/view_profile_get/')

def send_complaint_get(request):
    return render(request,'user/send complaint.html')
def send_complaint_post(request):
    eid=request.session['eid']
    complaint=request.POST['complaint']
    a=complaint_table()
    a.complaint=complaint
    a.date=datetime.now().today()
    a.USER=user_table.objects.get(LOGIN_id=request.user.id)
    a.EXPERT_id=eid
    a.save()
    return redirect(f'/myapp/user_view_complaint_get/{eid}')
def send_feedback_get(request,id):
    request.session['eid']=id
    return render(request,'user/send feedback.html')

def send_feedback_post(request):
    eid=request.session['eid']
    feedback=request.POST['feedback']
    rating=request.POST['rating']
    a=feedback_table()
    a.date=datetime.now().today()
    a.feedback=feedback
    a.rating=rating
    a.USER=user_table.objects.get(LOGIN_id=request.user.id)
    a.EXPERT_id=eid
    a.save()
    return redirect('/myapp/user_view_expert_get/')


def send_request_get(request):
    return render(request,'user/send request.html')
def send_request_post(request):
    aid=request.session['aid']
    photo=request.FILES['photo']
    details=request.POST['details']
    price=request.POST['price']
    a=work_request_table()
    a.photo=photo
    a.details=details
    a.price=price
    a.ststus='pending'
    a.EXPERT_id=aid
    a.USER=user_table.objects.get(LOGIN_id=request.user.id)
    a.save()
    return redirect('/myapp/user_home_get/')

def user_registration_get(request):
    return render(request,'user/user registration.html')

def user_registration_post(request):
    name=request.POST['name']
    image=request.FILES['image']
    phone=request.POST['phone']
    email=request.POST['email']
    place=request.POST['place']
    post=request.POST['post']
    pin=request.POST['pin']
    username=request.POST['username']
    password=request.POST['password']
    user=User.objects.create_user(username=username,password=password)
    user.save()
    user.groups.add(Group.objects.get(name='User'))

    a=user_table()
    a.name=name
    a.place=place
    a.image=image
    a.email=email
    a.phoneno=phone
    a.post=post
    a.pin=pin
    a.LOGIN=user
    a.save()
    return redirect('/myapp/login_get/')

def user_view_auction_get(request):
    a=Auction_table.objects.all()
    return render(request,'user/view auction.html',{'data':a})

def view_bid_get(request):
    a=biding_table.objects.all()
    return render(request,'user/view bid.html',{"data":a})

def view_classschedule_get(request):
    a=class_schedule.objects.all()
    return render(request,'user/view class schedule.html',{"data":a})

def user_view_complaint_get(request,id):
    request.session['eid']=id
    a=complaint_table.objects.filter(EXPERT__id=id)
    return render(request,'user/view complaint.html',{"data":a})

def user_view_expert_get(request):
    a=Expert_table.objects.filter(ststus='accepted')
    return render(request,'user/view expert.html',{"data":a})

def view_profile_get(request):
    a=user_table.objects.get(LOGIN_id=request.user.id)
    return render(request,'user/view profile.html',{"data":a})


def user_view_work_get(request,id):
    request.session['eid']=id
    a=works_table.objects.filter(EXPERT__id=id)
    return render(request,'user/view work.html',{"data":a})

def send_work_request(request,id):
    request.session['wid']=id
    return render(request,'user/send request.html')

def send_work_request_post(request):
    eid=request.session['eid']
    image=request.FILES['image']
    details=request.POST['details']
    price=request.POST['price']

    a=work_request_table()
    a.photo=image
    a.details=details
    a.ststus='pending'
    a.price=price
    a.EXPERT_id=eid
    a.USER=user_table.objects.get(LOGIN_id=request.user.id)
    a.save()
    return redirect('/myapp/user_view_expert_get/')


def view_work_req_status(request):
    a=work_request_table.objects.filter(USER__LOGIN_id=request.user.id)
    return render(request,'user/view request status.html',{"data":a})

