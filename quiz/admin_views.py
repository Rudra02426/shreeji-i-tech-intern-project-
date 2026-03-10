from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.db.models import Avg, Count, Max, Min
from django.urls import reverse
from .models import Quiz, Question, Option, Result, UserAnswer
from .forms import UserCreateForm, UserUpdateForm, QuizForm, QuestionForm, OptionForm
from django.core.paginator import Paginator

# ===============================
# ADMIN ACCESS
# ===============================
def admin_required(view_func):
    return login_required(user_passes_test(lambda u: u.is_staff)(view_func))


# ===============================
# DASHBOARD
# ===============================
@admin_required
def admin_dashboard(request):

    users_count = User.objects.count()
    quizzes_count = Quiz.objects.count()
    questions_count = Question.objects.count()
    results_count = Result.objects.count()

    quiz_stats = Quiz.objects.annotate(attempts=Count('result'))
    quiz_labels = [q.title for q in quiz_stats]
    quiz_attempt_data = [q.attempts for q in quiz_stats]

    active_users = Result.objects.values('user').distinct().count()
    inactive_users = users_count - active_users

    result_stats = Quiz.objects.annotate(
        avg_score=Avg('result__score')
    )

    performance_labels = [q.title for q in result_stats]
    avg_scores = [q.avg_score or 0 for q in result_stats]

    context = {
        "users_count": users_count,
        "quizzes_count": quizzes_count,
        "questions_count": questions_count,
        "results_count": results_count,
        "quiz_labels": quiz_labels,
        "quiz_attempt_data": quiz_attempt_data,
        "active_users": active_users,
        "inactive_users": inactive_users,
        "performance_labels": performance_labels,
        "avg_scores": avg_scores,
    }

    return render(request, "custom_admin/dashboard.html", context)


# ===============================
# USERS
# ===============================
@admin_required
def manage_users(request):
    users_list = User.objects.all().order_by('-date_joined')

    paginator = Paginator(users_list, 10)
    page_number = request.GET.get('page')
    users = paginator.get_page(page_number)
    return render(request, "custom_admin/users.html", {"users": users})


@admin_required
def add_user(request):

    if request.method == "POST":
        form = UserCreateForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            return redirect("manage_users")
    else:
        form = UserCreateForm()

    return render(request, "custom_admin/form.html", {
        "form": form,
        "page_title": "Add User",
        "cancel_url": reverse("manage_users")
    })

@admin_required
def edit_user(request, user_id):

    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        form = UserUpdateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect("manage_users")
    else:
        form = UserUpdateForm(instance=user)

    return render(request, "custom_admin/form.html", {
        "form": form,
        "page_title": "Edit User",
        "cancel_url": reverse("manage_users")
    })

@admin_required
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        user.delete()
        return redirect("manage_users")

    return render(request, "custom_admin/delete_confirm.html", {
        "object": user,
        "object_name": "User",
        "cancel_url": reverse("manage_users")
    })


# ===============================
# QUIZZES
# ===============================
@admin_required
def manage_quizzes(request):
    quizzes = Quiz.objects.all().order_by('-id')
    return render(request, "custom_admin/quizzes.html", {"quizzes": quizzes})


@admin_required
def add_quiz(request):
    if request.method == "POST":
        form = QuizForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("manage_quizzes")
    else:
        form = QuizForm()

    return render(request, "custom_admin/form.html", {
        "form": form,
        "page_title": "Add Quiz",
        "cancel_url": reverse("manage_quizzes")
    })


@admin_required
def edit_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)

    if request.method == "POST":
        form = QuizForm(request.POST, instance=quiz)
        if form.is_valid():
            form.save()
            return redirect("manage_quizzes")
    else:
        form = QuizForm(instance=quiz)

    return render(request, "custom_admin/form.html", {
        "form": form,
        "page_title": "Edit Quiz",
        "cancel_url": reverse("manage_quizzes")
    })


@admin_required
def delete_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)

    if request.method == "POST":
        quiz.delete()
        return redirect("manage_quizzes")

    return render(request, "custom_admin/delete_confirm.html", {
        "object": quiz,
        "object_name": "Quiz",
        "cancel_url": reverse("manage_quizzes")
    })


# ===============================
# QUESTIONS
# ===============================
@admin_required
def manage_questions(request):

    quizzes = Quiz.objects.all().order_by("id")

    selected_quiz_id = request.GET.get("quiz")

    if not selected_quiz_id:
        selected_quiz_id = quizzes.first().id if quizzes.exists() else None
    else:
        selected_quiz_id = int(selected_quiz_id)

    questions = Question.objects.filter(
        quiz_id=selected_quiz_id
    ).select_related("quiz").order_by("id")

    return render(request, "custom_admin/questions.html", {
        "quizzes": quizzes,
        "questions": questions,
        "selected_quiz_id": selected_quiz_id
    })

