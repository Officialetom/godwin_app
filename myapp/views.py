from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import ensure_csrf_cookie, csrf_exempt
from .models import Category, Candidate, Vote
from django.db.models import Count
import json

@ensure_csrf_cookie
def index(request):
    return render(request, "index.html")

def api_categories(request):
    qs = Category.objects.all().order_by('name')
    data = []
    for c in qs:
        data.append({
            "id": c.slug,
            "slug": c.slug,
            "name": c.name,
            "candidates_count": c.candidates.count()
        })
    return JsonResponse({"categories": data})

def api_candidates_for_category(request, slug):
    cat = get_object_or_404(Category, slug=slug)
    data = {
        "id": cat.slug,
        "name": cat.name,
        "candidates": [{"id": cand.id, "name": cand.name} for cand in cat.candidates.all()]
    }
    return JsonResponse(data)

@require_http_methods(["POST"])
def api_cast_vote(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
        category_slug = payload.get('category')
        candidate_id = payload.get('candidate_id')
    except Exception:
        return HttpResponseBadRequest("Invalid JSON")

    if not category_slug or not candidate_id:
        return HttpResponseBadRequest("Missing fields")

    category = get_object_or_404(Category, slug=category_slug)
    candidate = get_object_or_404(Candidate, id=candidate_id, category=category)

    vote = Vote.objects.create(category=category, candidate=candidate, user=request.user if request.user.is_authenticated else None)
    return JsonResponse({"status": "ok", "message": "Vote recorded"})

def api_results(request):
    categories = Category.objects.all()
    out = []
    for cat in categories:
        votes_by_candidate = (
            Vote.objects.filter(category=cat)
            .values('candidate__id', 'candidate__name')
            .annotate(votes=Count('id'))
            .order_by('-votes')
        )
        total = sum(v['votes'] for v in votes_by_candidate)
        candidates = []
        for cand in cat.candidates.all():
            votes = next((v['votes'] for v in votes_by_candidate if v['candidate__id'] == cand.id), 0)
            percent = round((votes / total) * 100) if total > 0 else 0
            candidates.append({"id": cand.id, "name": cand.name, "votes": votes, "percent": percent})
        out.append({"id": cat.slug, "name": cat.name, "total_votes": total, "candidates": candidates})
    return JsonResponse({"results": out})
