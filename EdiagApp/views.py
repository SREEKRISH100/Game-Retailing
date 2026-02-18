from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib import messages
from django.db.models import Q
from datetime import date, datetime, timedelta

# Create your views here.

def Index(request):
    today = date.today()
    pendings = Productbookings.objects.filter(Q(status = 'Requested') & Q(fromdate__lt = today))
    for p in pendings:
        p.delete()
    return render(request,'index.html')

def login(request):
    if request.POST:
        usname = request.POST["username"]
        pasw = request.POST["password"]
        check_cust_user = authenticate(username=usname,password = pasw)
        if check_cust_user is not None:
                if check_cust_user.is_superuser == True:
                    messages.info(request,"Login successfull")
                    return redirect("/adm_home")
                elif check_cust_user.last_name == "rental":
                    chef = LabReg.objects.get(email = usname)
                    request.session['uid'] = chef.id
                    messages.info(request,"Login successfull")
                    return redirect("/rent_home")
                elif check_cust_user.last_name == "customer":
                    du = UserReg.objects.get(email = usname)
                    request.session['uid'] = du.id
                    messages.info(request,"Login successfull")
                    return redirect("/user_home")
                elif check_cust_user.last_name == "delivery":
                    du = DeliveryReg.objects.get(email = usname)
                    request.session['uid'] = du.id
                    messages.info(request,"Login successfull")
                    return redirect("/delivery_home")
        elif User.objects.filter(username = usname):
            cust = User.objects.get(username = usname)
            if cust.is_active == 0:
                messages.info(request,"User not approved")
            else:
                messages.info(request,"Password not matching")
        else:
            messages.info(request,"User dosent exist")
    return render(request,'login.html')

def cust_reg(request):
    if request.POST:
        first_name = request.POST["fname"]
        last_name = request.POST["lname"]
        contact =  request.POST["phone"]
        email = request.POST["email"]
        password = request.POST["password"]
        address = request.POST["address"]
        if UserReg.objects.filter(Q(user__username = email) | Q(contact = contact)).exists():
            messages.info(request,"Email or phone no is taken")
        else:
            dataToUser = User.objects.create_user(first_name = first_name,
                                            last_name = "customer",
                                            username = email,
                                            email = email,
                                            password = password,
                                            is_active = 1)
            dataToUser.save()
            dataToReg = UserReg.objects.create(first_name = first_name,
                                                last_name = last_name,
                                                contact = contact,
                                                email = email,
                                                address = address,
                                                user = dataToUser)
            dataToReg.save()
            messages.info(request,"Customer registration was succesfull.")
            return redirect("/login")
    return render(request,'cust_reg.html')

def rent_reg(request):
    if request.POST:
        first_name = request.POST["fname"]
        last_name = request.POST["lname"]
        contact =  request.POST["phone"]
        email = request.POST["email"]
        password = request.POST["password"]
        address = request.POST["address"]
        proof = request.FILES["proof"]
        if LabReg.objects.filter(Q(user__username = email) | Q(contact = contact)).exists():
            messages.info(request,"Email or phone no is taken")
        else:
            dataToUser = User.objects.create_user(first_name = first_name,
                                                  last_name = "rental",
                                            username = email,
                                            email = email,
                                            password = password,
                                            is_active = 0)
            dataToUser.save()
            dataToReg = LabReg.objects.create(name = first_name,
                                              last_name = last_name,
                                                contact = contact,
                                                email = email,
                                                address = address,
                                                proof = proof,
                                                user = dataToUser)
            dataToReg.save()
            messages.info(request,"Console renter registered")
            return redirect("/login")
    return render(request,'rent_reg.html')

