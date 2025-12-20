from django.core.mail import EmailMessage
import os


class Util:
    """
    Utility class for common helper functions used across the project.

    This class is intentionally kept stateless, so all methods
    are implemented as static methods.
    """

    @staticmethod
    def send_email(data):
        """
        Send an email using Django's EmailMessage.

        Purpose:
        --------
        This method is used to send transactional emails such as:
          ✔ account verification emails
          ✔ password reset links
          ✔ notification emails

        Why staticmethod?
        -----------------
        The method does not depend on any class or instance state.
        Using @staticmethod allows calling it directly without
        creating an object of the class.

        Expected `data` format:
        -----------------------
        data = {
            'subject': 'Email Subject',
            'body': 'Email body content',
            'to_email': 'recipient@example.com'
        }

        Email Configuration:
        --------------------
        - Sender email is fetched from environment variables
        - Uses Django email backend defined in settings.py

        Environment Variable Required:
        ------------------------------
        EMAIL_FROM=<sender_email_address>

        Raises:
        -------
        KeyError:
            If required keys are missing in `data`.
        """
        email = EmailMessage(
            subject=data['subject'],
            body=data['body'],
            from_email=os.environ.get('EMAIL_FROM'),
            to=[data['to_email']]
        )
        email.send()
