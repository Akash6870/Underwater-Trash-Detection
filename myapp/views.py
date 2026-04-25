from datetime import date
from django.shortcuts import redirect, render
from django.contrib.auth.models import User,Group
from django.contrib.auth import authenticate,login as auth_login
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import *
from django.contrib.auth.models import User, Group
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required



# Create your views here.

def adminhome(request):
    return render(request,"Adminhome.html")

def about(request):
    return render(request,'about.html')

def home(request):
    return render(request,"home.html")

@csrf_exempt
def addagent(request):
    if request.method == "POST":
        name = request.POST['Name']
        gender = request.POST['gender']
        dob = request.POST['dob']
        email = request.POST['Email']
        phone = request.POST['phone']
        photo = request.FILES['photo']
        place = request.POST['Place']
        district = request.POST['District']
        state = request.POST['State']
        pin = request.POST['Pin']
        username = request.POST['username']
        password = request.POST['password']


        # Check if username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('addagent')

        # Create user securely
        user = User.objects.create_user(username=username, password=password)
        user.save()

        # Add user to 'member' group
        try:
            group = Group.objects.get(name='agent')
        except Group.DoesNotExist:
            group = Group.objects.create(name='agent')
        user.groups.add(group)

        # Create member profile (assuming field is named 'user')
        Waste_collection_agent.objects.create(
            USER_ID=user,
            name=name,
            gender=gender,
            dob=dob,
            email=email,
            phone=phone,
            photo=photo,
            place=place,
            district=district,
            state=state,
            pin=pin,
        )

        messages.success(request, 'Agent registered successfully!')
        return redirect('addagent')

    
    return render(request,"addagent.html")


@never_cache
@csrf_exempt
def member_register(request):
    if request.method == "POST":
        name = request.POST['name']
        gender = request.POST['gender']
        dob = request.POST['dob']
        email = request.POST['email']
        phone = request.POST['phone']
        photo = request.FILES['photo']
        place = request.POST['place']
        district = request.POST['district']
        state = request.POST['state']
        pin = request.POST['pin']
        username = request.POST['username']
        password = request.POST['password']


        # Check if username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('member_register')

        # Create user securely
        user = User.objects.create_user(username=username, password=password)
        user.save()

        # Add user to 'member' group
        try:
            group = Group.objects.get(name='member')
        except Group.DoesNotExist:
            group = Group.objects.create(name='member')
        user.groups.add(group)

        # Create member profile (assuming field is named 'user')
        Member.objects.create(
            USER_ID=user,
            name=name,
            gender=gender,
            dob=dob,
            email=email,
            phone=phone,
            photo=photo,
            place=place,
            district=district,
            state=state,
            pin=pin,
        )

        messages.success(request, 'Registration Completed!')
        return redirect('login')

    return render(request, 'member_register.html')

@csrf_exempt
@never_cache
def login(request):
    if request.method == "POST":
        uname = request.POST['username']
        password = request.POST['password']
        a = User.objects.filter(username=uname).first()
        if a:
            if uname==a.username:

                user = authenticate(request, username=uname, password=password)
                print("USER : ", user)

                if user is not None:
                    auth_login(request, user)
                    request.session['user_id'] = user.id  # Auth user ID

                    if user.groups.filter(name='admin').exists():
                        return redirect('adminhome')
                        
                    elif user.groups.filter(name='member').exists():

                        member = Member.objects.get(USER_ID=user)
                        request.session['member'] = member.id
                        return redirect('member')
                        
                    elif user.groups.filter(name='agent').exists():

                        agent = Waste_collection_agent.objects.get(USER_ID=user)
                        request.session['agent'] = agent.id
                        return redirect('agent')
       
                else:
                    messages.error(request, 'Username or password incorrect')
            else:
                    messages.error(request, 'Invalid username')
                    return redirect('login')
            
        else:
            messages.error(request, 'No such user exist in this platform')
            return redirect('login')
    return render(request, 'login.html')

@login_required
def view_complaints(request):
    complaint=Complaint.objects.all().order_by('-id')
    return render(request,"adminmanagecomplaint.html",{"complaints": complaint})

