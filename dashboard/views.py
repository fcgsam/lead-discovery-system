from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Company,Contact
from django.utils import timezone
from django.core.paginator import Paginator
from django.contrib import messages
from django.core.mail import send_mail
from django.http import JsonResponse, HttpResponseBadRequest
import re
from urllib.parse import urlparse
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import PromptTemplate
from django.conf import settings
from django.utils.html import strip_tags
companies_data = []  # Temporary in-memory storage

@login_required
def dashboard_home(request):
    recent_companies = Company.objects.order_by('-created_at')[:3]  # latest 10 companies
    total_companies = Company.objects.count()

    context = {
        'recent_companies': recent_companies,
        'total_companies':total_companies,
        'total_contacts':Contact.objects.count(),
        'now': timezone.now(),
    }
    return render(request, "dashboard.html",context)

def add_company_view(request):
    return render(request, 'add_company.html')



def list_companies_view(request):
    companies_data = Company.objects.all()
    return render(request, 'list_companies.html', {'companies': companies_data})

def list_contact_view(request):
    contact_data = Contact.objects.all()
    return render(request, 'list_contacts.html', {'contacts': contact_data})

def company_contacts(request, company_id):
    company = get_object_or_404(Company, id=company_id)
    contacts_list = Contact.objects.filter(company=company).order_by('name')
    
    paginator = Paginator(contacts_list, 25)  # Show 25 contacts per page
    page_number = request.GET.get('page')
    contacts = paginator.get_page(page_number)
    
    return render(request, 'company_contacts.html', {
        'company': company,
        'contacts': contacts
    })

@csrf_exempt
def api_companies(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            company = Company.objects.create(
                name=data['name'],
                website=data['website'],
                funding_stage=data.get('funding_stage', 'Seed')
            )
            return JsonResponse({
                'id': company.id,
                'name': company.name,
                'website': company.website
            }, status=201)
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    elif request.method == 'GET':
        companies = list(Company.objects.values('id', 'name', 'website'))
        return JsonResponse({'companies': companies}, safe=False)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def normalize_website(url):
    url = url.lower().strip()
    # Remove protocol and www.
    parsed = urlparse(url)
    
    # Extract netloc or path if netloc is empty
    domain = parsed.netloc if parsed.netloc else parsed.path
    
    # Remove www. prefix
    domain = re.sub(r'^www\.', '', domain)
    
    # Remove trailing slash if any
    domain = domain.rstrip('/')
    
    print("urls :", domain)
    return domain

@csrf_exempt
def api_contacts(request):
    print(request.body)
    if request.method != 'POST':
        return HttpResponseBadRequest("Only POST allowed")

    try:
        
        data = json.loads(request.body)
        
        domain = data.get('domain')
        contacts = data.get('contacts', [])

        if not domain:
            return HttpResponseBadRequest("Domain missing")

        
       
        # Find or create company by normalized website
        company_qs = Company.objects.all()
        company = None
        for c in company_qs:
            if normalize_website(c.website) == domain:
                company = c
                break

        if not company:
            return HttpResponseBadRequest("company missing")
            

        # Save contacts
        for contact in contacts:
            try:
                # Safely handle all fields with defaults
                name = str(contact.get('name', '')).strip()
                email = str(contact.get('email', '')).strip()
                title = str(contact.get('title', '')).strip()  # Empty string if None
                linkedin = str(contact.get('linkedin', '')).strip() if contact.get('linkedin') else None

                if not email:  # Skip if no email
                    continue

                Contact.objects.create(
                    company=company,
                    name=name,
                    email=email,
                    title=title or 'Not Specified',  # Ensure title is never empty
                    linkedin_url=linkedin
                )
            except Exception as e:
                print(f"Failed to process contact: {contact}. Error: {str(e)}")
                continue  # Skip problematic contacts

        return JsonResponse({"status": "success"})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)
    



llm = ChatMistralAI(
    model="mistral-large-latest",
    api_key=settings.MISTRAL_API_KEY
)

def email_setup(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)

    # Create prompt template
    prompt = PromptTemplate.from_template("""
        Write a professional outreach email to {name}, who works as {title}.
        Return the email as raw HTML (no Markdown, no triple backticks, no extra notes).
        Wrap the subject in <subject></subject> tags.
    """)

    generated_email = None
    error_message = None

    try:
        ai_response = llm.invoke(prompt.format(
            name=contact.name,
            title=contact.title or "a professional"
        ))
        generated_email = ai_response.content

    except Exception as e:
        # Log the error for debugging
        print(e)
        messages.error(request,f"Error generating AI email for contact {contact_id}: {e}")
        return redirect(request.path)
        # Show user-friendly fallback
        

    return render(request, 'email_setup.html', {
        'contact': contact,
        'generated_email': generated_email,
        'error_message': error_message
    })

@csrf_exempt
def email_composer(request, contact_id):
    if request.method == 'POST':
        subject = request.POST.get('emailSubject', '').strip()
        body_html = request.POST.get('emailBody', '').strip()

        if not subject or not body_html:
            messages.error(request, "Subject and body cannot be empty.")
            return redirect(request.path)

        contact = get_object_or_404(Contact, id=contact_id)

        # recipient_email = contact.email  
        # Using my own email for testing since I can't send emails to the actual contact right now
        recipient_email = "fcgaavez@gmail.com"
        
        body_text = strip_tags(body_html)

        try:
            send_mail(
                subject,
                body_text,  # plain text fallback
                settings.DEFAULT_FROM_EMAIL,
                [recipient_email],
                html_message=body_html
            )
            messages.success(request, f"Email sent successfully to {contact.name}!")
        except Exception as e:
            messages.error(request, f"Error sending email: {e}")

        return redirect('dashboard_home')

    return redirect('dashboard_home')



