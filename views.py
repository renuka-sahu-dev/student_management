from django.shortcuts import redirect, render
from django.contrib import messages
from .models import data, Attendance
from .models import Course,Marks

def home(request):
    return render(request,"home.html")

def signin(request):
    return render(request, "login.html")

def signup(request):
    return render(request, "signup.html")


    
def signup_data(request):
    if request.method=="POST":
        Uname = request.POST.get("role")
        Fullname = request.POST.get("fullname")
        Email= request.POST.get("email")
        Username = request.POST.get("username")
        Password = request.POST.get("password")
        Confirmpassword = request.POST.get("confirm_password")
        department = request.POST.get("department")
        t = data(Uname=Uname,Fullname=Fullname,Email=Email,Username=Username,Password=Password,Confirmpassword=Confirmpassword , department=department)
        t.save()
        messages.success(request,"register successfull")
        return redirect('signup')
    
def admin_dashboard(request):
    admin_name=request.session.get('teacher_name')
    return render(request,"admin_dashboard.html" , { 
        'teacher_name':admin_name
    })    
    
def view_dashboard(request):
    student_name=request.session.get('student_name')
    student_id=request.session.get('student_id')
    return render(request,"dashboard.html", {
    'student_name':student_name,
    'student_id':student_id })  
    
def view_profile(request,id):
    student=data.objects.get(id=id)
    return render(request,"viewprofile.html",{
        'student':student
    })
   
def view_attendance(request):
    student_id = request.session.get("student_id")
    attendance=Attendance.objects.filter(student_id=student_id)
    total_present = attendance.filter(status="Present").count()
    total_absent = attendance.filter(status="Absent").count()
    total_days = attendance.count()


    return render(request,"view_attendance.html",{
        "attendance":attendance,
        "total_present":total_present,
        "total_absent": total_absent,
        "total_days":total_days,
    })

def view_marks(request):
    student_id = request.session.get("student_id")
    marks = Marks.objects.filter(student_id=student_id)

    return render(request, "view_marks.html", {
        "marks": marks
    })

def update_profile(request, id):
    student_id = request.session.get('student_id')

    if not student_id:
        return redirect('signin')

    student = data.objects.get(id=student_id)

    if request.method == "POST":

        student.Fullname = request.POST.get('fullname')
        student.Email = request.POST.get('email')
        student.Username = request.POST.get('username')
        student.mobile = request.POST.get('mobile')
        student.address = request.POST.get('address')

        # Department ke hisaab se Class automatic set hogi
        if student.department.lower() == "computer science":
            student.student_class = "MSc"

        elif student.department.lower() == "commerce":
            student.student_class = "MCom"

        elif student.department.lower() == "arts":
            student.student_class = "MA"

        elif student.department.lower() == "business administration":
            student.student_class = "MBA"

        student.save()

        messages.success(request, "Profile Updated Successfully")

        return redirect('viewprofile', id=student.id)

    return render(request, "update.html", {
        'student': student
    })

def view_student(request):
    student=None
    if request.method=="POST":
        search=request.POST.get("search")
        print("search=",search)
        
        try:
            student=data.objects.get(Username=search)
            
        except data.DoesNotExist:
           
            student=None
   
    return render(request,"view_student.html",{
        "student":student,
        "searched":request.method=="POST"
    })

def manage_course(request):
    if request.method=="POST":
        Course.objects.create(
            course_id=request.POST.get("course_id"),
            course_name=request.POST.get("course_name"),
            duration=request.POST.get("duration"),
            fees=request.POST.get("fees"),
            description=request.POST.get("description"),
            status=request.POST.get("status"),
        )
        messages.success(request,"course added successfully")
    courses=Course.objects.all()

    return render(request,"course.html",{
        "courses":courses
    })

def generate_report(request):
    report=[]
    report_type=""
    if request.method=="POST":
        report_type=request.POST.get("report_type")
        if report_type=="student":
            report=data.objects.filter(Uname="student")
        elif report_type=="attendance":
            report=data.objects.filter(Uname="student")
        elif report_type=="marks":
            report=data.objects.filter(Uname="student")
    return render(request,"generate_report.html",{
        "report":report,
        "report_type":report_type
    })

def generate_attendance(request):
    students=data.objects.filter(Uname="student")
    if request.method=="POST":
        date=request.POST.get("date")
        class_name=request.POST.get("class_name")
        section=request.POST.get("section")
        subject=request.POST.get("subject")
        for student in students:
            status = request.POST.get(f"attendance_{student.id}")
            Attendance.objects.create(
                student=student,
                date=date,
                class_name=class_name,
                section=section,
                subject=subject,
                status=status
            )
        messages.success(request,"Attendance saved successfully") 

    return render(request,"attendance.html",{
        "students":students
    })


def login_submit(request):
    if request.method == "POST":
        email = request.POST.get("username")
        password = request.POST.get("password")

        print("Entered Email:", email)
        print("Entered Password:", password)

        try:
            user = data.objects.get(
                Email=email,
                Password=password
            )
            print("Login Success:", user.Email)

            request.session['teacher_name'] = user.Fullname

            if user.Uname == "teacher":
                return redirect('admin_dashboard')
            elif user.Uname == "student":
                request.session['student_name'] = user.Fullname
                request.session['student_id'] = user.id
                return redirect('view_dashboard')

        except data.DoesNotExist:
            print("No matching user found in database")
            return render(request, "login.html", {"error": "Invalid username or password"})
        
def logout_user(request):
    request.session.flush()
    return redirect('signin')

def student_attendance(request,id):
    student=data.objects.get(id=id)
    return render(request,"attendance.html",{
        "student":student
    })

def add_marks(request):

    students = []

    if request.method == "POST":

        department = request.POST.get("department")

        students = data.objects.filter(
            Uname="student",
            department=department
        )

    return render(request, "add_marks.html", {
        "students": students
    })

def generate_marks(request, id):

    student = data.objects.get(id=id)

    # Department ke hisaab se class
    if student.department.lower() == "computer science":
                     student_class = "MSc"

    elif student.department.lower() == "commerce":
                    student_class = "MCom"

    elif student.department.lower() == "arts":
                       student_class = "MA"

    elif student.department.lower() == "business administration":
                           student_class = "MBA"

    else:
        student_class = "Unknown"

    if request.method == "POST":

        obtained = int(request.POST.get("obtained_marks"))
        total = 500

        percentage = (obtained / total) * 100

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        Marks.objects.create(
            student=student,
            student_name=student.Fullname,
            student_class=student_class,
            exam_type=request.POST.get("exam_type"),
            subject=request.POST.get("subject"),
            total_marks=500,
            obtained_marks=obtained,
            grade=grade
        )

        messages.success(request, "Marks Saved Successfully")
        return redirect("add_marks")

    return render(request, "generate_marks.html", {
        "student": student,
        "student_class": student_class
    })