@login_required
def adminreply(request, id):
    complaint = get_object_or_404(Complaint, id=id)
  
    if request.method == "POST":
        r = request.POST.get('reply')
        print(r)
        if r:  
            complaint.reply = r
            complaint.status = "Replied"
            complaint.save()
            messages.success(request,"Replied successfully!")
            return redirect("adminmanagecomplaint")
        else:
            messages.error(request, "Reply cannot be empty.")
    
    return render(request, "adminreply.html", {"complaint": complaint})

@login_required
def feedback(request):

    feedback=Feedback.objects.all().order_by('-id')
    return render(request,"feedback.html",{"feedback":feedback})

@login_required
def view_trash(request):
    images=Request.objects.all().order_by('-id')
    return render(request,"viewtrash.html",{"images":images})

@login_required
def agent_edit(request):
    return render(request,"agentedit.html")

@login_required
def agent(request):
    return render(request,"agent.html")


@login_required
def agent_profile(request):
    agent=request.session.get('agent')
    profile=Waste_collection_agent.objects.get(id=agent)
    return render(request,"agentprofile.html",{"profile":profile})






@login_required
def member(request):
    name=Member.objects.get(id=request.session['member'])
    return render(request,"member.html",{"name":name})


@login_required
def view_memberprofile(request):
    member=request.session.get('member')
    print(member)
    profile=Member.objects.get(id=member)
    
    return render(request,"view_memberprofile.html",{"profile":profile})


@login_required
def memberviewagents(request):
    agents=Waste_collection_agent.objects.all
    return render(request,"view_agents.html",{'agents':agents})


@login_required
def member_complaint(request):
    member_id = request.session.get('member')
    if not member_id:
        messages.error(request, "You must be logged in to submit a complaint.")
        return redirect('login')  

    member = Member.objects.get(id=member_id)

    if request.method == 'POST':
        complaint_txt = request.POST.get("complaint")

        Complaint.objects.create(
            USER_ID=member,
            Complaint=complaint_txt,
            reply="",  
            date=date.today(),
            status="Pending",
        )
        messages.success(request, "Complaint sent successfully!")
        return redirect('member_complaint')
    complaints = Complaint.objects.filter(USER_ID=member)
    return render(request, "member_complaint.html", {"a": complaints})


@login_required
def member_feedback(request):
        member_id=request.session.get('member')
        if not member_id:
            messages.error(request, "Please login first")
            return redirect('login')
        
        m=Member.objects.get(id=member_id) 
        if request.method == "POST":

            review_txt=request.POST.get("review")
            rating=request.POST.get("rating")

            Feedback.objects.create(
                MEMBER=m,
                review=review_txt,
                rating=rating,
                date=date.today()
            )
            messages.success(request,"Feedback submitted successfully!")
            return redirect('member_feedback')


        return render(request,"member_feedback.html")


@login_required
def image_upload(request, id):
    agents = Waste_collection_agent.objects.all()  
    agent = Waste_collection_agent.objects.get(id=id)  
    if request.method == 'POST':
        member = request.session.get('member')
        # print("///////////////////////////////////////////////////")
        # print(member)
        # print("///////////////////////////////////////////////////")
        m=Member.objects.get(id=member)
       

        images = request.FILES.get('image')
        desc = request.POST.get('description')

        Request.objects.create(
            MEMBER=m,
            AGENT=agent,
            description=desc,
            file=images,
        )
        messages.success(request, 'Image uploaded successfully!')
        return redirect('memberviewagents')

    return render(request, "image_upload.html", {"agents": agents, "agent": agent})


@login_required
def view_agents(request):
    agents=Waste_collection_agent.objects.all
    return render(request,"viewagents.html",{'agents':agents})

@login_required
def delete_agents(request, id):
    a=Waste_collection_agent.objects.get(id=id)
    a.delete()
    messages.success(request, 'Deleted successfully!')
    return redirect("view_agents")


from django.shortcuts import render, redirect, get_object_or_404


