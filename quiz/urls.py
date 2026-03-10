from django.urls import path
from . import views, admin_views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('dashboard/', admin_views.admin_dashboard, name='admin_dashboard'),
    
    path('dashboard/users/', admin_views.manage_users, name='manage_users'),
    path('dashboard/users/add/', admin_views.add_user, name='add_user'),
    path('dashboard/users/edit/<int:user_id>/', admin_views.edit_user, name='edit_user'),
    path('dashboard/users/delete/<int:user_id>/', admin_views.delete_user, name='delete_user'),
    
    path('dashboard/quizzes/', admin_views.manage_quizzes, name='manage_quizzes'),
    path('dashboard/quizzes/add/', admin_views.add_quiz, name='add_quiz'),
    path('dashboard/quizzes/edit/<int:quiz_id>/', admin_views.edit_quiz, name='edit_quiz'),
    path('dashboard/quizzes/delete/<int:quiz_id>/', admin_views.delete_quiz, name='delete_quiz'),
    
    path('dashboard/questions/', admin_views.manage_questions, name='manage_questions'),
    path('dashboard/questions/add/', admin_views.add_question, name='add_question'),
    path('dashboard/questions/edit/<int:question_id>/', admin_views.edit_question, name='edit_question'),
    path('dashboard/questions/delete/<int:question_id>/', admin_views.delete_question, name='delete_question'),
    
    path('dashboard/options/', admin_views.manage_options, name='manage_options'),
    path('dashboard/options/add/', admin_views.add_option, name='add_option'),
    path('dashboard/options/edit/<int:option_id>/', admin_views.edit_option, name='edit_option'),
    path('dashboard/options/delete/<int:option_id>/', admin_views.delete_option, name='delete_option'),
    
    path('dashboard/results/', admin_views.manage_results, name='manage_results'),

    path('dashboard/useranswer/', admin_views.manage_UserAnswer, name='useranswer'),

    path('', views.home, name='home'),
    path('categories/', views.category_list, name='category_list'),
    path('category/<int:id>/', views.quiz_list, name='quiz_list'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('quiz/start/<int:id>/', views.start_quiz, name='start_quiz'),
    path('quiz/<int:quiz_id>/question/<int:question_id>/',views.attempt_quiz,name='attempt_quiz'),
    path('quiz/submit/<int:quiz_id>/', views.submit_quiz, name='submit_quiz'),
    path('quiz/<int:quiz_id>/result/', views.user_result, name='user_result'),
    path('quiz/result/<int:quiz_id>/', views.quiz_result, name='quiz_result'),
    path('result/view/<int:result_id>/', views.view_result, name='view_result'),
]
