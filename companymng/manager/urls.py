from django.urls import path
from .views import *


urlpatterns=[
   path('managehome',ManagerHomeView.as_view(),name="mhome"),
   path('addemployee',AddEmpView.as_view(),name="addemp"),
   path('emplist',EmployeeListView.as_view(),name="emplist"),
   path('empdetails/<int:id>',EmployeeDetailsView.as_view(),name="empdet"),
   path('empdelete/<int:id>',DeleteEmployeeView.as_view(),name="delemp"),
   path('editemployee/<int:id>',EditEmployeeView.as_view(),name="editemp"),


   path('addstudent',AddStudentView.as_view(),name='addstu'),
   path('studentlist',StudentListView.as_view(),name="stulist"),
   path('deletestudent/<int:id>',DeleteStudentView.as_view(),name='delstu'),
   # path('editstudent/<int:id>',EditStudentView.as_view(),name='editstu'),
   path('editstudent/<int:id>/', EditStudentView.as_view(), name='editstu'),


   path('addtsk',AddTask.as_view(),name='addtask'),
   path('tsklist',TaskListView.as_view(),name='tasklist'),
   path('taskdetails/<int:id>',TaskDetailsView.as_view(),name='taskd'),
   path('taskdelete/<int:id>',DeleteTaskView.as_view(),name="deletask"),
   path('taskedit/<int:id>',EditTask.as_view(),name="edittsk"),
   
    
]