def deliv_reg(request):
    if request.POST:
        first_name = request.POST["fname"]
        last_name = request.POST["lname"]
        contact =  request.POST["phone"]
        email = request.POST["email"]
        password = request.POST["password"]
        address = request.POST["address"]
        proof = request.FILES["proof"]
        if LabReg.objects.filter(Q(user__username = email) | Q(contact = contact)).exists():
            messages.info(request,"Email or phone no is taken")
        else:
            dataToUser = User.objects.create_user(first_name = first_name,
                                                  last_name = "delivery",
                                            username = email,
                                            email = email,
                                            password = password,
                                            is_active = 0)
            dataToUser.save()
            dataToReg = DeliveryReg.objects.create(first_name = first_name,
                                              last_name = last_name,
                                                contact = contact,
                                                email = email,
                                                address = address,
                                                proof = proof,
                                                user = dataToUser)
            dataToReg.save()
            messages.info(request,"Delivery boy registered")
            return redirect("/login")
    return render(request,'deliv_reg.html')

def adm_home(request):
    return render(request,'adm_home.html')

def rent_home(request):
    id = request.session["uid"]
    user = LabReg.objects.get(id = id)
    return render(request,'rent_home.html',{"user":user})

def user_home(request):
    id = request.session["uid"]
    user = UserReg.objects.get(id = id)
    return render(request,'user_home.html',{"user":user})

def delivery_home(request):
    id = request.session["uid"]
    user = DeliveryReg.objects.get(id = id)
    return render(request,'delivery_home.html',{"user":user})

def adm_users(request):
    allusers = UserReg.objects.all()
    return render(request,'adm_users.html',{"data":allusers})

def adm_renters(request):
    allusers = LabReg.objects.all()
    return render(request,'adm_renters.html',{"data":allusers})

def adm_deliv(request):
    allusers = DeliveryReg.objects.all()
    return render(request,'adm_deliv.html',{"data":allusers})

def adm_app_user(request):
    id = request.GET.get("id")
    user = UserReg.objects.get(id = id)
    user.user.is_active = 1
    user.user.save()
    return redirect("/adm_users")

def adm_rej_user(request):
    id = request.GET.get("id")
    user = UserReg.objects.get(id = id)
    user.user.is_active = 0
    user.user.save()
    return redirect("/adm_users")

def adm_app_renter(request):
    id = request.GET.get("id")
    user = LabReg.objects.get(id = id)
    user.user.is_active = 1
    user.user.save()
    return redirect("/adm_renters")

def adm_rej_renter(request):
    id = request.GET.get("id")
    user = LabReg.objects.get(id = id)
    user.user.is_active = 0
    user.user.save()
    return redirect("/adm_renters")

def adm_app_deliv(request):
    id = request.GET.get("id")
    user = DeliveryReg.objects.get(id = id)
    user.user.is_active = 1
    user.user.save()
    return redirect("/adm_deliv")

def adm_rej_deliv(request):
    id = request.GET.get("id")
    user = DeliveryReg.objects.get(id = id)
    user.user.is_active = 0
    user.user.save()
    return redirect("/adm_deliv")

def rent_appr_req(request):
    id = request.GET.get("id")
    data = Productbookings.objects.get(id = id)
    data.status = "Approved"
    data.save()
    stats = Pbstatus.objects.get(prodbookin__id = id)
    stats.status = 1
    stats.save()
    messages.info(request,"Approved")
    return redirect(f"/rent_vw_more?id={id}")

def user_profile(request):
    id = request.session["uid"]
    user = UserReg.objects.get(id = id)
    if request.POST:
        first_name = request.POST["fname"]
        last_name = request.POST["lname"]
        contact =  request.POST["phone"]
        # email = request.POST["email"]
        address = request.POST["address"]
        user.first_name = first_name
        user.last_name = last_name
        user.contact = contact
        # user.email = email
        user.address = address
        user.save()
        messages.info(request,"Profile updated succesfully")
        return redirect("/user_profile")


    return render(request,'user_profile.html',{"data":user})

