from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Activity,Destination
from .forms import ActivityForm,DestinationForm
# Create your views here.
def home(request):
    return render(request,'home.html')


# LIST ACTIVITIES
def activity_list(request):
    difficulty = request.GET.get('difficulty')
    activities = Activity.objects.filter(deleted=False)
    if difficulty in ['Easy', 'Medium', 'Hard']:
        activities = activities.filter(difficulty=difficulty)
    return render(request, 'activity_list.html', {'activities': activities})


# ADD ACTIVITY
def activity_create(request):
    if request.method == 'POST':
        form = ActivityForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Activity added successfully!')
            return redirect('activity_list')
    else:
        form = ActivityForm()
    return render(request, 'activity_form.html', {'form': form})

# UPDATE ACTIVITY
def activity_update(request, aid):
    activity = get_object_or_404(Activity, id=aid)
    if request.method == 'POST':
        form = ActivityForm(request.POST, request.FILES, instance=activity)
        if form.is_valid():
            form.save()
            messages.success(request, 'Activity updated successfully!')
            return redirect('activity_list')
    else:
        form = ActivityForm(instance=activity)
    return render(request, 'activity_form.html', {'form': form})


def activity_image_view(request, aid):
    activity = get_object_or_404(Activity, id=aid)
    return render(request, 'activity_image_view.html', {'activity': activity})


# DELETE ACTIVITY
def activity_delete(request, aid):
    activity = get_object_or_404(Activity, id=aid)
    if request.method == 'POST':
        activity.deleted = True
        activity.save()
        messages.success(request, 'Activity deleted successfully!')
        return redirect('activity_list')
    return render(request, 'activity_confirm_delete.html', {'activity': activity})

def activity_delete_permanent(request, aid):
    activity = get_object_or_404(Activity, id=aid)
    activity.delete()  # Permanently delete from the database
    messages.success(request, f'Activity "{activity.name}" permanently deleted.')
    return redirect('activity_list')

def activity_history(request):
    data=Activity.objects.filter(deleted=True)
    return render(request,'activity_history.html',{'data':data})

def activity_restore(request,s_id):
    data=get_object_or_404(Activity,id=s_id)
    if request.method=='POST':
        data.deleted=False
        data.save()
        messages.success(request,'Activity restored successfully!!!!')
        return redirect('activity_list')
    return render(request,'activity_restore.html',{'data':data})

def destination_list(request):
    rating = request.GET.get('rating')
    destinations = Destination.objects.filter(deleted=False)
    if rating:
        destinations = destinations.filter(rating=rating)
    return render(request, 'destination_list.html', {'destinations': destinations})


def destination_create(request):
    if request.method == 'POST':
        form = DestinationForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Destination created successfully!')
            return redirect('destination_list')
    else:
        form = DestinationForm()
    return render(request, 'destination_form.html', {'form': form})

def destination_update(request, did):
    destination = get_object_or_404(Destination, id=did)
    if request.method == 'POST':
        form = DestinationForm(request.POST, request.FILES, instance=destination)
        if form.is_valid():
            form.save()
            messages.success(request, 'Destination updated successfully!')
            return redirect('destination_list')
    else:
        form = DestinationForm(instance=destination)
    return render(request, 'destination_form.html', {'form': form})


def destination_delete(request, did):
    destination = get_object_or_404(Destination, id=did)
    if request.method == 'POST':
        destination.deleted = True
        destination.save()
        messages.success(request, 'Destination deleted successfully!')
        return redirect('destination_list')
    return render(request, 'destination_confirm_delete.html', {'destination': destination})


def destination_view(request, did):
    destination = get_object_or_404(Destination, id=did)
    activities = destination.activities.all()  # Get related activities
    return render(request, 'destination_detail.html', {
        'destination': destination,
        'activities': activities
    })

def destination_history(request):
    data=Destination.objects.filter(deleted=True)
    return render(request,'destination_history.html',{'data':data})

def destination_restore(request,s_id):
    data=get_object_or_404(Destination,id=s_id)
    if request.method=='POST':
        data.deleted=False
        data.save()
        messages.success(request,'Destination restored successfully!!!!')
        return redirect('destination_list')
    return render(request,'destination_restore.html',{'data':data})

def destination_delete_permanent(request, aid):
    destination = get_object_or_404(Destination, id=aid)
    destination.delete()  # Permanently delete from the database
    messages.success(request, f'Destination "{destination.name}" permanently deleted.')
    return redirect('destination_list')