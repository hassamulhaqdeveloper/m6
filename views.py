from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .models import Choice, Course, Question, Submission


def extract_answers(request):
    submitted_answers = []
    for key in request.POST:
        if key.startswith("choice"):
            value = request.POST[key]
            choice_id = int(value)
            submitted_answers.append(choice_id)
    return submitted_answers


@login_required
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    user = request.user

    selected_choice_ids = extract_answers(request)
    submission = Submission.objects.create(user=user, course=course)

    for choice_id in selected_choice_ids:
        choice = get_object_or_404(Choice, pk=choice_id)
        submission.choices.add(choice)

    submission.save()
    return redirect(
        reverse(
            "onlinecourse:show_exam_result",
            args=(course.id, submission.id),
        )
    )


@login_required
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)

    selected_ids = submission.choices.values_list("id", flat=True)
    questions = Question.objects.filter(course=course)

    total_score = 0
    earned_score = 0

    for question in questions:
        question_points = getattr(question, "grade_point", 1)
        total_score += question_points
        correct_ids = set(
            question.choice_set.filter(is_correct=True).values_list("id", flat=True)
        )
        chosen_ids = set(
            question.choice_set.filter(id__in=selected_ids).values_list("id", flat=True)
        )
        if correct_ids and chosen_ids == correct_ids:
            earned_score += question_points

    score_percentage = int((earned_score / total_score) * 100) if total_score > 0 else 0

    context = {
        "course": course,
        "submission": submission,
        "selected_ids": list(selected_ids),
        "grade": score_percentage,
        "earned_score": earned_score,
        "total_score": total_score,
    }
    return render(request, "onlinecourse/exam_result_bootstrap.html", context)
