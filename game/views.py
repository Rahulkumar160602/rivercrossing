

# Create your views here.
from django.shortcuts import render, redirect

START_STATE = ("L", "L", "L", "L")  # (F, W, G, C)
GOAL_STATE = ("R", "R", "R", "R")

def is_valid(state):
    F, W, G, C = state
    if W == G and F != W:  # Wolf eats Goat
        return False
    if G == C and F != G:  # Goat eats Cabbage
        return False
    return True

def move(state, passenger):
    F, W, G, C = state
    newF = "R" if F == "L" else "L"
    W, G, C = list((W, G, C))

    if passenger == "W" and W == F:
        W = newF
    elif passenger == "G" and G == F:
        G = newF
    elif passenger == "C" and C == F:
        C = newF
    elif passenger == "None":
        pass
    else:
        return state

    new_state = (newF, W, G, C)
    return new_state if is_valid(new_state) else None

def index(request):
    if "state" not in request.session:
        request.session["state"] = START_STATE
    return render(request, "game/index.html", {"state": request.session["state"]})

def reset(request):
    request.session["state"] = START_STATE
    return redirect("index")

def make_move(request, item):
    state = request.session.get("state", START_STATE)
    new_state = move(state, item)
    if new_state:
        request.session["state"] = new_state
        if new_state == GOAL_STATE:
            return render(request, "game/win.html")
    return redirect("index")

from django.shortcuts import render

def win(request):
    return render(request, "game/win.html")


