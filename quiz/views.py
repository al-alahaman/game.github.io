from django.shortcuts import render, redirect
from .models import Player, Question, Answer, Game


def home(request):
    if request.method == 'POST':
        name = request.POST['name']
        player, created = Player.objects.get_or_create(name=name)
        game = Game.objects.create(player=player)
        return redirect('play', game_id=game.id)
    return render(request, 'quiz/home.html')


def play(request, game_id):
    game = Game.objects.get(id=game_id)
    questions = Question.objects.order_by('id')

    if game.current_index >= questions.count():
        return redirect('result', game_id=game.id)

    question = questions[game.current_index]

    if request.method == 'POST':
        answer = Answer.objects.get(id=request.POST['answer'])
        if answer.is_correct:
            game.score += 1
        game.current_index += 1
        game.save()
        return redirect('play', game_id=game.id)

    return render(request, 'quiz/play.html', {
        'game': game,
        'question': question,
        'number': game.current_index + 1,
        'total': questions.count(),
    })


def result(request, game_id):
    game = Game.objects.get(id=game_id)
    game.finished = True
    game.save()
    total = Question.objects.count()
    return render(request, 'quiz/result.html', {'game': game, 'total': total})


def rules(request):
    return render(request, 'quiz/rules.html')


def leaderboard(request):
    games = Game.objects.filter(finished=True).order_by('-score')[:10]
    return render(request, 'quiz/leaderboard.html', {'games': games})
