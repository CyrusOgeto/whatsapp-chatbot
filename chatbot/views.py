from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from .models import WhatsAppMessage, Participant

@csrf_exempt
@require_http_methods(["POST"])
def whatsapp_webhook(request):
    """Receive WhatsApp messages"""
    try:
        data = json.loads(request.body)
        
        message = WhatsAppMessage.objects.create(
            phone_number=data.get('phone_number', 'unknown'),
            message_text=data.get('message', '')
        )
        
        return JsonResponse({'status': 'success', 'id': message.id})
    except Exception as e:
        return JsonResponse({'status': 'error', 'error': str(e)}, status=400)

@require_http_methods(["GET"])
def test(request):
    """Test if API is working"""
    return JsonResponse({'status': 'online', 'message': 'WhatsApp API is running'})