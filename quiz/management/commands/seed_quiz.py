from django.core.management.base import BaseCommand
from quiz.models import Category, Quiz, Question, Option
from django.db import transaction


class Command(BaseCommand):
    help = "Seed database with professional quiz data"

    @transaction.atomic
    def handle(self, *args, **kwargs):

        if Category.objects.exists():
            self.stdout.write(self.style.WARNING("Database already seeded."))
            return

        quiz_data = {
            "Beginner": [
                ("Which of the following is immutable?", 
                 ["list", "tuple", "dictionary", "set"], 1),

                ("Which keyword defines a function?",
                 ["func", "define", "def", "function"], 2),

                ("What is type(10)?",
                 ["int", "str", "float", "bool"], 0),

                ("Which operator is used for equality?",
                 ["=", "==", "!=", ":="], 1),

                ("What does len() do?",
                 ["Returns length", "Adds numbers", "Prints value", "Deletes item"], 0),

                ("Which data type stores True/False?",
                 ["int", "bool", "str", "float"], 1),

                ("Which bracket defines a list?",
                 ["()", "{}", "[]", "<>"], 2),

                ("What is 2 + 3 * 2?",
                 ["10", "12", "8", "6"], 2),

                ("Which function prints output?",
                 ["echo()", "printf()", "print()", "show()"], 2),

                ("Which file extension is Python?",
                 [".py", ".pt", ".python", ".pyt"], 0),
            ],

            "Intermediate": [
                ("What is a lambda function?",
                 ["Anonymous function", "Loop", "Module", "Class"], 0),

                ("Which keyword handles exceptions?",
                 ["catch", "try", "error", "handle"], 1),

                ("Which method adds item to list?",
                 ["add()", "append()", "insert()", "push()"], 1),

                ("What does dict() create?",
                 ["List", "Tuple", "Dictionary", "Set"], 2),

                ("Which loop runs until condition false?",
                 ["for", "while", "if", "loop"], 1),

                ("Which keyword exits loop?",
                 ["exit", "stop", "break", "continue"], 2),

                ("Which is mutable?",
                 ["tuple", "string", "list", "int"], 2),

                ("Which module handles math?",
                 ["calc", "math", "numbers", "random"], 1),

                ("What does range(5) return?",
                 ["0-4", "1-5", "0-5", "Error"], 0),

                ("Which method removes item?",
                 ["delete()", "remove()", "discard()", "popitem()"], 1),
            ],

            "Advanced": [
                ("What is decorator in Python?",
                 ["Function modifying another function", "Loop", "Variable", "Class"], 0),

                ("What is list comprehension?",
                 ["Shortcut for creating lists", "Loop", "Module", "Condition"], 0),

                ("What does __init__ do?",
                 ["Destructor", "Constructor", "Loop", "Decorator"], 1),

                ("Which keyword creates generator?",
                 ["return", "yield", "generate", "lambda"], 1),

                ("Which library handles arrays?",
                 ["math", "numpy", "arraylib", "listlib"], 1),

                ("What is virtualenv?",
                 ["Database", "Environment tool", "Server", "Framework"], 1),

                ("Which handles JSON?",
                 ["json module", "dict module", "string module", "data module"], 0),

                ("Which protocol Django follows?",
                 ["MVC", "MVT", "MTV", "VMC"], 1),

                ("What is ORM?",
                 ["Database mapper", "Loop", "Server", "Library"], 0),

                ("Which keyword creates class?",
                 ["define", "class", "struct", "object"], 1),
            ],

            "Expert": [
                ("What is GIL?",
                 ["Global Interpreter Lock", "Loop", "Library", "Generator"], 0),

                ("Which improves performance?",
                 ["Threading", "Multiprocessing", "Loop", "Recursion"], 1),

                ("Which is async keyword?",
                 ["async", "await", "both", "none"], 2),

                ("What is metaclass?",
                 ["Class of class", "Loop", "Function", "Decorator"], 0),

                ("Which handles REST API in Django?",
                 ["DRF", "Flask", "FastAPI", "Bottle"], 0),

                ("What is middleware?",
                 ["Request/response processor", "Loop", "Database", "Class"], 0),

                ("Which handles migrations?",
                 ["makemigrations", "migrate", "both", "none"], 2),

                ("Which is WSGI?",
                 ["Web server gateway", "Database", "Framework", "Module"], 0),

                ("Which supports async views?",
                 ["Django 4+", "Django 1", "Flask only", "None"], 0),

                ("What is Celery?",
                 ["Task queue", "Database", "Loop", "Library"], 0),
            ]
        }

        for level, questions in quiz_data.items():
            category = Category.objects.create(name=level)

            quiz = Quiz.objects.create(
                title=f"{level} Python Quiz",
                category=category,
                total_marks=10,
                duration=10,
                is_active=True
            )

            for question_text, options, correct_index in questions:
                question = Question.objects.create(
                    quiz=quiz,
                    question_text=question_text,
                    marks=1
                )

                for index, option_text in enumerate(options):
                    Option.objects.create(
                        question=question,
                        option_text=option_text,
                        is_correct=(index == correct_index)
                    )

        self.stdout.write(self.style.SUCCESS("🔥 Professional quiz database seeded successfully!"))
