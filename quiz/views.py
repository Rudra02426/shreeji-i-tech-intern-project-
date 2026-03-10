from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import time
from .models import Category, Quiz, Question, Option, Result, UserAnswer


# =========================
# HOME
# =========================
def home(request):
    return render(request, 'home.html')


# =========================
# CATEGORY LIST
# =========================
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category_list.html', {
        'categories': categories
    })


# =========================
# QUIZ LIST
# =========================
def quiz_list(request, id):
    category = get_object_or_404(Category, id=id)
    quizzes = Quiz.objects.filter(category=category, is_active=True)

    return render(request, 'quiz_list.html', {
        'category': category,
        'quizzes': quizzes
    })


# =========================
# LEADERBOARD
# =========================
def leaderboard(request):
    results = Result.objects.select_related('user', 'quiz') \
        .order_by('-score', 'time_taken')

    return render(request, 'leaderboard.html', {
        'results': results
    })


# =========================
# REGISTER
# =========================
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check empty fields
        if not username or not email or not password:
            return render(request, 'register.html', {
                'error': 'All fields are required'
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {
                'error': 'Email already exists'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)
        return redirect('home')

    return render(request, 'register.html')


# =========================
# LOGIN WITH EMAIL
# =========================
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        next_url = request.POST.get("next")

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )
        except User.DoesNotExist:
            user = None

        if user is not None:
            login(request, user)

            if next_url:
                return redirect(next_url)
            return redirect("home")

        messages.error(request, "Invalid email or password")

    return render(request, "login.html")


# =========================
# START QUIZ
# =========================
@login_required
def start_quiz(request, id):
    quiz = get_object_or_404(Quiz, id=id)
    questions = Question.objects.filter(quiz=quiz)

    if not questions.exists():
        return redirect('quiz_list', id=quiz.category.id)

    # START TIMER
    request.session['start_time'] = time.time()

    first_question = questions.first()

    return redirect('attempt_quiz',
                    quiz_id=quiz.id,
                    question_id=first_question.id)


# =========================
# ATTEMPT QUIZ
# =========================
@login_required
def attempt_quiz(request, quiz_id, question_id):

    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = list(Question.objects.filter(quiz=quiz))
    question_ids = [q.id for q in questions]

    current_index = question_ids.index(int(question_id))
    question = questions[current_index]
    options = question.option_set.all()

    # TIMER CALCULATION
    start_time = request.session.get('start_time')
    if not start_time:
        return redirect('quiz_list', id=quiz.category.id)

    elapsed_time = time.time() - start_time
    total_allowed_time = quiz.duration * 60  # minutes to seconds
    remaining_time = int(total_allowed_time - elapsed_time)

    # If time over → auto submit
    if remaining_time <= 0:
        return redirect('submit_quiz', quiz_id=quiz.id)

    # Save answers in session
    if 'answers' not in request.session:
        request.session['answers'] = {}

    answers = request.session['answers']

    if request.method == "POST":
        selected_option = request.POST.get('option')
        if selected_option:
            answers[str(question.id)] = selected_option
            request.session['answers'] = answers

        if current_index + 1 < len(question_ids):
            return redirect('attempt_quiz',
                            quiz_id=quiz.id,
                            question_id=question_ids[current_index + 1])
        else:
            return redirect('submit_quiz', quiz_id=quiz.id)

    context = {
        'quiz': quiz,
        'question': question,
        'options': options,
        'current_number': current_index + 1,
        'total_questions': len(question_ids),
        'previous_question': question_ids[current_index - 1] if current_index > 0 else None,
        'is_last': current_index == len(question_ids) - 1,
        'remaining_time': remaining_time
    }

    return render(request, 'quiz.html', context)


# =========================
# SUBMIT QUIZ
# =========================
@login_required
def submit_quiz(request, quiz_id):

    quiz = get_object_or_404(Quiz, id=quiz_id)
    answers = request.session.get('answers', {})

    score = 0

    start_time = request.session.get('start_time')
    time_taken = int(time.time() - start_time) if start_time else 0



    for question_id, option_id in answers.items():
        question = Question.objects.get(id=question_id)
        selected_option = Option.objects.get(id=option_id)

        is_correct = selected_option.is_correct
        if is_correct:
            score += 1

        UserAnswer.objects.update_or_create(
            user=request.user,
            quiz=quiz,
            question=question,
            defaults={
                "selected_option": selected_option,
                "is_correct": is_correct
            }
        )

    Result.objects.update_or_create(
        user=request.user,
        quiz=quiz,
        defaults={
            'score': score,
            'time_taken': time_taken
        }
    )

    # Clear session
    request.session['answers'] = {}
    request.session.pop('start_time', None)

    return redirect('user_result', quiz_id=quiz.id)

# =========================
# USER_RESULT
# =========================
@login_required
def user_result(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)

    result = Result.objects.filter(
        user=request.user,
        quiz=quiz
    ).order_by('-date').first()

    percentage = 0
    if result:
        percentage = (result.score / quiz.total_marks) * 100

    return render(request, 'user_result.html', {
        'quiz': quiz,
        'result': result,
        'percentage': percentage
    })

# =========================
# USER RESULT VIEW
# =========================
@login_required
def quiz_result(request, quiz_id):

    quiz = get_object_or_404(Quiz, id=quiz_id)
    result = get_object_or_404(Result,
                               user=request.user,
                               quiz=quiz)

    user_answers = UserAnswer.objects.filter(
        user=request.user,
        quiz=quiz
    )

    detailed_results = []

    for answer in user_answers:
        correct_option = answer.question.option_set.get(is_correct=True)

        detailed_results.append({
            "question": answer.question,
            "selected": answer.selected_option,
            "correct": correct_option,
            "is_correct": answer.is_correct
        })

    return render(request, 'result.html', {
        'quiz': quiz,
        'result': result,
        'detailed_results': detailed_results
    })


# =========================
# ADMIN / SPECIFIC RESULT VIEW
# =========================
@login_required
def view_result(request, result_id):

    result = get_object_or_404(Result, id=result_id)

    # Permission check
    if not request.user.is_superuser and result.user != request.user:
        return redirect('leaderboard')

    user_answers = UserAnswer.objects.filter(
        user=result.user,
        quiz=result.quiz
    )

    detailed_results = []

    for answer in user_answers:
        correct_option = answer.question.option_set.get(is_correct=True)

        detailed_results.append({
            "question": answer.question,
            "selected": answer.selected_option,
            "correct": correct_option,
            "is_correct": answer.is_correct
        })

    return render(request, 'result.html', {
        'quiz': result.quiz,
        'result': result,
        'detailed_results': detailed_results
    })