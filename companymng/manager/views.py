from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.views import View
from .forms import EmployeeForm,StudentMForm,Taskform
from .models import EmployeeModel,Students,Tasks
from django.contrib import messages


# Create your views here.


class ManagerHomeView(View):
    def get(self,request):
        return render(request,"manager_home.html")
    

class AddEmpView(View):
    def get(self,request):
        form=EmployeeForm()
        return render(request,"addemp.html",{"empform":form})
    def post(self,request):
        form_data=EmployeeForm(data=request.POST)
        if form_data.is_valid():
            print(form_data.cleaned_data)
            name=form_data.cleaned_data.get('name')
            age=form_data.cleaned_data.get('age')
            email=form_data.cleaned_data.get('email')
            phone=form_data.cleaned_data.get('phone')
            qualification=form_data.cleaned_data.get('qualification')
            EmployeeModel.objects.create(e_Name=name,e_Age=age,e_Email=email,e_Phone=phone,e_Qualification=qualification)
            return redirect('mhome')
        else:
            return redirect('addemp')


class EmployeeListView(View):
    def get(self,request):
        employees=EmployeeModel.objects.all()
        return render(request,"emplist.html",{"data":employees})


class EmployeeDetailsView(View):
    def get(self,request,**kwargs):
        # print(kwargs)
        id=kwargs.get('id')
        emp=EmployeeModel.objects.get(id=id)
        return render(request,"empdetails.html",{"data":emp})


class DeleteEmployeeView(View):
    def get(self,request,**kwargs):
        id=kwargs.get('id')
        emp=EmployeeModel.objects.get(id=id)
        emp.delete()
        return redirect('emplist')
    

class EditEmployeeView(View):
    def get(self,request,**kwargs):
        eid=kwargs.get('id')
        empdata=EmployeeModel.objects.get(id=eid)
        emp=EmployeeForm(initial={"name":empdata.e_Name,"age":empdata.e_Age,"phone":empdata.e_Phone,"email":empdata.e_Email,"qualification":empdata.e_Qualification})
        return render(request,'editemp.html',{"form":emp})
    def post(self,request,**kwargs):
        eid=kwargs.get('id')
        empdata=EmployeeModel.objects.get(id=eid)
        form_data=EmployeeForm(data=request.POST)
        if form_data.is_valid():
            name=form_data.cleaned_data.get('name')
            age=form_data.cleaned_data.get('age')
            ph=form_data.cleaned_data.get('phone')
            em=form_data.cleaned_data.get('email')
            qua=form_data.cleaned_data.get('qualification')
            empdata.e_Name=name
            empdata.e_Age=age
            empdata.e_Phone=ph
            empdata.e_Email=em
            empdata.e_Qualification=qua
            empdata.save()
            return redirect('emplist')
        return redirect('emplist')
    







class AddStudentView(View):
    def get(self,request):
        form=StudentMForm
        return render(request,"addstudent.html",{"form":form})
    def post(self,request):
        form_data=StudentMForm(data=request.POST,files=request.FILES)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"Student Added Successfully!!")
            return redirect('mhome')
        messages.error(request,"Student Adding Failed!!")
        return redirect('addstu')
    

class StudentListView(View):
    def get(self,request):
        students=Students.objects.all()
        return render(request,"studentlist.html",{"data":students})
    

class DeleteStudentView(View):
    def get(self,request,**kwargs):
        sid=kwargs.get('id')
        student=Students.objects.get(id=sid)
        student.delete()
        messages.success(request,"Deleted successfully")
        return redirect('mhome')


class EditStudentView(View):
     def get(self,request,**kwargs):
        student=Students.objects.get(id=kwargs.get('id'))
        form=StudentMForm(instance=student)
        return render(request,"editstudent.html",{"form":form})
     def post(self,request,**kwargs):
        student=Students.objects.get(id=kwargs.get('id'))
        form_data=StudentMForm(data=request.POST,files=request.FILES,instance=student)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"Student details edited successfully")
            return redirect('mhome')
        return render(request,"editstudent.html",{"form":form_data})
         











class AddTask(View):
    def get(self,request):
        form=Taskform
        return render(request,"addtask.html",{"Taskform":form})
    def post(self,request):
        form_data=Taskform(data=request.POST)
        if form_data.is_valid():
            print(form_data.cleaned_data)
            Title=form_data.cleaned_data.get('Title')
            des=form_data.cleaned_data.get('Description')
            dat=form_data.cleaned_data.get('Date')
            Tasks.objects.create(title=Title,description=des,date=dat)
            return redirect('mhome')
        else:
            return redirect('addtask')
        

class TaskListView(View):
    def get(self,request):
        Tk=Tasks.objects.all()
        return render(request,"tasklist.html",{"data":Tk})
    

class TaskDetailsView(View):
    def get(self,request,**kwargs):
        id=kwargs.get('id')
        tsk=Tasks.objects.get(id=id)
        return render(request,"taskdetails.html",{"data":tsk})
    

class DeleteTaskView(View):
    def get(self,request,**kwargs):
        id=kwargs.get('id')
        tsk=Tasks.objects.get(id=id)
        tsk.delete()
        return redirect('tasklist')
    

class EditTask(View):
    def get(self,request,**kwargs):
        eid=kwargs.get('id')
        tskdata=Tasks.objects.get(id=eid)
        tsk=Taskform(initial={"Title":tskdata.title,"Description":tskdata.description,"Date":tskdata.date})
        return render(request,'taskEdit.html',{'form':tsk})
    def post(self,request,**kwargs):
        eid=kwargs.get('id')
        tskdata=Tasks.objects.get(id=eid)
        task_data=Taskform(data=request.POST)
        if task_data.is_valid():
            tt=task_data.cleaned_data.get('Title')            
            ds=task_data.cleaned_data.get('Description')            
            dt=task_data.cleaned_data.get('Date')            
            tskdata.title=tt
            tskdata.description=ds
            tskdata.date=dt
            tskdata.save()
            return redirect('tasklist')
        return redirect('tasklist')
    


    from django.contrib import messages

def post(self, request):
    # after saving or performing some logic
    messages.success(request, "Employee added successfully!")
    messages.info(request, "You can view it in the list page.")
    return redirect('mhome')
