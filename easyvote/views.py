from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Candidate, Position, Ballot
from django.template import loader
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


# Create your views here.

def main(request):
    template = loader.get_template("index.html")
    return HttpResponse(template.render())


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password =request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        
        else: 
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


def register_user(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Sorry, this username already exists. Try another one')
            return redirect('register')

        user = User.objects.create_user(email=email, username=username, password=password)
        user.save()
        login(request, user)

        return redirect('home')
    
    return render(request, 'register.html')


def logout_user(request):
    logout(request)
    return redirect('login')


@login_required
def home(request):
    positions = Position.objects.all()
    candidates = Candidate.objects.all()
    context = {
        'positions' : positions,
        'candidates' : candidates,
    }

    if request.method == "POST":
        for position in positions:
            selected_candidate_id = request.POST.get(f"position_{position.id}")

            if selected_candidate_id:
                Ballot.objects.update_or_create(
                    voter = request.user,
                    position = position,
                    defaults={'candidate_id': selected_candidate_id}
                )

        return redirect("thankYou")
    
    return render(request, 'home.html', context)


def vote(request, candidate_id):
    candidate = get_object_or_404(Candidate, id=candidate_id)
    position = candidate.position

    already_voted = Ballot.objects.filter(voter = request.user, position = position).exists()

    if already_voted:
        messages.warning(request, f"You have already voted {candidate.first_name} for this position")
        return redirect('home')

    candidate.votes += 1
    candidate.save()

    messages.success(request, f"You have successfully voted for {candidate.first_name}")       

    return redirect('home')




def thankYou(request):
    return render(request, 'thank_you.html')



def results(request):
    positions = Position.objects.all()
    
    data = []

    if not Ballot.objects.filter(voter=request.user).exists():
        return redirect('home')

    for position in positions:
        candidates = Candidate.objects.filter(position=position)
        candidate_results = []

        total_votes = Ballot.objects.filter(position=position).count()

        for candidate in candidates:
            count = Ballot.objects.filter(candidate=candidate).count()
            if total_votes > 0:
                percentage = (count / total_votes * 100)
            else:
                0

            candidate_results.append({
                'name': candidate.first_name,
                'votes': count,
                'percentage': round(percentage)
            })

        data.append({
            'position': position.name,
            'results': candidate_results
        })

    return render(request, 'results.html', {'data': data})