@login_required
def editagent(request, id):
    a = get_object_or_404(Waste_collection_agent, id=id)
    
    if request.method == 'POST':
        a.name = request.POST.get('Name')
        a.gender = request.POST.get('gender')
        a.dob = request.POST.get('dob')
        a.email = request.POST.get('Email')
        a.phone = request.POST.get('phone')
        
        if 'photo' in request.FILES:
            a.photo = request.FILES['photo']
        
        a.place = request.POST.get('Place')
        a.district = request.POST.get('District')
        a.state = request.POST.get('State')
        a.pin = request.POST.get('Pin')
        
        a.save()
        messages.success(request, 'Edited successfully!')
        return redirect("view_agents")
    
    return render(request, "agentedit.html", {'b': a})


# @login_required
# def member_trash_detection(request):
#     return render(request,"member_trash_detection.html")
#
#
# @login_required
# def member_view_uploaded_requests(request):
#     member_id = request.session.get('member')
#
#     requests = Request.objects.filter(MEMBER_id=member_id)
#
#     return render(request,"memberviewrequests.html",{"requests": requests})

# @login_required
# def accept_request(request,id):
#     req=get_object_or_404(Request,id=id)
#
#     # Update the status to Accepted
#     req.status = "Accepted"
#
#     # Save the change in the database
#     req.save()
#
#     # Redirect back to the Agent view page (change 'view_requests' to your url name)
#     return redirect('viewmember')
#
# @login_required
# def reject_request(request,id):
#     req=get_object_or_404(Request,id=id)
#     req.status = "Rejected"
#     req.save()
#     return redirect('viewmember')
#
#
# @login_required
# def collection_status(request,id):
#     req=get_object_or_404(Request,id=id)
#     req.collected_status="Collected"
#     req.save()
#     return redirect('viewmember')

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render


@login_required
def member_profile_edit(request, id):
    a = get_object_or_404(Member, id=id)

    if request.method == 'POST':
        name = request.POST.get('Name')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        email = request.POST.get('Email')
        phone = request.POST.get('phone')
        place = request.POST.get('Place')
        district = request.POST.get('District')
        state = request.POST.get('State')
        pin = request.POST.get('Pin')

        # 🔴 VALIDATION
        if not all([name, gender, dob, email, phone, place, district, state, pin]):
            messages.error(request, "All fields are required. Please fill in all details.")
            return render(request, 'memberedit.html', {'a': a})

        # ✅ SAVE ONLY IF VALID
        a.name = name
        a.gender = gender
        a.dob = dob
        a.email = email
        a.phone = phone
        a.place = place
        a.district = district
        a.state = state
        a.pin = pin

        if 'photo' in request.FILES:
            a.photo = request.FILES['photo']

        a.save()
        messages.success(request, "Edited successfully!")
        return redirect("view_memberprofile")

    return render(request, 'memberedit.html', {'a': a})

from django.contrib.auth import logout

def user_logout(request):
  
    logout(request)

    request.session.flush()

    messages.success(request, "Logged out successfully!")
    return redirect('login')






# ============================================================


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from .models import Member, Waste_collection_agent, Request, Trash
from .prediction import run_detection
import os


@login_required
def member_trash_detection(request):
    member_id = request.session.get('member')
    member = get_object_or_404(Member, id=member_id)

    if request.method == 'POST':
        image = request.FILES.get('image')

        if not image:
            messages.error(request, "Please upload an image.")
            return redirect('member_trash_detection')

        # ---------- TEMP SAVE IMAGE ----------
        temp_path = os.path.join(settings.MEDIA_ROOT, 'temp', image.name)
        os.makedirs(os.path.dirname(temp_path), exist_ok=True)

        with open(temp_path, 'wb+') as destination:
            for chunk in image.chunks():
                destination.write(chunk)

        # ---------- RUN DETECTION ----------
        output_dir = os.path.join(settings.MEDIA_ROOT, 'detected_results')

        detected, result_label, out_filename = run_detection(temp_path, output_dir)

        # ---------- IF DETECTED → SAVE ----------
        if detected:
            trash = Trash.objects.create(
                MEMBER=member,
                file=image,
                result=result_label
            )

            messages.success(request, f"Waste detected: {result_label}")
            return redirect('member_view_uploaded_requests')

        # ---------- IF NOT DETECTED ----------
        else:
            messages.error(request, "No underwater waste detected. Try another image.")
            return redirect('member_trash_detection')

    return render(request, "member_trash_detection.html")