@admin_required
def add_question(request):
    if request.method == "POST":
        form = QuestionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("manage_questions")
    else:
        form = QuestionForm()

    return render(request, "custom_admin/form.html", {
        "form": form,
        "page_title": "Add Question",
        "cancel_url": reverse("manage_questions")
    })


@admin_required
def edit_question(request, question_id):
    question = get_object_or_404(Question, id=question_id)

    if request.method == "POST":
        form = QuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            return redirect("manage_questions")
    else:
        form = QuestionForm(instance=question)

    return render(request, "custom_admin/form.html", {
        "form": form,
        "page_title": "Edit Question",
        "cancel_url": reverse("manage_questions")
    })


@admin_required
def delete_question(request, question_id):
    question = get_object_or_404(Question, id=question_id)

    if request.method == "POST":
        question.delete()
        return redirect("manage_questions")

    return render(request, "custom_admin/delete_confirm.html", {
        "object": question,
        "object_name": "Question",
        "cancel_url": reverse("manage_questions")
    })


# ===============================
# OPTIONS
# ===============================
@admin_required
def manage_options(request):

    quizzes = Quiz.objects.all().order_by("id")

    
    selected_quiz_id = request.GET.get("quiz")

    if not selected_quiz_id:
        selected_quiz_id = quizzes.first().id if quizzes.exists() else None
    else:
        selected_quiz_id = int(selected_quiz_id)

    questions = Question.objects.filter(
    quiz_id=selected_quiz_id
    ).prefetch_related("option_set").order_by("id")

    return render(request, "custom_admin/options.html", {
        "quizzes": quizzes,
        "questions": questions,
        "selected_quiz_id": int(selected_quiz_id)
    })


@admin_required
def add_option(request):
    if request.method == "POST":
        form = OptionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("manage_options")
    else:
        form = OptionForm()

    return render(request, "custom_admin/form.html", {
        "form": form,
        "page_title": "Add Option",
        "cancel_url": reverse("manage_options")
    })


@admin_required
def edit_option(request, option_id):
    option = get_object_or_404(Option, id=option_id)

    if request.method == "POST":
        form = OptionForm(request.POST, instance=option)
        if form.is_valid():
            form.save()
            return redirect("manage_options")
    else:
        form = OptionForm(instance=option)

    return render(request, "custom_admin/form.html", {
        "form": form,
        "page_title": "Edit Option",
        "cancel_url": reverse("manage_options")
    })


@admin_required
def delete_option(request, option_id):
    option = get_object_or_404(Option, id=option_id)

    if request.method == "POST":
        option.delete()
        return redirect("manage_options")

    return render(request, "custom_admin/delete_confirm.html", {
        "object": option,
        "object_name": "Option",
        "cancel_url": reverse("manage_options")
    })


# ===============================
# RESULTS
# ===============================
@admin_required
def manage_results(request):

    results_list = Result.objects.select_related('user', 'quiz') \
        .all() \
        .order_by('-score', 'time_taken')

    paginator = Paginator(results_list, 10)
    page_number = request.GET.get('page')
    results = paginator.get_page(page_number)

    start_rank = (results.number - 1) * paginator.per_page + 1

    ranked_results = []
    rank = start_rank

    for result in results:
        ranked_results.append({
            "rank": rank,
            "username": result.user.username,
            "quiz": result.quiz.title,
            "score": result.score,
            "time_taken": result.time_taken
        })
        rank += 1

    return render(request, "custom_admin/results.html", {
        "results": results,
        "ranked_results": ranked_results
    })
# ===============================
# useranswer
# ===============================
@admin_required
def manage_UserAnswer(request):

    users = User.objects.all().order_by("username")

    selected_user_id = request.GET.get("user")

    useranswers_list = UserAnswer.objects.select_related(
        'user', 'quiz', 'question', 'selected_option'
    ).order_by('-id')

    if selected_user_id:
        useranswers_list = useranswers_list.filter(user_id=selected_user_id)

    paginator = Paginator(useranswers_list, 10)
    page_number = request.GET.get('page')
    useranswers = paginator.get_page(page_number)

    return render(request, "custom_admin/useranswer.html", {
        'useranswers': useranswers,
        'users': users,
        'selected_user_id': selected_user_id
    })