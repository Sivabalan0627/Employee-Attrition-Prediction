import pickle
import os
from django.shortcuts import render,redirect
import numpy as np  # assuming your model expects numerical inputs
from django.conf import settings

def employee_data(request):
    if request.method == 'POST':
        age = request.POST.get('age')
        business_travel = request.POST.get('business_travel')
        department = request.POST.get('department')
        distance_from_home = request.POST.get('distance_from_home')
        education_field = request.POST.get('education_field')
        gender = request.POST.get('gender')
        job_role = request.POST.get('job_role')
        job_satisfaction = request.POST.get('job_satisfaction')
        marital_status = request.POST.get('marital_status')
        monthly_income = request.POST.get('monthly_income')
        num_companies_worked = request.POST.get('num_companies_worked')
        performance_rating = request.POST.get('performance_rating')
        total_working_years = request.POST.get('total_working_years')
        years_since_last_promotion = request.POST.get('years_since_last_promotion')

     
        input_fields = [[
            int(age),
            int(business_travel), 
            int(department),       
            int(distance_from_home),
            int(education_field),  
            int(gender),         
            int(job_role),         
            int(job_satisfaction),
            int(marital_status),   
            int(monthly_income),
            int(num_companies_worked),
            int(performance_rating),
            int(total_working_years),
            int(years_since_last_promotion),
        ]]


        save_to_pickle(input_fields)


        prediction = make_prediction(input_fields)

        for i in prediction:
            if i == 0:
                pred="The Employee may stay longer"
            else:
                pred="The Employee may leave sooner"
        

        return render(request, 'success.html', {'pred': pred})
    
    return render(request, 'index.html')

def save_to_pickle(data):
    # Get the project root directory
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_file_path = os.path.join(project_root, 'data.pkl')
    with open(data_file_path, 'ab') as f:
        pickle.dump(data, f)

def make_prediction(data):
    # Get the project root directory
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    model_file_path = os.path.join(project_root, 'decision_tree_model.pkl')
    
    with open(model_file_path, 'rb') as f:
        loaded_model = pickle.load(f)


    data_array = np.array(data)


    prediction = loaded_model.predict(data_array)

    return prediction
def success(request):
    return render(request,'success.html')
def re(request):
    return redirect('employee_data')