def rent_profile(request):
    id = request.session["uid"]
    user = LabReg.objects.get(id = id)
    if request.POST:
        first_name = request.POST["fname"]
        last_name = request.POST["lname"]
        contact =  request.POST["phone"]
        # email = request.POST["email"]
        address = request.POST["address"]
        user.name = first_name
        user.last_name = last_name
        user.contact = contact
        # user.email = email
        user.address = address
        user.save()
        messages.info(request,"Profile updated succesfully")
        return redirect("/rent_profile")


    return render(request,'rent_profile.html',{"data":user})

def deliv_profile(request):
    id = request.session["uid"]
    user = DeliveryReg.objects.get(id = id)
    if request.POST:
        first_name = request.POST["fname"]
        last_name = request.POST["lname"]
        contact =  request.POST["phone"]
        # email = request.POST["email"]
        address = request.POST["address"]
        user.first_name = first_name
        user.last_name = last_name
        user.contact = contact
        # user.email = email
        user.address = address
        user.save()
        messages.info(request,"Profile updated succesfully")
        return redirect("/deliv_profile")
    return render(request,'deliv_profile.html',{"data":user})

def deliv_vw_alloc(request):
    today = date.today()
    id = request.session["uid"]
    to_cust = Productbookings.objects.filter(Q(deliv__id = id) & Q(fromdate = today))
    from_cust = Productbookings.objects.filter(Q(deliv__id = id) & Q(todate = today))
    return render(request,'deliv_vw_alloc.html',{"to_cust":to_cust,"from_cust":from_cust})

def rent_add_prod(request):
    id = request.session["uid"]
    lab = LabReg.objects.get(id = id)
    if request.POST:
        Name = request.POST["Name"]
        description = request.POST["description"]
        ram = request.POST["ram"]
        storage = request.POST["storage"]
        proccesor = request.POST["proccesor"]
        gpu = request.POST["gpu"]
        priceperday =  request.POST["priceperday"]
        image = request.FILES["image"]
        if Products.objects.filter(Q(lab__id = id) & Q(Name = Name)).exists():
            messages.info(request,"Product already exists")
        else:
            dataToReg = Products.objects.create(lab = lab,
                                              Name = Name,
                                                description = description,
                                                ram = ram,
                                                storage = storage,
                                                proccesor = proccesor,
                                                gpu = gpu,
                                                priceperday = priceperday,
                                                image = image)
            dataToReg.save()
            messages.info(request,"Console added")
            return redirect("/rent_vw_prod")
    return render(request,'rent_add_prod.html')

def rent_update_prod(request):
    pid = request.GET.get("id")
    prod = Products.objects.get(id = pid)
    if request.POST:
        Name = request.POST["Name"]
        description = request.POST["description"]
        ram = request.POST["ram"]
        storage = request.POST["storage"]
        proccesor = request.POST["proccesor"]
        gpu = request.POST["gpu"]
        priceperday =  request.POST["priceperday"]
        prod.Name = Name
        prod.description = description
        prod.ram = ram
        prod.storage = storage
        prod.proccesor = proccesor
        prod.gpu = gpu
        prod.priceperday = priceperday
        prod.save()
        messages.info(request,"Product updated")
        return redirect("/rent_vw_prod")
    return render(request,'rent_update_prod.html',{"data":prod})

def rent_del_prod(request):
    pid = request.GET.get("id")
    prod = Products.objects.get(id = pid)
    prod.delete()
    messages.info(request,"Product removed")
    return redirect("/rent_vw_prod")

def deliv_mark_deliv_to_cust(request):
    pid = request.GET.get("id")
    prod = Productbookings.objects.get(id = pid)
    stats = Pbstatus.objects.get(prodbookin__id = pid)
    stats.status = 4
    stats.save()
    prod.status = "Delivered to customer"
    prod.save()
    messages.info(request,"Marked")
    return redirect("/deliv_vw_alloc")

