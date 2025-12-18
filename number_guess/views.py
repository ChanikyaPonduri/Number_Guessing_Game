from django.shortcuts import render, redirect
import random

def index(request):
    if request.method == 'POST':
        diff = int(request.POST.get('diff'))
        max_range = {1: 10, 2: 50, 3: 100}[diff]
        chances = {1: 10, 2: 5, 3: 3}[diff]
        system_number = random.randint(1, max_range)

        return render(request, 'game.html', {
            'diff': diff,
            'number': system_number,
            'remaining': chances,
            'max_range': max_range,
            'message': ''
        })

    return render(request, 'index.html')


def game(request):
    diff = int(request.POST.get('diff'))
    number = int(request.POST.get('number'))
    remaining = int(request.POST.get('remaining'))
    guess = int(request.POST.get('guess'))

    remaining -= 1
    message = ''

    if guess == number:
        message = 'Congratulations! You guessed correctly.'
        remaining = 0
    elif remaining == 0:
        message = f'Game Over! The number was {number}'
    elif guess < number:
        message = 'Too Low'
    else:
        message = 'Too High'

    return render(request, 'game.html', {
        'diff': diff,
        'number': number,
        'remaining': remaining,
        'max_range': {1: 10, 2: 50, 3: 100}[diff],
        'message': message
    })









# from django.shortcuts import render, redirect
# import random

# def index(request):
#     if request.method == 'POST':
#         diff = int(request.POST.get('diff'))
#         request.session['diff'] = diff
#         request.session['chances'] = {1: 10, 2: 5, 3: 3}[diff]
#         request.session['number'] = random.randint(1, {1: 10, 2: 50, 3: 100}[diff])
#         return redirect('game')
#     return render(request, 'index.html')


# def game(request):
#     diff = request.session.get('diff')
#     number = request.session.get('number')
#     remaining = request.session.get('chances')

#     if not diff:
#         return redirect('index')

#     message = ''

#     if request.method == 'POST':
#         guess = int(request.POST.get('guess'))
#         remaining -= 1
#         request.session['chances'] = remaining

#         if guess == number:
#             message = 'Congratulations! You guessed correctly.'
#             request.session.flush()
#         elif remaining == 0:
#             message = f'Game Over! Number was {number}'
#             request.session.flush()
#         elif guess < number:
#             message = 'Too Low'
#         else:
#             message = 'Too High'

#     return render(request, 'game.html', {
#         'remaining': remaining,
#         'diff': diff,
#         'message': message
#     })
