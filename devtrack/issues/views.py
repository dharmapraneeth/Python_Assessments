import json
import os
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue

# Helper functions to read/write JSON files safely
def read_json(filename):
    file_path = os.path.join(settings.BASE_DIR, filename)
    if not os.path.exists(file_path):
        return []
    with open(file_path, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def write_json(filename, data):
    file_path = os.path.join(settings.BASE_DIR, filename)
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)


@csrf_exempt
def reporters_api(request):
    if request.method == 'GET':
        reporters = read_json('reporters.json')
        reporter_id = request.GET.get('id')
        
        if reporter_id:
            for rep in reporters:
                if str(rep['id']) == str(reporter_id):
                    return JsonResponse(rep, status=200)
            return JsonResponse({'error': 'Reporter not found'}, status=404)
            
        return JsonResponse(reporters, safe=False, status=200)

    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            reporter = Reporter(
                id=data.get('id'),
                name=data.get('name'),
                email=data.get('email'),
                team=data.get('team')
            )
            reporter.validate()
            
            reporters = read_json('reporters.json')
            reporters.append(reporter.to_dict())
            write_json('reporters.json', reporters)
            
            return JsonResponse(reporter.to_dict(), status=201)
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
def issues_api(request):
    if request.method == 'GET':
        issues = read_json('issues.json')
        issue_id = request.GET.get('id')
        status_filter = request.GET.get('status')
        
        if issue_id:
            for issue in issues:
                if str(issue['id']) == str(issue_id):
                    return JsonResponse(issue, status=200)
            return JsonResponse({'error': 'Issue not found'}, status=404)
            
        if status_filter:
            filtered_issues = [i for i in issues if i.get('status') == status_filter]
            return JsonResponse(filtered_issues, safe=False, status=200)
            
        return JsonResponse(issues, safe=False, status=200)

    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            priority = data.get('priority')
            
            # Subclass instantiation logic from Part B
            issue_kwargs = {
                'id': data.get('id'),
                'title': data.get('title'),
                'description': data.get('description'),
                'status': data.get('status'),
                'priority': priority,
                'reporter_id': data.get('reporter_id')
            }

            if priority == 'critical':
                issue = CriticalIssue(**issue_kwargs)
            elif priority == 'low':
                issue = LowPriorityIssue(**issue_kwargs)
            else:
                issue = Issue(**issue_kwargs)

            issue.validate()

            # Save to JSON
            issues = read_json('issues.json')
            issues.append(issue.to_dict())
            write_json('issues.json', issues)

            # Prepare response matching the screenshot requirements
            response_data = issue.to_dict()
            response_data['message'] = issue.describe()
            
            return JsonResponse(response_data, status=201)
            
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)