@login_required
def member_view_uploaded_requests(request):
    member_id = request.session.get('member')
    trashes = Trash.objects.filter(MEMBER_id=member_id).order_by('-id')
    requests = Request.objects.filter(MEMBER_id=member_id).order_by('-id')
    agents = Waste_collection_agent.objects.all()

    # Set of trash file URLs that already have a request
    sent_files = set(Request.objects.filter(MEMBER_id=member_id).values_list('file', flat=True))

    return render(request, "memberviewrequests.html", {
        "trashes": trashes,
        "requests": requests,
        "agents": agents,
        "sent_files": sent_files,
    })

@login_required
def member_send_request(request, trash_id):
    member_id = request.session.get('member')
    member = get_object_or_404(Member, id=member_id)
    trash = get_object_or_404(Trash, id=trash_id, MEMBER=member)

    if request.method == 'POST':
        agent_id = request.POST.get('agent')
        agent = get_object_or_404(Waste_collection_agent, id=agent_id)

        if Request.objects.filter(MEMBER=member, file=trash.file).exists():
            messages.error(request, "Request already sent for this waste.")
            return redirect('member_view_uploaded_requests')

        Request.objects.create(
            MEMBER=member,
            AGENT=agent,
            description=trash.result,
            file=trash.file,
            status='pending',
            collected_status='pending',
        )

        messages.success(request, f"Request sent to {agent.name} successfully.")

    return redirect('member_view_uploaded_requests')





# ======




@login_required
def view_member(request):
    agent_id = request.session.get('agent')

    if not agent_id:
        return redirect("login")

    members = Member.objects.all().order_by('-id')

    return render(request, "viewmember.html", {"members": members})



@login_required
def agent_viewtrash(request):
    agent_id = request.session.get('agent')
    agent = get_object_or_404(Waste_collection_agent, id=agent_id)
    requests = Request.objects.filter(AGENT=agent).order_by('-id')
    return render(request, "agentviewtrash.html", {"requests": requests})


@login_required
def agent_detect(request, request_id):
    agent_id = request.session.get('agent')
    agent = get_object_or_404(Waste_collection_agent, id=agent_id)
    req = get_object_or_404(Request, id=request_id, AGENT=agent)

    if req.file:
        image_path = req.file.path
        output_dir = os.path.join(settings.MEDIA_ROOT, 'detected_results')
        detected, result_label, out_filename = run_detection(image_path, output_dir)
        req.description = result_label
        req.save()
        if detected:
            messages.success(request, f"Detection complete: {result_label}")
        else:
            messages.info(request, "No waste found in image.")
    else:
        messages.error(request, "No image attached.")

    return redirect('agent_viewtrash')


@login_required
def agent_accept_request(request, request_id):
    agent_id = request.session.get('agent')
    agent = get_object_or_404(Waste_collection_agent, id=agent_id)
    req = get_object_or_404(Request, id=request_id, AGENT=agent)
    req.status = 'accepted'
    req.save()
    messages.success(request, "Request accepted.")
    return redirect('agent_viewtrash')


@login_required
def agent_reject_request(request, request_id):
    agent_id = request.session.get('agent')
    agent = get_object_or_404(Waste_collection_agent, id=agent_id)
    req = get_object_or_404(Request, id=request_id, AGENT=agent)
    req.status = 'rejected'
    req.save()
    messages.warning(request, "Request rejected.")
    return redirect('agent_viewtrash')


@login_required
def agent_mark_collected(request, request_id):
    agent_id = request.session.get('agent')
    agent = get_object_or_404(Waste_collection_agent, id=agent_id)
    req = get_object_or_404(Request, id=request_id, AGENT=agent)
    req.collected_status = 'collected'
    req.save()
    messages.success(request, "Marked as collected.")
    return redirect('agent_viewtrash')