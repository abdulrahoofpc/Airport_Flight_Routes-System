from django.shortcuts import render, redirect
from django.db.models import Max, Min
from .models import Airport, Route
from .forms import AirportForm, RouteForm, SearchForm

def home(request):
    return render(request, 'routes/home.html')

def add_airport(request):
    if request.method == 'POST':
        form = AirportForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('route_list')
    else:
        form = AirportForm()
    return render(request, 'routes/add_airport.html', {'form': form})

def add_route(request):
    if request.method == 'POST':
        form = RouteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('route_list')
    else:
        form = RouteForm()
    return render(request, 'routes/add_route.html', {'form': form})

def route_list(request):
    routes = Route.objects.all().select_related('airport')
    return render(request, 'routes/route_list.html', {'routes': routes})

# Question 1: Find the Nth Left or Right Node
def find_nth_node(request):
    result = None
    if request.method == 'POST':
        form = SearchForm(request.POST)
        if form.is_valid():
            position = form.cleaned_data['position']
            n = form.cleaned_data['n']
            
            if position:  # Specific position (left or right)
                routes = Route.objects.filter(position=position).order_by('duration')
            else:  # All routes
                routes = Route.objects.all().order_by('duration')
            
            # Get the Nth node (1-indexed)
            if routes.count() >= n:
                result = routes[n-1]
            else:
                result = f"Only {routes.count()} routes available, cannot find {n}th route."
    
    else:
        form = SearchForm()
    
    return render(request, 'routes/find_nth_node.html', {
        'form': form,
        'result': result
    })

# Question 2: Find the Longest Node based on duration
def longest_route(request):
    longest = Route.objects.all().order_by('-duration').first()
    return render(request, 'routes/longest_route.html', {'longest': longest})

# Question 3: Find the Shortest Node based on duration Between Two Airports
def shortest_route(request):
    shortest = Route.objects.all().order_by('duration').first()
    return render(request, 'routes/shortest_route.html', {'shortest': shortest})