def deliv_mark_deliv_to_rent(request):
    pid = request.GET.get("id")
    prod = Productbookings.objects.get(id = pid)
    stats = Pbstatus.objects.get(prodbookin__id = pid)
    stats.status = 5
    stats.save()
    prod.status = "Delivered to renter"
    prod.save()
    messages.info(request,"Marked")
    return redirect("/deliv_vw_alloc")

def rent_vw_prod(request):
    id = request.session["uid"]
    prod = Products.objects.filter(lab__id = id)
    if request.POST:
        term = request.POST["term"]
        prod = Products.objects.filter(Q(lab__id = id) & Q(Name__contains = term) | Q(description__contains = term))
    return render(request,'rent_vw_prod.html',{"data":prod})

def rent_vw_deliv(request):
    # bokkin id recieving in front end
    deliveryboys = DeliveryReg.objects.filter(user__is_active = 1)
    return render(request,'rent_vw_deliv.html',{"data":deliveryboys})

def rent_assign_delivery(request):
    did = request.GET.get("did")
    deliveryboys = DeliveryReg.objects.get(id = did)
    bid = request.GET.get("bid")
    bookin = Productbookings.objects.get(id = bid)
    stats = Pbstatus.objects.get(prodbookin__id = bid)
    stats.status = 3
    stats.save()
    bookin.deliv = deliveryboys
    bookin.status = "Assigned"
    bookin.save()
    messages.info(request,"Assigned succesfully")
    return redirect("/rent_vw_reqs")

def user_vw_prods(request):
    prod = Products.objects.all()
    if request.POST:
        term = request.POST["term"]
        prod = Products.objects.filter(Q(Name__contains = term) | Q(description__contains = term) | Q(lab__address__contains = term))
    return render(request,'user_vw_prods.html',{"data":prod})

def user_vw_reqs(request):
    today = date.today()
    tommorow = today + timedelta(days = 1)
    id = request.session["uid"]
    user = Productbookings.objects.filter(user__id = id)
    return render(request,'user_vw_reqs.html',{"data":user,"today":today,"tommorow":tommorow})

def user_vw_noti(request):
    today = date.today()
    tommorow = today + timedelta(days = 1)
    id = request.session["uid"]
    today = Productbookings.objects.filter(Q(user__id = id) & Q(todate = today))
    tommorow = Productbookings.objects.filter(Q(user__id = id) & Q(todate = tommorow))
    return render(request,'user_vw_noti.html',{"tommorow":tommorow,"today":today})

def user_pay(request):
    pid = request.GET.get("id")
    bookin = Productbookings.objects.get(id = pid)
    stats = Pbstatus.objects.get(prodbookin__id = pid)
    if request.POST:
        topay = Payment.objects.create(bookin = bookin)
        topay.save()
        bookin.status = "Paid"
        bookin.save()
        stats.status = 2
        stats.save()
        messages.info(request,"Payment successfull")
        return redirect("/user_vw_reqs")
    return render(request,'user_pay.html',{"data":bookin})

def user_add_feed(request):
    pid = request.GET.get("id")
    bookin = Productbookings.objects.get(id = pid)
    stats = Pbstatus.objects.get(prodbookin__id = pid)
    if request.POST:
        message = request.POST["feed"]
        topay = Feedback.objects.create(bookin = bookin,message = message)
        topay.save()
        bookin.status = "Feedback added"
        bookin.save()
        stats.status = 6
        stats.save()
        messages.info(request,"Feedback added successfull, Thankyou")
        return redirect("/user_vw_reqs")
    return render(request,'user_add_feed.html',{"data":bookin})

def rent_vw_feed(request):
    pid = request.GET.get("id")
    bookin = Feedback.objects.get(bookin__id = pid)
    return render(request,'rent_vw_feed.html',{"data":bookin})

def admin_vw_feed(request):
    pid = request.GET.get("id")
    bookin = Feedback.objects.get(bookin__id = pid)
    return render(request,'admin_vw_feed.html',{"data":bookin})

