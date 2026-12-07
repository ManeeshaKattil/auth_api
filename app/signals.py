from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.core.mail import send_mail

# Download the helper library from https://www.twilio.com/docs/python/install
import os
from twilio.rest import Client




@receiver(post_save, sender=User)
def send_welcome_email(sender, instance, created, **kwargs):
    if created:
        send_mail(
            subject='Welcome message',
            message='Welcome to our App',
            from_email='kattilmaneesha@gmail.com',
            recipient_list=[instance.email],
            fail_silently=False,
        )

        from dotenv import load_dotenv
        import os
        load_dotenv()
        account_sid = os.getenv('account_sid')
        auth_token = os.getenv('auth_token')


        # Find your Account SID and Auth Token at twilio.com/console
        # and set the environment variables. See http://twil.io/secure

        client = Client(account_sid, auth_token)

        message = client.messages.create(
            to="+919544477500",
            from_="+17372212163",
            body="sms_appointment_reminders",
        )

        print(message.sid)