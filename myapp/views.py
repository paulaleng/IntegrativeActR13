import json
from django.http import JsonResponse, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from .models import Message


@csrf_exempt
def create_message(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)


        message = Message.objects.create(
            name=data.get("name"),
            email=data.get("email"),
            content=data.get("content")
        )


        return JsonResponse({
            "status": "success",
            "id": message.id,
            "message": "Saved successfully"
        })


    return JsonResponse({"error": "Invalid request"}, status=400)


@csrf_exempt
def update_message(request, message_id):
    if request.method != "PUT":
        return HttpResponseNotAllowed(["PUT"])


    try:
        message = Message.objects.get(id=message_id)
    except Message.DoesNotExist:
        return JsonResponse({"status": "error", "message": "Message not found"}, status=404)


    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)


    message.name = data.get("name", message.name)
    message.email = data.get("email", message.email)
    message.content = data.get("content", message.content)
    message.save()


    return JsonResponse({
        "status": "success",
        "id": message.id,
        "message": "Updated successfully"
    })


@csrf_exempt
def get_message(request, message_id=None):
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)


    if message_id is None:
        # Return all messages
        messages = Message.objects.all()
        data = []
        for msg in messages:
            data.append({
                "id": msg.id,
                "name": msg.name,
                "email": msg.email,
                "content": msg.content,
            })
        return JsonResponse({"status": "success", "messages": data})


    # Return a specific message by ID
    try:
        message = Message.objects.get(id=message_id)
    except Message.DoesNotExist:
        return JsonResponse({"status": "error", "message": "Message not found"}, status=404)


    data = {
        "id": message.id,
        "name": message.name,
        "email": message.email,
        "content": message.content,
    }
    return JsonResponse({"status": "success", "message": data})


@csrf_exempt
def delete_message(request, message_id):
    if request.method != "DELETE":
        return JsonResponse({"error": "Method not allowed"}, status=405)


    try:
        message = Message.objects.get(id=message_id)
    except Message.DoesNotExist:
        return JsonResponse({"status": "error", "message": "Message not found"}, status=404)


    message.delete()


    return JsonResponse({
        "status": "success",
        "message": f"Message with id {message_id} deleted successfully"
    })