def adm_vw_orders(request):
    bookin = Productbookings.objects.all()
    return render(request,'adm_vw_orders.html',{"data":bookin})

def adm_vw_more(request):
    pid = request.GET.get("id")
    bookin = Productbookings.objects.get(id = pid)
    stats = Pbstatus.objects.get(prodbookin__id = pid)
    return render(request,'adm_vw_more.html',{"data":bookin,"stats":stats})

def adm_vw_progress(request):
    pid = request.GET.get("id")
    bookin = Productbookings.objects.get(id = pid)
    stats = Pbstatus.objects.get(prodbookin__id = pid)
    return render(request,'adm_vw_progress.html',{"data":bookin,"stats":stats})

def rent_vw_reqs(request):
    id = request.session["uid"]
    reqs = Productbookings.objects.filter(prod__lab__id = id)
    return render(request,'rent_vw_reqs.html',{"data":reqs})

def rent_vw_more(request):
    pid = request.GET.get("id")
    reqs = Productbookings.objects.get(id = pid)
    stats = Pbstatus.objects.get(prodbookin__id = pid)
    return render(request,'rent_vw_more.html',{"data":reqs,"stats":stats})

def user_vw_more(request):
    pid = request.GET.get("id")
    reqs = Productbookings.objects.get(id = pid)
    stats = Pbstatus.objects.get(prodbookin__id = pid)
    return render(request,'user_vw_more.html',{"data":reqs,"stats":stats})

def user_req_prod(request):
    id = request.session["uid"]
    user = UserReg.objects.get(id = id)
    pid = request.GET.get("id")
    prod = Products.objects.get(id = pid)
    if request.POST:
        fromdate = request.POST["fromdate"]
        todate = request.POST["todate"]
        date1 = datetime.strptime(fromdate, '%Y-%m-%d')
        date2 = datetime.strptime(todate, '%Y-%m-%d')
        delta = date2 - date1
        totalamt = (delta.days+1)*prod.priceperday
        dataToReg = Productbookings.objects.create(prod = prod,
                                            user = user,
                                            fromdate = fromdate,
                                            todate = todate,
                                            totalamt = totalamt,
                                            status = "Requested")
        dataToReg.save()
        dataTostatustab = Pbstatus.objects.create(prodbookin = dataToReg,
                                                  status = 0)
        dataTostatustab.save()
        messages.info(request,"Requested")
        return redirect("/user_vw_reqs")
    return render(request,'user_req_prod.html')






# -----------------------------------------------------------------------------











def lab_home(request):
    return render(request,'lab_home.html')

def lab_tests(request):
    userid = request.session["uid"]
    lab = LabReg.objects.get(id = userid)
    data = Tests.objects.filter(lab__id = userid)
    if request.POST:
        test = request.POST["test"]
        description = request.POST["description"]
        price = request.POST["price"]
        if Tests.objects.filter(Q(lab__id = userid) & Q(test = test)).exists():
            messages.info(request,"This test alredy eexists")
        else:
            toTest = Tests.objects.create(lab = lab,
                                        test = test,
                                        description = description,
                                        price = price)
            toTest.save()
    return render(request,'lab_tests.html',{"data":data})

def labDelTest(request):
    id = request.GET.get("id")
    Task = Tests.objects.get(id = id)
    Task.delete()
    return redirect("/lab_tests")

def lab_slots(request):
    userid = request.session["uid"]
    lab = LabReg.objects.get(id = userid)
    if request.POST:
        date = request.POST["date"]
        time = request.POST["time"]
        if Slots.objects.filter(Q(lab__id = userid) & Q(date = date) & Q(time = time)).exists():
            messages.info(request,"This slot alredy eexists")
        else:
            toTest = Slots.objects.create(lab = lab,
                                        date = date,
                                        time = time)
            toTest.save()
    data = Slots.objects.filter(lab__id=userid)
    return render(request,'lab_slots.html',{"data":data})

